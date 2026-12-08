"""C22-C29: assistente AI. I servizi reali NON sono mai chiamati: si usa un server finto su 127.0.0.1."""

import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

from tutorprova import config, dominio
from tutorprova.ai import chiavi, coordinatore, ponte, proposte, servizi, subagenti
from tutorprova.dominio import ErroreDominio

TESTO_P1 = "Decreto di nomina. Il tutor accompagna il docente neoassunto per tutto l'anno scolastico."
TESTO_P2 = ("Il bilancio iniziale delle competenze va con-\nsegnato entro il\n31 ottobre 2026 alla  segreteria.\n"
            "Il «patto per lo sviluppo professionale» si firma dopo.")
TESTO_P3 = "Le attività di peer to peer sono riportate nel registro apposito."


# ------------------------------------------------------------------ attrezzatura

class ServerFinto:
    """Registra le richieste ricevute e risponde con le risposte in coda (oppure con una fissa)."""

    def __init__(self):
        self.richieste = []
        self.coda = []
        self.fissa = None  # (stato, corpo, ritardo)
        finto = self

        class H(BaseHTTPRequestHandler):
            def do_POST(self):
                n = int(self.headers.get("Content-Length") or 0)
                corpo = self.rfile.read(n).decode("utf-8")
                finto.richieste.append({"percorso": self.path, "intestazioni": {k.lower(): v for k, v in self.headers.items()},
                                        "corpo": json.loads(corpo) if corpo else None})
                if finto.fissa is not None:
                    stato, risp, ritardo = finto.fissa
                elif finto.coda:
                    stato, risp, ritardo = 200, finto.coda.pop(0), 0
                else:
                    stato, risp, ritardo = 500, {"error": "coda vuota"}, 0
                time.sleep(ritardo)
                dati = (risp if isinstance(risp, str) else json.dumps(risp)).encode("utf-8")
                try:
                    self.send_response(stato)
                    self.send_header("Content-Type", "application/json")
                    self.send_header("Content-Length", str(len(dati)))
                    self.end_headers()
                    self.wfile.write(dati)
                except OSError:
                    pass

            def log_message(self, *a):
                pass

        self.srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
        self.url = f"http://127.0.0.1:{self.srv.server_address[1]}"
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()

    def chiudi(self):
        self.srv.shutdown()
        self.srv.server_close()

    def ollama(self, oggetto):
        return {"message": {"role": "assistant", "content": json.dumps(oggetto)}, "done": True, "done_reason": "stop"}


@pytest.fixture
def finto():
    s = ServerFinto()
    yield s
    s.chiudi()


@pytest.fixture(autouse=True)
def _isola(cartella_dati, monkeypatch):
    """Dati e chiavi isolati per ogni test; nessun indirizzo reale raggiungibile per sbaglio."""
    cartella_dati.mkdir(parents=True, exist_ok=True)
    chiavi._SESSIONE.clear()
    for k in list(servizi.URL_BASE):
        monkeypatch.setitem(servizi.URL_BASE, k, "http://127.0.0.1:9")  # porta chiusa
    # G4-09 (audit giro 4): il consenso privacy si verifica nel punto della chiamata; nei test dei server finti è
    # dato esplicitamente per tutti i servizi (i test sul consenso mancante lo tolgono)
    config.scrivi_impostazioni({"ai_privacy_ok": {s: True for s in servizi.SERVIZI}})
    yield
    chiavi._SESSIONE.clear()


@pytest.fixture
def accesa(finto, monkeypatch):
    """Assistente acceso, servizio ollama sul server finto."""
    monkeypatch.setitem(servizi.URL_BASE, "ollama", finto.url)
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ollama"})
    return finto


def _documento(a, pid, pagine, nome="Decreto.pdf", tipo="decreto_nomina", totali=None, doc_id=None):
    did = doc_id or dominio.nuovo_id()
    a.esegui("INSERT INTO documento (id, percorso_id, tipo, nome_originale, sha256, byte, pagine, file_interno, "
             "caricato_il, caricato_da) VALUES (?,?,?,?,?,?,?,?,?,?)",
             (did, pid, tipo, nome, "0" * 64, 10, totali if totali is not None else len(pagine), "documenti/x", dominio.adesso(), "tutor"))
    for i, t in enumerate(pagine, 1):
        a.esegui("INSERT INTO testo_pagina (documento_id, pagina, testo) VALUES (?,?,?)", (did, i, t))
    return did


@pytest.fixture
def doc(archivio, percorso_tutor):
    return _documento(archivio, percorso_tutor["id"], [TESTO_P1, TESTO_P2, TESTO_P3])


def _compito_ai(doc_id, **kw):
    c = {"titolo": "Consegnare il bilancio iniziale", "descrizione": "Compilare il modulo.", "proprietario": "neoassunto",
         "fase": "bilancio_patto", "scadenza": "2026-10-31", "consegna_a": "segreteria",
         "citazione": {"documento_id": doc_id, "pagina": 2, "testo": "il bilancio iniziale delle competenze va consegnato"}}
    c.update(kw)
    return c


def _contenuto_ai(doc_id, **kw):
    """Il contenuto di una proposta come lo scrive proposte_da_uscita: i campi del compito, senza la citazione (che
    va nella colonna citazione). G11-02 (audit giro 11): crea rifiuta i campi non previsti per il tipo."""
    c = _compito_ai(doc_id, **kw)
    c.pop("citazione")
    return c


def _uscita_estrattore(doc_id, *compiti):
    return {"compiti": list(compiti) or [_compito_ai(doc_id)], "non_trovato": [], "pagine_lette": [1, 2, 3]}


def _n_compiti(a, pid):
    return a.riga("SELECT COUNT(*) AS n FROM compito WHERE percorso_id = ? AND origine = 'ai_approvato'", (pid,))["n"]


# ------------------------------------------------------------------ C28

def test_spento_default(archivio, percorso_tutor, doc, finto, monkeypatch):
    assert config.IMPOSTAZIONI_PREDEFINITE["ai_attiva"] is False
    assert config.leggi_impostazioni()["ai_attiva"] is False
    for k in servizi.URL_BASE:
        monkeypatch.setitem(servizi.URL_BASE, k, finto.url)
    pid = percorso_tutor["id"]
    for sv in ("openai", "anthropic", "gemini", "ollama"):
        with pytest.raises(ErroreDominio, match="spento"):
            servizi.chiama(sv, "s", "u", "m", "chiave-x")
    config.scrivi_impostazioni({"ai_servizio": "ollama"})
    with pytest.raises(ErroreDominio, match="spento"):
        coordinatore.esegui(archivio, "tutor", pid, "cosa scade?", None)
    with pytest.raises(ErroreDominio, match="spento"):
        ponte.prepara(archivio, pid, "lettore_documenti", "x", [doc])
    with pytest.raises(ErroreDominio, match="spento"):
        ponte.importa(archivio, "tutor", pid, "pianificatore", '{"piano":[],"punti_aperti":[]}')
    assert finto.richieste == []  # nessuna chiamata di rete è partita


def test_spento_nessuna_rete_nemmeno_tentata(archivio, percorso_tutor, monkeypatch):
    def vietato(*a, **k):
        raise AssertionError("tentata una chiamata di rete con assistente spento")
    monkeypatch.setattr(servizi, "_apri", vietato)
    with pytest.raises(ErroreDominio, match="spento"):
        servizi.chiama("ollama", "s", "u", "m", None)
    with pytest.raises(ErroreDominio, match="spento"):
        coordinatore.esegui(archivio, "tutor", percorso_tutor["id"], "x", None)


# ------------------------------------------------------------------ C26: un test per provider

def test_provider_openai(accesa, monkeypatch):
    monkeypatch.setitem(servizi.URL_BASE, "openai", accesa.url + "/v1")
    config.scrivi_impostazioni({"ai_servizio": "openai"})
    accesa.coda.append({"choices": [{"message": {"role": "assistant", "content": '{"ok": 1}'}, "finish_reason": "stop"}]})
    testo = servizi.chiama("openai", "SISTEMA", "UTENTE", "gpt-test", "sk-segreta")
    assert testo == '{"ok": 1}'
    r = accesa.richieste[0]
    assert r["percorso"] == "/v1/chat/completions"
    assert r["intestazioni"]["authorization"] == "Bearer sk-segreta"
    assert r["corpo"]["model"] == "gpt-test"
    assert r["corpo"]["messages"] == [{"role": "system", "content": "SISTEMA"}, {"role": "user", "content": "UTENTE"}]
    assert r["corpo"]["response_format"] == {"type": "json_object"}


def test_provider_anthropic(accesa, monkeypatch):
    monkeypatch.setitem(servizi.URL_BASE, "anthropic", accesa.url)
    accesa.coda.append({"content": [{"type": "thinking", "thinking": "..."}, {"type": "text", "text": '{"a":'},
                                    {"type": "text", "text": " 2}"}], "stop_reason": "end_turn"})
    assert servizi.chiama("anthropic", "SISTEMA", "UTENTE", "claude-test", "ak-segreta") == '{"a": 2}'
    r = accesa.richieste[0]
    assert r["percorso"] == "/v1/messages"
    assert r["intestazioni"]["x-api-key"] == "ak-segreta"
    assert r["intestazioni"]["anthropic-version"]
    assert r["corpo"]["model"] == "claude-test"
    assert r["corpo"]["system"] == "SISTEMA"
    assert r["corpo"]["messages"] == [{"role": "user", "content": "UTENTE"}]
    assert r["corpo"]["max_tokens"] > 0


def test_provider_gemini(accesa, monkeypatch):
    monkeypatch.setitem(servizi.URL_BASE, "gemini", accesa.url + "/v1beta")
    accesa.coda.append({"candidates": [{"content": {"role": "model", "parts": [{"text": '{"g": 3}'}]},
                                        "finishReason": "STOP"}]})
    assert servizi.chiama("gemini", "SISTEMA", "UTENTE", "gemini-test", "gk-segreta") == '{"g": 3}'
    r = accesa.richieste[0]
    assert r["percorso"] == "/v1beta/models/gemini-test:generateContent"
    assert r["intestazioni"]["x-goog-api-key"] == "gk-segreta"
    assert "gk-segreta" not in r["percorso"]  # la chiave non viaggia nell'indirizzo
    assert r["corpo"]["systemInstruction"] == {"parts": [{"text": "SISTEMA"}]}
    assert r["corpo"]["contents"] == [{"role": "user", "parts": [{"text": "UTENTE"}]}]
    assert r["corpo"]["generationConfig"]["responseMimeType"] == "application/json"


def test_provider_ollama(accesa):
    accesa.coda.append({"model": "m", "message": {"role": "assistant", "content": '{"o": 4}'}, "done": True,
                       "done_reason": "stop"})
    assert servizi.chiama("ollama", "SISTEMA", "UTENTE", "llama-test", None) == '{"o": 4}'
    r = accesa.richieste[0]
    assert r["percorso"] == "/api/chat"
    assert r["corpo"]["model"] == "llama-test"
    assert r["corpo"]["stream"] is False
    assert r["corpo"]["format"] == "json"
    assert r["corpo"]["messages"] == [{"role": "system", "content": "SISTEMA"}, {"role": "user", "content": "UTENTE"}]
    assert "authorization" not in r["intestazioni"]


def test_provider_ollama_url_dalle_impostazioni(finto, monkeypatch):
    monkeypatch.setitem(servizi.URL_BASE, "ollama", None)
    config.scrivi_impostazioni({"ai_attiva": True, "ollama_url": finto.url})
    finto.coda.append({"message": {"content": "ciao"}, "done": True, "done_reason": "stop"})
    assert servizi.chiama("ollama", "s", "u", "m", None) == "ciao"


@pytest.mark.parametrize("servizio,base", [("openai", "/v1"), ("anthropic", ""), ("gemini", "/v1beta")])
def test_provider_chiave_obbligatoria(accesa, monkeypatch, servizio, base):
    monkeypatch.setitem(servizi.URL_BASE, servizio, accesa.url + base)
    with pytest.raises(ErroreDominio, match="Manca la chiave"):
        servizi.chiama(servizio, "s", "u", "m", None)
    assert accesa.richieste == []


@pytest.mark.parametrize("servizio,corpo", [
    ("openai", {"choices": []}), ("openai", {"choices": [{"message": {"content": None}, "finish_reason": "stop"}]}),
    ("anthropic", {"content": [{"type": "tool_use"}], "stop_reason": "end_turn"}), ("anthropic", {"id": "x"}),
    ("gemini", {"candidates": []}), ("gemini", {"promptFeedback": {"blockReason": "SAFETY"}}),
    ("ollama", {"done": True, "done_reason": "stop"}),
])
def test_provider_risposta_inattesa(accesa, monkeypatch, servizio, corpo):
    monkeypatch.setitem(servizi.URL_BASE, servizio, accesa.url if servizio != "ollama" else accesa.url)
    accesa.coda.append(corpo)
    with pytest.raises(ErroreDominio, match="risposta inattesa"):
        servizi.chiama(servizio, "s", "u", "m", "k")


def test_provider_risposta_non_json(accesa, monkeypatch):
    accesa.coda.append("<html>non json</html>")
    with pytest.raises(ErroreDominio, match="formato leggibile"):
        servizi.chiama("ollama", "s", "u", "m", None)


@pytest.mark.parametrize("stato,atteso", [(401, "chiave non valida"), (403, "chiave non valida"),
                                          (429, "quota esaurita o limite di richieste"), (500, "errore 500"),
                                          (404, "non trovato")])
def test_provider_errori_http_senza_chiave(accesa, monkeypatch, stato, atteso):
    monkeypatch.setitem(servizi.URL_BASE, "openai", accesa.url + "/v1")
    segreto = "sk-MOLTO-SEGRETA-123"
    accesa.fissa = (stato, {"error": {"message": f"Incorrect API key provided: {segreto}"}}, 0)
    with pytest.raises(ErroreDominio) as e:
        servizi.chiama("openai", "s", "u", "m", segreto)
    assert atteso in e.value.messaggio
    assert segreto not in e.value.messaggio and segreto not in str(e.value)


def test_provider_non_raggiungibile(accesa, monkeypatch):
    with pytest.raises(ErroreDominio, match="servizio non raggiungibile"):
        monkeypatch.setitem(servizi.URL_BASE, "openai", "http://127.0.0.1:9/v1")
        servizi.chiama("openai", "s", "u", "m", "k")
    monkeypatch.setitem(servizi.URL_BASE, "ollama", "http://127.0.0.1:9")
    with pytest.raises(ErroreDominio, match=r"Ollama non è raggiungibile all'indirizzo http://127\.0\.0\.1:9\."):
        servizi.chiama("ollama", "s", "u", "m", None)


def test_provider_timeout(accesa, monkeypatch):
    monkeypatch.setattr(servizi, "TIMEOUT_OLLAMA", 0.3)   # D-114: Ollama ha un tempo d'attesa suo
    accesa.fissa = (200, {"message": {"content": "tardi"}, "done": True, "done_reason": "stop"}, 1.5)
    with pytest.raises(ErroreDominio, match="tempo scaduto"):
        servizi.chiama("ollama", "s", "u", "m", None)


def test_chiama_ponte_e_servizio_ignoto(accesa):
    with pytest.raises(ErroreDominio, match="ponte.prepara"):
        servizi.chiama("ponte", "s", "u", "m", None)
    with pytest.raises(ErroreDominio, match="sconosciuto"):
        servizi.chiama("pippo", "s", "u", "m", None)


# ------------------------------------------------------------------ C29

@pytest.fixture
def senza_portachiavi():
    """Forza il ramo "portachiavi non disponibile" su ogni sistema (su Windows e macOS il portachiavi
    c'è davvero: senza questa fixture il test dipendeva dalla macchina — trovato dalla CI, rev02)."""
    import keyring
    from keyring.backends import fail
    originale = keyring.get_keyring()
    keyring.set_keyring(fail.Keyring())
    yield
    keyring.set_keyring(originale)


def test_chiave_non_su_disco(cartella_dati, archivio, senza_portachiavi):
    segreto = "sk-proj-QUESTA-NON-DEVE-ESSERE-SU-DISCO-9876"
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "openai"})
    cartella_dati.joinpath("documenti", "x.txt").write_text("altro", encoding="utf-8")
    esito = chiavi.imposta_chiave("openai", segreto)
    assert esito["persistente"] is False  # portachiavi forzato a 'fail' dalla fixture
    assert esito["avviso"] and "portachiavi" in esito["avviso"]
    assert segreto not in esito["avviso"]
    assert chiavi.leggi_chiave("openai") == segreto  # vale per la sessione
    trovati = [str(p) for p in cartella_dati.rglob("*") if p.is_file() and segreto.encode() in p.read_bytes()]
    assert trovati == []
    assert any(p.is_file() for p in cartella_dati.rglob("*"))  # la scansione ha qualcosa da scandire
    chiavi.elimina_chiave("openai")
    assert chiavi.leggi_chiave("openai") is None


def test_chiave_portachiavi_disponibile(monkeypatch):
    keyring = pytest.importorskip("keyring")
    from keyring.backend import KeyringBackend

    class Memoria(KeyringBackend):
        priority = 1
        dati: dict = {}

        def set_password(self, s, u, p):
            self.dati[(s, u)] = p

        def get_password(self, s, u):
            return self.dati.get((s, u))

        def delete_password(self, s, u):
            self.dati.pop((s, u), None)

    originale = keyring.get_keyring()
    keyring.set_keyring(Memoria())
    # G59-01: un backend definito nel test non è fra quelli di sistema; qui lo si dichiara sicuro per provare il resto
    monkeypatch.setattr(chiavi, "_backend_sicuro", lambda b: True)
    try:
        esito = chiavi.imposta_chiave("anthropic", "ak-1")
        assert esito == {"persistente": True, "avviso": ""}
        assert chiavi._SESSIONE == {}
        assert chiavi.leggi_chiave("anthropic") == "ak-1"
        chiavi.elimina_chiave("anthropic")
        assert chiavi.leggi_chiave("anthropic") is None
    finally:
        keyring.set_keyring(originale)


def test_chiavi_servizi_senza_chiave_e_errori():
    assert chiavi.imposta_chiave("ollama", "x")["persistente"] is False
    assert chiavi.leggi_chiave("ollama") is None and chiavi.leggi_chiave("ponte") is None
    with pytest.raises(ErroreDominio, match="sconosciuto"):
        chiavi.imposta_chiave("pippo", "x")
    with pytest.raises(ErroreDominio, match="vuota"):
        chiavi.imposta_chiave("openai", "   ")
    with pytest.raises(ValueError):  # la configurazione rifiuta le chiavi
        config.scrivi_impostazioni({"api_key": "x"})


# ------------------------------------------------------------------ C23

@pytest.mark.parametrize("testo", [
    "il bilancio iniziale delle competenze va consegnato entro il 31 ottobre 2026",   # sillabazione e a capo
    "IL BILANCIO   INIZIALE\ndelle competenze va consegnato",                          # maiuscole, spazi, a capo
    "Il «patto per lo sviluppo professionale» si firma",                                # virgolette originali
    "Il “patto per lo sviluppo professionale” si firma",                                # virgolette tipografiche
    'Il "patto per lo sviluppo professionale" si firma',                                # virgolette dritte
])
def test_verifica_citazione(archivio, percorso_tutor, doc, testo):
    p = proposte.crea(archivio, percorso_tutor["id"], "estrattore_scadenze", "nuovo_compito", {"titolo": "x"},
                      {"documento_id": doc, "pagina": 2, "testo": testo})
    assert p["verifica_citazione"] == "trovata"


def test_verifica_citazione_non_trovata_e_assente(archivio, percorso_tutor, doc):
    pid = percorso_tutor["id"]

    def crea(cit):
        return proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito", {"titolo": "x"}, cit)

    inventata = crea({"documento_id": doc, "pagina": 2, "testo": "la scadenza è il 15 novembre per tutti i docenti"})
    assert inventata["verifica_citazione"] == "non_trovata"
    altra = crea({"documento_id": doc, "pagina": 1, "testo": "Le attività di peer to peer sono riportate nel registro"})
    assert altra["verifica_citazione"] == "non_trovata"
    assert altra["contenuto"]["nota_verifica"] == "lo stesso brano compare a pagina 3 del testo letto dal programma: controlla sull'originale"  # D-058
    pagina_assente = crea({"documento_id": doc, "pagina": 99, "testo": "il bilancio iniziale delle competenze"})
    assert pagina_assente["verifica_citazione"] == "non_trovata"
    doc_ignoto = crea({"documento_id": "inesistente", "pagina": 2, "testo": "il bilancio iniziale delle competenze"})
    assert doc_ignoto["verifica_citazione"] == "non_trovata"
    troppo_corta = crea({"documento_id": doc, "pagina": 2, "testo": "il"})
    assert troppo_corta["verifica_citazione"] == "non_trovata"
    assert crea(None)["verifica_citazione"] == "assente"
    assert crea({"documento_id": doc, "pagina": 2, "testo": "  "})["verifica_citazione"] == "assente"


def test_verifica_citazione_documento_di_altro_percorso(archivio, percorso_tutor, doc):
    altro = dominio.crea_percorso(archivio, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune"})
    p = proposte.crea(archivio, altro["id"], "estrattore_scadenze", "nuovo_compito", {"titolo": "x"},
                      {"documento_id": doc, "pagina": 2, "testo": "il bilancio iniziale delle competenze"})
    assert p["verifica_citazione"] == "non_trovata"


def test_risposta_con_piu_citazioni(archivio, percorso_tutor, doc):
    buona = {"documento_id": doc, "pagina": 3, "testo": "le attività di peer to peer sono riportate"}
    cattiva = {"documento_id": doc, "pagina": 3, "testo": "una frase che nel documento non esiste affatto"}
    pid = percorso_tutor["id"]
    p = proposte.crea(archivio, pid, "lettore_documenti", "risposta", {"risposta": "r", "citazioni": [buona]}, None)
    assert p["verifica_citazione"] == "trovata" and {k: p["citazione"][k] for k in buona} == buona
    p = proposte.crea(archivio, pid, "lettore_documenti", "risposta", {"risposta": "r", "citazioni": [buona, cattiva]}, None)
    assert p["verifica_citazione"] == "non_trovata"
    p = proposte.crea(archivio, pid, "lettore_documenti", "risposta", {"risposta": "r", "citazioni": []}, None)
    assert p["verifica_citazione"] == "assente"


# ------------------------------------------------------------------ C22, C24

def test_nessun_effetto_senza_approvazione(archivio, percorso_tutor, doc, accesa):
    pid = percorso_tutor["id"]
    prima = len(dominio.elenco_compiti(archivio, "tutor", pid))
    accesa.coda += [accesa.ollama({"passi": [{"subagente": "estrattore_scadenze", "documenti": [doc], "istruzione": "scadenze"}]}),
                    accesa.ollama(_uscita_estrattore(doc, _compito_ai(doc), _compito_ai(doc, titolo="Secondo compito")))]
    r = coordinatore.esegui(archivio, "tutor", pid, "Cosa devo consegnare?", [doc])
    assert len(r["proposte"]) == 2 and all(p["stato"] == "in_attesa" for p in r["proposte"])
    assert len(dominio.elenco_compiti(archivio, "tutor", pid)) == prima  # nessun compito alla ricezione
    assert dominio.elenco_punti(archivio, pid) == []
    # approvazione una per volta: approvarne una non tocca l'altra
    esito = proposte.approva(archivio, "tutor", r["proposte"][0]["id"], None)
    assert len(dominio.elenco_compiti(archivio, "tutor", pid)) == prima + 1
    assert esito["creato"]["origine"] == "ai_approvato"
    assert [p["stato"] for p in proposte.elenco(archivio, pid)] == ["approvata", "in_attesa"]
    assert len(proposte.elenco(archivio, pid, "in_attesa")) == 1


def test_proposta_gia_decisa(archivio, percorso_tutor, doc):
    pid = percorso_tutor["id"]
    p = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito", _contenuto_ai(doc), _compito_ai(doc)["citazione"])
    proposte.approva(archivio, "tutor", p["id"], None)
    n = _n_compiti(archivio, pid)
    with pytest.raises(ErroreDominio, match="già stata approvata"):
        proposte.approva(archivio, "tutor", p["id"], None)
    with pytest.raises(ErroreDominio, match="già stata approvata"):
        proposte.rifiuta(archivio, p["id"])
    assert _n_compiti(archivio, pid) == n
    q = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito", _contenuto_ai(doc), None)
    r = proposte.rifiuta(archivio, q["id"])
    assert r["stato"] == "rifiutata" and r["decisa_il"]
    with pytest.raises(ErroreDominio, match="già stata rifiutata"):
        proposte.approva(archivio, "tutor", q["id"], None)
    assert _n_compiti(archivio, pid) == n
    with pytest.raises(ErroreDominio, match="non trovata"):
        proposte.approva(archivio, "tutor", "inesistente", None)


def test_contrassegno(archivio, percorso_tutor, doc):
    pid = percorso_tutor["id"]
    # R02 (audit giro 1): "documento" solo se la citazione è trovata E contiene la data proposta
    cit_con_data = {"documento_id": doc, "pagina": 2, "testo": "va consegnato entro il 31 ottobre 2026"}
    buona = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito", _contenuto_ai(doc), cit_con_data)
    # G2-06 (audit giro 2): serve anche la conferma esplicita che la data sia la scadenza del compito
    c = proposte.approva(archivio, "tutor", buona["id"], {"conferma_data_documentale": True})["creato"]
    assert "[citazione non verificata]" not in c["fonte"] and "[data non presente" not in c["fonte"]
    assert c["fonte"].startswith("Decreto.pdf p. 2: «va consegnato entro il 31 ottobre 2026»")
    # D-054: anche con citazione trovata, data nel brano e conferma la data è «inserita da te»
    assert c["scadenza"] == "2026-10-31" and c["natura_scadenza"] == "utente"
    # citazione vera ma senza la data: la data non è "letta nel documento"
    senza_data = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito", _contenuto_ai(doc),
                               _compito_ai(doc)["citazione"])
    c = proposte.approva(archivio, "tutor", senza_data["id"], None)["creato"]
    assert c["natura_scadenza"] == "utente" and c["fonte"].endswith("[data non presente nella citazione]")
    falsa_cit = {"documento_id": doc, "pagina": 2, "testo": "frase che il documento non contiene proprio"}
    falsa = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito", _contenuto_ai(doc), falsa_cit)
    c = proposte.approva(archivio, "tutor", falsa["id"], None)["creato"]
    assert c["fonte"].endswith("[citazione non verificata]")
    assert c["natura_scadenza"] == "utente"  # R02: data con citazione non verificata non è "documento"
    assente = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito", _contenuto_ai(doc, scadenza=None), None)
    c = proposte.approva(archivio, "tutor", assente["id"], None)["creato"]
    assert "[citazione non verificata]" in c["fonte"]
    assert c["scadenza"] is None and c["natura_scadenza"] == "nessuna"  # nessuna data inventata (I1)


def test_approvazione_con_modifiche_e_tipi(archivio, percorso_tutor, doc):
    pid = percorso_tutor["id"]
    cont = {k: v for k, v in _compito_ai(doc).items() if k != "citazione"}
    p = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito", cont, _compito_ai(doc)["citazione"])
    c = proposte.approva(archivio, "neoassunto", p["id"], {"titolo": "Titolo corretto", "scadenza": "2026-11-05"})["creato"]
    assert c["titolo"] == "Titolo corretto" and c["scadenza"] == "2026-11-05"
    assert c["natura_scadenza"] == "utente" and c["creato_da"] == "neoassunto"  # l'ha cambiata l'utente
    assert proposte.leggi(archivio, p["id"])["contenuto"]["titolo"] == "Titolo corretto"
    # punto aperto
    q = proposte.crea(archivio, pid, "pianificatore", "punto_aperto",
                      {"domanda": "Quando si consegna il registro?", "cosa_dicono_documenti": "n.d.", "a_chi_chiedere": "DS"}, None)
    r = proposte.approva(archivio, "tutor", q["id"], None)
    assert r["creato"]["domanda"] == "Quando si consegna il registro?"
    assert [x["domanda"] for x in dominio.elenco_punti(archivio, pid)] == ["Quando si consegna il registro?"]
    # risposta: solo cambio di stato
    prima = (len(dominio.elenco_compiti(archivio, "tutor", pid)), len(dominio.elenco_punti(archivio, pid)))
    s = proposte.crea(archivio, pid, "lettore_documenti", "risposta", {"risposta": "ok"}, None)
    assert proposte.approva(archivio, "tutor", s["id"], None)["creato"] is None
    assert (len(dominio.elenco_compiti(archivio, "tutor", pid)), len(dominio.elenco_punti(archivio, pid))) == prima


def test_approvazione_non_valida_lascia_in_attesa(archivio, percorso_tutor, doc):
    pid = percorso_tutor["id"]
    p = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito",
                      {"titolo": "x", "fase": "fase_inventata", "proprietario": "tutor"}, None)
    with pytest.raises(ErroreDominio, match="Fase non valida"):
        proposte.approva(archivio, "tutor", p["id"], None)
    assert proposte.leggi(archivio, p["id"])["stato"] == "in_attesa"
    ok = proposte.approva(archivio, "tutor", p["id"], {"fase": "avvio"})
    assert ok["creato"]["fase"] == "avvio"


# ------------------------------------------------------------------ C25

def _piano(*passi):
    return {"message": {"content": json.dumps({"passi": list(passi)})}, "done": True, "done_reason": "stop"}


def test_piano_subagente_ignoto(archivio, percorso_tutor, doc, accesa):
    pid = percorso_tutor["id"]
    accesa.coda += [_piano({"subagente": "mago_della_scuola", "documenti": [doc], "istruzione": "x"}),
                    accesa.ollama(_uscita_estrattore(doc))]
    with pytest.raises(ErroreDominio, match="subagente inesistente"):
        coordinatore.esegui(archivio, "tutor", pid, "aiutami", [doc])
    assert len(accesa.richieste) == 1  # solo la richiesta del piano: nessun passo eseguito
    assert proposte.elenco(archivio, pid) == []


@pytest.mark.parametrize("piano,atteso", [
    ({"passi": [{"subagente": "lettore_documenti", "documenti": ["non-esiste"], "istruzione": "x"}]}, "documento inesistente"),
    ({"passi": [{"subagente": "lettore_documenti", "documenti": [], "istruzione": "x"}]}, "almeno un documento"),
    ({"passi": []}, "vuoto"),
    ({"niente": 1}, "manca l'elenco 'passi'"),
    ({"passi": ["lettore_documenti"]}, "Passo 1"),
])
def test_piano_non_valido(archivio, percorso_tutor, doc, accesa, piano, atteso):
    accesa.coda.append({"message": {"content": json.dumps(piano)}, "done": True, "done_reason": "stop"})
    with pytest.raises(ErroreDominio, match=atteso):
        coordinatore.esegui(archivio, "tutor", percorso_tutor["id"], "aiutami", [doc])
    assert len(accesa.richieste) == 1


def test_piano_troppi_passi(archivio, percorso_tutor, doc, accesa):
    passo = {"subagente": "lettore_documenti", "documenti": [doc], "istruzione": "x"}
    accesa.coda.append(_piano(*[passo] * 5))
    with pytest.raises(ErroreDominio, match="massimo è 4"):
        coordinatore.esegui(archivio, "tutor", percorso_tutor["id"], "aiutami", [doc])
    assert len(accesa.richieste) == 1


def test_piano_json_non_valido(archivio, percorso_tutor, doc, accesa):
    accesa.coda.append({"message": {"content": "Ecco il piano: prima leggo i documenti, poi rispondo."}, "done": True,
                       "done_reason": "stop"})
    with pytest.raises(ErroreDominio, match="non è JSON valido"):
        coordinatore.esegui(archivio, "tutor", percorso_tutor["id"], "aiutami", [doc])
    assert len(accesa.richieste) == 1


def test_coordinatore_documento_non_scelto_non_e_disponibile(archivio, percorso_tutor, doc, accesa):
    altro = _documento(archivio, percorso_tutor["id"], ["Altro testo."], nome="Altro.pdf")
    accesa.coda.append(_piano({"subagente": "lettore_documenti", "documenti": [altro], "istruzione": "x"}))
    with pytest.raises(ErroreDominio, match="inesistente o non disponibile"):
        coordinatore.esegui(archivio, "tutor", percorso_tutor["id"], "aiutami", [doc])


def test_coordinatore_ponte_rifiutato(archivio, percorso_tutor):
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte"})
    with pytest.raises(ErroreDominio, match="ponte.prepara"):
        coordinatore.esegui(archivio, "tutor", percorso_tutor["id"], "x", None)


def test_coordinatore_esecuzione_completa(archivio, percorso_tutor, doc, accesa):
    pid = percorso_tutor["id"]
    config.scrivi_impostazioni({"max_caratteri_documento": len(f"[pagina 1]\n{TESTO_P1}\n") + 5})
    accesa.coda += [
        _piano({"subagente": "estrattore_scadenze", "documenti": [doc], "istruzione": "cerca le scadenze"},
               {"subagente": "pianificatore", "documenti": [doc], "istruzione": "piano"}),
        accesa.ollama({**_uscita_estrattore(doc, _compito_ai(doc, citazione={"documento_id": doc, "pagina": 1,
                                         "testo": "il tutor accompagna il docente neoassunto"})), "pagine_lette": [1]}),
        accesa.ollama({"piano": [], "punti_aperti": [{"domanda": "Chi firma il patto?", "cosa_dicono_documenti": "non letto",
                                                       "a_chi_chiedere": "DS"}]}),
    ]
    r = coordinatore.esegui(archivio, "tutor", pid, "Cosa devo fare?", [doc])
    assert [p["subagente"] for p in r["piano"]] == ["estrattore_scadenze", "pianificatore"]
    assert r["piano"][1]["documenti"] == []  # il pianificatore non riceve documenti
    assert r["errori"] == []
    assert [p["tipo"] for p in r["proposte"]] == ["nuovo_compito", "punto_aperto"]
    assert r["proposte"][0]["verifica_citazione"] == "trovata"
    # copertura dichiarata nel risultato e nel prompt
    assert r["copertura"] == [{"documento_id": doc, "pagine_incluse": [1], "pagine_totali": 3, "troncato": True,
                               "senza_pagine": False, "ultima_pagina_parziale": False, "pagine_senza_testo": [],
                               "testo_disponibile": True,  # G7-02 (audit giro 7)
                               "dichiarazione": "Decreto.pdf: incluse le pagine 1 su 3 (il testo è stato TRONCATO: il "
                                                "resto del documento non è stato fornito)."}]
    prompt = accesa.richieste[1]["corpo"]["messages"][1]["content"]
    assert "incluse le pagine 1 su 3" in prompt and "TRONCATO" in prompt
    assert "[pagina 2]" not in prompt  # il testo oltre il limite non è stato inviato
    assert "SCHEMA JSON" in prompt
    assert "Chi firma" not in accesa.richieste[2]["corpo"]["messages"][1]["content"]
    assert "COMPITI DEL PERCORSO" in accesa.richieste[2]["corpo"]["messages"][1]["content"]


def test_coordinatore_pagine_dichiarate_non_inviate(archivio, percorso_tutor, doc, accesa):
    config.scrivi_impostazioni({"max_caratteri_documento": len(f"[pagina 1]\n{TESTO_P1}\n") + 5})
    accesa.coda += [_piano({"subagente": "estrattore_scadenze", "documenti": [doc], "istruzione": "x"}),
                    accesa.ollama(_uscita_estrattore(doc))]  # dichiara le pagine 1-3, ne ha ricevuta una
    r = coordinatore.esegui(archivio, "tutor", percorso_tutor["id"], "scadenze?", [doc])
    assert len(r["errori"]) == 1 and "pagine che non gli sono state inviate (2, 3)" in r["errori"][0]
    assert len(r["proposte"]) == 1  # la proposta resta, con la sua verifica della citazione


def test_coordinatore_uscita_non_conforme(archivio, percorso_tutor, doc, accesa):
    pid = percorso_tutor["id"]
    cattiva = _uscita_estrattore(doc)
    cattiva["compiti"][0]["scadenza"] = "31/10/2026"
    accesa.coda += [_piano({"subagente": "estrattore_scadenze", "documenti": [doc], "istruzione": "x"}), accesa.ollama(cattiva)]
    r = coordinatore.esegui(archivio, "tutor", pid, "scadenze?", [doc])
    assert r["proposte"] == [] and len(r["errori"]) == 1 and "AAAA-MM-GG" in r["errori"][0]
    assert proposte.elenco(archivio, pid) == []


def test_coordinatore_errore_del_servizio_nel_passo(archivio, percorso_tutor, doc, accesa):
    accesa.coda.append(_piano({"subagente": "lettore_documenti", "documenti": [doc], "istruzione": "x"}))
    accesa.coda.append("non json")
    r = coordinatore.esegui(archivio, "tutor", percorso_tutor["id"], "domanda", [doc])
    assert r["proposte"] == [] and "Passo 1" in r["errori"][0]


# ------------------------------------------------------------------ subagenti

def test_valida_uscita(doc):
    for nome, s in subagenti.SUBAGENTI.items():
        assert subagenti.valida_uscita(nome, s["esempio"]) == [], nome
    ok = _uscita_estrattore(doc)
    assert subagenti.valida_uscita("estrattore_scadenze", ok) == []
    def con(**kw):
        d = json.loads(json.dumps(ok)); d["compiti"][0].update(kw); return d
    assert any("fase" in e for e in subagenti.valida_uscita("estrattore_scadenze", con(fase="inventata")))
    assert any("AAAA-MM-GG" in e for e in subagenti.valida_uscita("estrattore_scadenze", con(scadenza="2026/10/31")))
    assert any("non è una data esistente" in e for e in subagenti.valida_uscita("estrattore_scadenze", con(scadenza="2026-02-31")))
    assert subagenti.valida_uscita("estrattore_scadenze", con(scadenza=None)) == []
    assert subagenti.valida_uscita("estrattore_scadenze", con(citazione=None)) == []
    assert any("pagina" in e for e in subagenti.valida_uscita(
        "estrattore_scadenze", con(citazione={"documento_id": "d", "pagina": "2", "testo": "t"})))
    assert any("titolo" in e and "vuoto" in e for e in subagenti.valida_uscita("estrattore_scadenze", con(titolo=" ")))
    d = json.loads(json.dumps(ok)); del d["pagine_lette"]
    assert any("pagine_lette" in e for e in subagenti.valida_uscita("estrattore_scadenze", d))
    assert subagenti.valida_uscita("lettore_documenti", [1]) != []
    assert subagenti.valida_uscita("lettore_documenti", {"risposta": "x", "citazioni": [], "non_riscontrato": 5}) != []
    assert subagenti.valida_uscita("nessuno", {}) != []


def test_testo_documento_troncamento(archivio, percorso_tutor):
    pid = percorso_tutor["id"]
    d = _documento(archivio, pid, ["a" * 100, "b" * 100, "c" * 100], totali=5)
    t = subagenti._testo_documento(archivio, d, 10_000)
    # G7-02 (audit giro 7): le pagine 4-5 non hanno testo: non sono «troncate» (non c'era nulla da mandare) ma
    # dichiarate senza testo
    assert t["pagine_incluse"] == [1, 2, 3] and t["pagine_totali"] == 5 and t["troncato"] is False
    assert t["pagine_senza_testo"] == [4, 5]
    assert t["testo"].startswith("[pagina 1]\n")
    t = subagenti._testo_documento(archivio, d, 250)
    assert t["pagine_incluse"] == [1, 2] and t["troncato"] is True and "c" * 100 not in t["testo"]
    t = subagenti._testo_documento(archivio, d, 50)
    assert t["pagine_incluse"] == [1] and t["ultima_pagina_parziale"] is True and len(t["testo"]) == 50
    pieno = _documento(archivio, pid, ["x", "y"])
    t = subagenti._testo_documento(archivio, pieno, 10_000)
    assert t["troncato"] is False and t["pagine_incluse"] == [1, 2]
    with pytest.raises(ErroreDominio):
        subagenti._testo_documento(archivio, "inesistente", 10)


# ------------------------------------------------------------------ C27

def test_ponte_prepara(archivio, percorso_tutor, doc):
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte", "max_caratteri_documento": len(f"[pagina 1]\n{TESTO_P1}\n[pagina 2]\n{TESTO_P2}\n") + 3})
    r = ponte.prepara(archivio, percorso_tutor["id"], "estrattore_scadenze", "Elenca cosa devo consegnare.", [doc])
    m = r["messaggio"]
    sub = subagenti.SUBAGENTI["estrattore_scadenze"]
    assert sub["prompt_sistema"] in m                          # istruzioni del subagente
    assert "Elenca cosa devo consegnare." in m                 # richiesta
    assert json.dumps(sub["schema"], ensure_ascii=False, indent=2) in m   # schema JSON atteso
    assert "ESEMPIO DI RISPOSTA" in m and '"compiti"' in m
    assert "[pagina 1]" in m and "[pagina 2]" in m and "[pagina 3]" not in m
    assert f"incluse le pagine 1–2 su 3" in m                  # copertura dichiarata
    assert doc in m                                            # il modello può citare il documento_id
    assert m.rstrip().endswith("Rispondi solo con l'oggetto JSON, senza testo prima o dopo e in un solo blocco.")  # D-086
    assert r["copertura"] == [{"documento_id": doc, "pagine_incluse": [1, 2], "pagine_totali": 3, "troncato": True,
                               "senza_pagine": False, "ultima_pagina_parziale": False, "pagine_senza_testo": [],
                               "testo_disponibile": True,  # G7-02 (audit giro 7)
                               "dichiarazione": "Decreto.pdf: incluse le pagine 1–2 su 3 (il testo è stato TRONCATO: "
                                                "il resto del documento non è stato fornito)."}]


def test_ponte_prepara_senza_rete_e_senza_chiave(archivio, percorso_tutor, doc, monkeypatch):
    def vietato(*a, **k):
        raise AssertionError("rete")
    monkeypatch.setattr(servizi, "_apri", vietato)
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte"})
    ponte.prepara(archivio, percorso_tutor["id"], "lettore_documenti", "domanda", [doc])
    r = ponte.prepara(archivio, percorso_tutor["id"], "pianificatore", "", None)
    assert "COMPITI DEL PERCORSO" in r["messaggio"] and r["copertura"] == []
    with pytest.raises(ErroreDominio, match="almeno un documento"):
        ponte.prepara(archivio, percorso_tutor["id"], "lettore_documenti", "d", [])
    with pytest.raises(ErroreDominio, match="sconosciuto"):
        ponte.prepara(archivio, percorso_tutor["id"], "boh", "d", [doc])


def test_ponte_importa(archivio, percorso_tutor, doc):
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte"})
    pid = percorso_tutor["id"]
    puro = json.dumps(_uscita_estrattore(doc))
    # D-086 (decisione del committente): solo il JSON, o un unico blocco con testo intorno senza parentesi { o [
    for incollato in (puro, "```json\n" + puro + "\n```", "Certo! Ecco il risultato:\n```json\n" + puro + "\n```\nSpero sia utile."):
        r = ponte.importa(archivio, "tutor", pid, "estrattore_scadenze", incollato)
        assert len(r["proposte"]) == 1 and r["proposte"][0]["stato"] == "in_attesa"
    assert _n_compiti(archivio, pid) == 0  # solo proposte


def test_ponte_importa_non_valido(archivio, percorso_tutor, doc):
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte"})
    pid = percorso_tutor["id"]
    with pytest.raises(ErroreDominio, match="nessun oggetto JSON"):
        ponte.importa(archivio, "tutor", pid, "estrattore_scadenze", "Mi dispiace, non posso aiutarti.")
    with pytest.raises(ErroreDominio, match="non è JSON valido"):
        ponte.importa(archivio, "tutor", pid, "estrattore_scadenze", '{"compiti": [ {"titolo": “x”} ]}')
    cattivo = _uscita_estrattore(doc)
    cattivo["compiti"][0]["fase"] = "inventata"
    del cattivo["non_trovato"]
    with pytest.raises(ErroreDominio) as e:
        ponte.importa(archivio, "tutor", pid, "estrattore_scadenze", json.dumps(cattivo))
    assert "fase" in e.value.messaggio and "non_trovato" in e.value.messaggio  # elenca gli errori
    assert proposte.elenco(archivio, pid) == []
    with pytest.raises(ErroreDominio, match="sconosciuto"):
        ponte.importa(archivio, "tutor", pid, "boh", puro_vuoto := "{}")


def test_ponte_pianificatore_scarta_compiti_ignoti(archivio, percorso_tutor):
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte"})
    pid = percorso_tutor["id"]
    vero = archivio.riga("SELECT id FROM compito WHERE percorso_id = ?", (pid,))["id"]
    risposta = {"piano": [{"compito_id": vero, "nota": "da fare"}, {"compito_id": "inventato", "nota": "boh"}],
                "punti_aperti": []}
    r = ponte.importa(archivio, "tutor", pid, "pianificatore", json.dumps(risposta))
    assert [x["compito_id"] for x in r["proposte"][0]["contenuto"]["piano"]] == [vero]



def test_data_nella_citazione():
    f = proposte.data_nella_citazione
    # G21-04: l'anno a due cifre («31-10-26») non basta più
    for testo in ("entro il 31/10/2026", "entro il 31-10-2026", "il 31 ottobre 2026", "data 2026-10-31", "31.10.2026"):
        assert f("2026-10-31", testo), testo
    assert f("2026-10-01", "dal 1° ottobre 2026") and f("2026-10-01", "entro l'1/10/2026")
    for testo in ("entro il 30 ottobre 2026", "131/10/2026", "31/10/20261", "va consegnato", ""):
        assert not f("2026-10-31", testo), testo


def test_citazione_riverificata_all_approvazione(archivio, percorso_tutor, doc):
    """R13 (audit giro 1): se il documento sparisce tra proposta e approvazione, la verifica decade."""
    pid = percorso_tutor["id"]
    cit = {"documento_id": doc, "pagina": 2, "testo": "va consegnato entro il 31 ottobre 2026"}
    p = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito", _contenuto_ai(doc), cit)
    assert p["verifica_citazione"] == "trovata"
    archivio.esegui("DELETE FROM documento WHERE id = ?", (doc,))
    r = proposte.approva(archivio, "tutor", p["id"], None)
    assert r["proposta"]["verifica_citazione"] == "non_trovata"
    assert r["creato"]["fonte"].endswith("[citazione non verificata]") and r["creato"]["natura_scadenza"] == "utente"



def test_g2_06_senza_conferma_la_data_e_dell_utente(archivio, percorso_tutor, doc):
    """G2-06 (audit giro 2): citazione verificata e data presente nel brano non bastano senza conferma."""
    pid = percorso_tutor["id"]
    cit = {"documento_id": doc, "pagina": 2, "testo": "va consegnato entro il 31 ottobre 2026"}
    p = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito", _contenuto_ai(doc), cit)
    c = proposte.approva(archivio, "tutor", p["id"], None)["creato"]
    assert c["natura_scadenza"] == "utente"
    p = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito", _contenuto_ai(doc), cit)
    # la conferma non si può usare per sostituire la citazione verificata
    c = proposte.approva(archivio, "tutor", p["id"], {"conferma_data_documentale": True,
                                                     "citazione": {"documento_id": doc, "pagina": 9, "testo": "x"}})["creato"]
    assert c["natura_scadenza"] == "utente" and "p. 2" in c["fonte"]  # D-054


def test_g2_03_riverifica_di_tutte_le_citazioni(archivio, percorso_tutor, doc):
    """G2-03 (audit giro 2): all'approvazione si riverificano TUTTE le citazioni di una risposta; una proposta
    non verificata non può diventare verificata, e una verificata decade se sparisce un documento citato."""
    pid = percorso_tutor["id"]
    doc2 = _documento(archivio, pid, ["Il patto si firma a dicembre."], nome="Circolare.pdf", tipo="circolare_altro")
    buona = {"documento_id": doc, "pagina": 2, "testo": "va consegnato entro il 31 ottobre 2026"}
    seconda = {"documento_id": doc2, "pagina": 1, "testo": "Il patto si firma a dicembre"}
    falsa = {"documento_id": doc2, "pagina": 1, "testo": "frase che non esiste nel documento"}
    # caso B: una buona e una falsa -> non trovata, e resta non trovata all'approvazione
    p = proposte.crea(archivio, pid, "lettore_documenti", "risposta", {"risposta": "r", "citazioni": [buona, falsa]}, None)
    assert p["verifica_citazione"] == "non_trovata"
    assert proposte.approva(archivio, "tutor", p["id"], None)["proposta"]["verifica_citazione"] == "non_trovata"
    # caso A: due buone, poi sparisce il secondo documento -> decade all'approvazione
    p = proposte.crea(archivio, pid, "lettore_documenti", "risposta", {"risposta": "r", "citazioni": [buona, seconda]}, None)
    assert p["verifica_citazione"] == "trovata"
    archivio.esegui("DELETE FROM documento WHERE id = ?", (doc2,))
    assert proposte.approva(archivio, "tutor", p["id"], None)["proposta"]["verifica_citazione"] == "non_trovata"


def test_g2_07_testo_unico_senza_pagina(archivio, percorso_tutor):
    """G2-07 (audit giro 2): un documento senza pagine fisse non viene presentato all'AI come "pagina 1"."""
    pid = percorso_tutor["id"]
    did = _documento(archivio, pid, ["Testo del decreto in Word."], nome="Decreto.docx")
    archivio.esegui("UPDATE documento SET pagine = NULL WHERE id = ?", (did,))
    testo, cop = subagenti.blocco_documenti(archivio, pid, [did], 10000)
    assert "[pagina 1]" not in testo and "[testo unico" in testo
    assert cop[0]["senza_pagine"] is True and "testo unico" in testo


def test_g2_10_eliminazione_chiave_verificata(monkeypatch):
    """G2-10 (audit giro 2): se il portachiavi non cancella davvero, l'utente lo sa."""
    import keyring
    from keyring.backend import KeyringBackend

    class Ostinato(KeyringBackend):
        priority = 1
        dati = {("TutorProva", "openai"): "sk-1"}

        def set_password(self, s, u, p):
            self.dati[(s, u)] = p

        def get_password(self, s, u):
            return self.dati.get((s, u))

        def delete_password(self, s, u):
            raise RuntimeError("negato")

    originale = keyring.get_keyring()
    keyring.set_keyring(Ostinato())
    monkeypatch.setattr(chiavi, "_backend_sicuro", lambda b: True)  # G59-01: backend del test dichiarato sicuro
    try:
        with pytest.raises(ErroreDominio, match="confermare l'eliminazione"):
            chiavi.elimina_chiave("openai")
    finally:
        keyring.set_keyring(originale)


def test_g3_09_nota_aggiornata_con_l_esito_e_testo_unico(archivio, percorso_tutor, doc):
    """G3-09 e residuo G2-07 (audit giro 3): all'approvazione nota ed esito si aggiornano insieme; per un documento
    senza pagine la nota non parla di "pagina 1"."""
    pid = percorso_tutor["id"]
    cit = {"documento_id": doc, "pagina": 1, "testo": "va consegnato entro il 31 ottobre 2026"}  # è a pagina 2
    p = proposte.crea(archivio, pid, "lettore_documenti", "risposta", {"risposta": "r", "citazioni": [cit]}, None)
    assert p["contenuto"]["nota_verifica"] == "lo stesso brano compare a pagina 2 del testo letto dal programma: controlla sull'originale"  # D-058
    archivio.esegui("DELETE FROM documento WHERE id = ?", (doc,))  # il documento sparisce prima della decisione
    r = proposte.approva(archivio, "tutor", p["id"], None)["proposta"]
    assert r["verifica_citazione"] == "non_trovata" and "nota_verifica" not in r["contenuto"]
    did = _documento(archivio, pid, ["Testo del decreto in Word, va consegnato entro il 31 ottobre 2026."],
                     nome="Decreto.docx")
    archivio.esegui("UPDATE documento SET pagine = NULL WHERE id = ?", (did,))
    cit = {"documento_id": did, "pagina": 2, "testo": "va consegnato entro il 31 ottobre 2026"}
    p = proposte.crea(archivio, pid, "lettore_documenti", "risposta", {"risposta": "r", "citazioni": [cit]}, None)
    assert p["contenuto"]["nota_verifica"] == ("lo stesso brano compare nel testo unico letto dal programma: "
                                                "controlla sull'originale")  # D-058



def test_g4_09_consenso_verificato_per_il_servizio_chiamato(archivio, percorso_tutor, monkeypatch):
    """G4-09 (audit giro 4): se il servizio cambia dopo il controllo della rotta, l'adattatore del nuovo servizio non
    viene chiamato senza il suo consenso."""
    chiamati = []
    monkeypatch.setitem(servizi._ADATTATORI, "openai", lambda *a, **k: chiamati.append("openai") or "{}")
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "openai",
                                "ai_privacy_ok": {"ollama": True, "openai": False}})
    chiavi.imposta_chiave("openai", "sk-prova")
    with pytest.raises(ErroreDominio, match="avviso sulla privacy"):
        servizi.chiama("openai", "s", "u", "gpt-6-luna", "sk-prova")
    with pytest.raises(ErroreDominio, match="avviso sulla privacy"):
        coordinatore.esegui(archivio, "tutor", percorso_tutor["id"], "Quali scadenze?", [])
    assert chiamati == []


def test_g29_04_coordinatore_dice_quante_indicazioni_del_piano_ha_scartato(archivio, percorso_tutor, accesa):
    """G29-04 (audit giro 29): sul commit congelato il coordinatore scartava in silenzio le indicazioni del piano su
    compiti inesistenti. Ora lo scarto compare fra gli errori del risultato, che l'interfaccia mostra."""
    pid = percorso_tutor["id"]
    vero = archivio.righe("SELECT id FROM compito WHERE percorso_id = ? LIMIT 1", (pid,))[0]["id"]
    accesa.coda += [
        _piano({"subagente": "pianificatore", "documenti": [], "istruzione": "piano"}),
        accesa.ollama({"piano": [{"compito_id": vero, "nota": "ok"}, {"compito_id": "inventato-1", "nota": "x"},
                                 {"compito_id": "inventato-2", "nota": "y"}], "punti_aperti": []}),
    ]
    r = coordinatore.esegui(archivio, "tutor", pid, "Cosa devo fare?", [])
    assert r["errori"] == ["Passo 1 (pianificatore): Scartate 2 indicazioni del piano su 3: si riferivano a compiti "
                           "che non esistono in questo percorso."], r["errori"]


def test_g41_02_coordinatore_riferisce_cio_che_l_estrattore_non_ha_trovato(archivio, percorso_tutor, doc, accesa):
    """G41-02 (audit giro 41): sul commit congelato il «non trovato» dell'estrattore restava nelle dichiarazioni, che
    l'interfaccia non mostrava. Ora compare negli avvisi del risultato, che l'interfaccia mostra."""
    pid = percorso_tutor["id"]
    uscita = {"compiti": [], "non_trovato": ["scadenza della relazione finale"], "pagine_lette": [1]}
    accesa.coda += [_piano({"subagente": "estrattore_scadenze", "documenti": [doc], "istruzione": "scadenze"}),
                    accesa.ollama(uscita)]
    r = coordinatore.esegui(archivio, "tutor", pid, "Elenca le scadenze", [doc])
    assert r.get("avvisi") == ["Passo 1 (estrattore_scadenze): L'assistente riferisce di non aver trovato (da "
                               "controllare sul documento): scadenza della relazione finale"], r
