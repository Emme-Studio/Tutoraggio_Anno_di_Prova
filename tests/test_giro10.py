"""Regressioni dell'audit giro 10: la disciplina «ogni campo, ogni canale» estesa a revisioni e istanti, alle strutture
annidate delle proposte AI, agli ingressi e alle risposte dell'assistente, ai limiti delle date derivate; atomicità
dell'importazione di una risposta AI.

Ogni test è stato eseguito sul commit 72a0188 (codice di c5fe807) prima della correzione e lì falliva per la ragione
descritta nel suo commento, salvo quelli dichiarati protettivi (vedi LAVORI/AUDIT/giro10/RIMEDIAZIONE.md)."""

import copy
import io
import json
import re
from pathlib import Path

import pytest

from tutorprova import config, documenti, dominio, esporta, rotte
from tutorprova.ai import coordinatore, ponte, proposte, servizi
from tutorprova.db import Archivio
from tutorprova.dominio import ErroreDominio
from tutorprova.server import create_app

RADICE = Path(__file__).resolve().parents[1]
H = {"X-TutorProva": "1"}
NON_TESTI = [[], {}, True, 0, 5, 1.5, ["a"]]
TESTI_NON_AMMESSI = ["a\x01b", "a￾b", "a\ud800b"]


def _vuoto(a: Archivio) -> bool:
    return all(not a.riga(f"SELECT 1 AS x FROM {t} LIMIT 1") for t in esporta.TABELLE_BACKUP)


@pytest.fixture
def ai_ponte(cartella_dati):
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte", "ai_privacy_ok": {"ponte": True}})


def _documento(archivio, pid, tmp_path, nome="ptof.txt"):
    f = tmp_path / nome
    f.write_text("Il bilancio iniziale si consegna entro il 31 ottobre 2026 in segreteria.", encoding="utf-8")
    return documenti.carica_documento(archivio, "tutor", pid, "ptof", f)


# ---------------------------------------------------------------- G10-01: revisioni e istanti nel ripristino

def _casi_revisioni_istanti():
    def compito(campo, v):
        return lambda b: b["tabelle"]["compito"][0].update({campo: v})

    def percorso(campo, v):
        return lambda b: b["tabelle"]["percorso"][0].update({campo: v})

    def primo(tabella, campo, v):
        return lambda b: b["tabelle"][tabella][0].update({campo: v})

    casi = [("compito.rev_stato_tutor", -1, compito("rev_stato_tutor", -1)),
            ("compito.rev_stato_neoassunto", -3, compito("rev_stato_neoassunto", -3)),
            ("percorso.rev", -5, percorso("rev", -5)),
            ("percorso.rev", 0, percorso("rev", 0)),
            ("attivita.rev", 0, primo("attivita_oraria", "rev", 0)),
            ("punto.rev", -1, primo("punto_aperto", "rev", -1))]
    for v in ("non data", "2026-11-30", "2026-11-30T10:00:00", "30/11/2026 10:00", ""):
        casi += [("compito.aggiornato_il", v, compito("aggiornato_il", v)),
                 ("percorso.aggiornato_il", v, percorso("aggiornato_il", v)),
                 ("attivita.aggiornato_il", v, primo("attivita_oraria", "aggiornato_il", v)),
                 ("proposta.creata_il", v, primo("proposta_ai", "creata_il", v))]
    return casi


@pytest.fixture
def backup_completo(cartella_dati, archivio, percorso_tutor, tmp_path):
    pid = percorso_tutor["id"]
    dominio.aggiungi_attivita(archivio, "tutor", pid, "peer_to_peer", "2026-10-05", 1, "osservazione")
    dominio.crea_punto(archivio, "tutor", pid, {"domanda": "Chi firma?"})
    d = _documento(archivio, pid, tmp_path)
    proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito",
                  {"fase": "avvio", "titolo": "Consegnare il bilancio", "proprietario": "neoassunto",
                   "scadenza": "2026-10-31", "descrizione": "", "consegna_a": "segreteria"},
                  {"documento_id": d["id"], "pagina": 1, "testo": "si consegna entro il 31 ottobre 2026"})
    return esporta.backup_json(archivio)


def _prova_ripristino(base, casi, tmp_path):
    difetti = []
    for i, (nome, v, guasta) in enumerate(casi):
        b = copy.deepcopy(base)
        guasta(b)
        vuoto = Archivio(tmp_path / f"r{i}.sqlite3")
        try:
            esporta.ripristina_json(vuoto, b)
            esito = "accettato"
        except ErroreDominio:
            esito = "rifiutato"
        except Exception as e:  # noqa: BLE001
            esito = f"imprevisto {type(e).__name__}"
        if esito != "rifiutato" or not _vuoto(vuoto):
            difetti.append((nome, v, esito))
        vuoto.chiudi()
    return difetti


def test_g10_01_ripristino_rifiuta_revisioni_e_istanti_non_validi(backup_completo, tmp_path):
    """Sul commit 72a0188 erano ripristinati revisioni negative di stati e percorso, revisione 0 del percorso, istanti
    non validi o senza ora e fuso (compito, percorso, attività, proposta): valida_integrita rispondeva []. Un cambio di
    stato successivo portava la revisione a 0 e l'archivio diventava non valido."""
    difetti = _prova_ripristino(backup_completo, _casi_revisioni_istanti(), tmp_path)
    assert difetti == [], f"{len(difetti)}: {difetti[:12]}"


def test_g10_01_backup_non_alterato_si_ripristina(backup_completo, tmp_path):
    """Protettivo: senza alterazioni il backup si ripristina (la matrice non passa per un rifiuto generalizzato)."""
    a = Archivio(tmp_path / "ok.sqlite3")
    esporta.ripristina_json(a, copy.deepcopy(backup_completo))
    assert dominio.valida_integrita(a) == []
    a.chiudi()


def test_g10_01_istante_solo_nel_formato_del_programma():
    assert dominio._istante(dominio.adesso())
    assert dominio._istante("2026-11-30T10:00:00+00:00") and dominio._istante("2026-11-30T10:00:00.123456+01:00")
    for v in ("non data", "2026-11-30", "2026-11-30T10:00:00", "", None, 5, "2026-11-30 10:00:00+00:00"):
        assert not dominio._istante(v), v


# ---------------------------------------------------------------- G10-02: struttura delle proposte

def _casi_proposte():
    def citazione(nuova):
        return lambda b: b["tabelle"]["proposta_ai"][0].update(citazione=json.dumps(nuova))

    def contenuto(trasforma):
        def f(b):
            p = b["tabelle"]["proposta_ai"][0]
            c = json.loads(p["contenuto"])
            trasforma(c)
            p["contenuto"] = json.dumps(c)  # ASCII con escape: anche «\\ud800», come un file alterato
        return f

    base = {"documento_id": "x", "pagina": 1, "testo": "si consegna entro il 31 ottobre 2026"}
    casi = []
    for k, v in (("documento_id", []), ("documento_id", 5), ("documento_id", None), ("documento_id", ""),
                 ("pagina", True), ("pagina", "1"), ("pagina", 1.5), ("pagina", 0), ("testo", 5),
                 ("testo", "a\x01b"), ("testo", "a\ud800b")):
        casi.append((f"citazione.{k}", v, citazione({**base, k: v})))
    casi.append(("citazione.lista", "[]", citazione([base])))
    casi.append(("citazione.campo_mancante", "pagina", citazione({"documento_id": "x", "testo": "abc"})))
    for v in TESTI_NON_AMMESSI:
        casi.append(("contenuto.titolo", v, contenuto(lambda c, v=v: c.update(titolo=v))))
    casi.append(("contenuto.citazioni", "testo", contenuto(lambda c: c.update(citazioni="testo"))))
    casi.append(("contenuto.citazioni[0]", "lista come id", contenuto(
        lambda c: c.update(citazioni=[{**base, "documento_id": []}]))))
    casi.append(("contenuto.annidato", "\\ud800", contenuto(lambda c: c.update(extra={"a": ["\ud800"]}))))
    return casi


def test_g10_02_ripristino_rifiuta_proposte_inutilizzabili(backup_completo, tmp_path):
    """Sul commit 72a0188 una citazione con documento_id di tipo lista si ripristinava (valida_integrita: []) e poi
    proposte.elenco falliva con sqlite3.ProgrammingError: la sezione delle proposte diventava inaccessibile. Lo stesso
    per pagina non intera, testi con caratteri non ammessi, citazioni non in forma di elenco."""
    difetti = _prova_ripristino(backup_completo, _casi_proposte(), tmp_path)
    assert difetti == [], f"{len(difetti)}: {difetti[:12]}"


def test_g10_02_proposta_ripristinata_si_legge(backup_completo, tmp_path):
    """Protettivo e di composizione: ogni proposta che il ripristino accetta si legge nell'elenco."""
    a = Archivio(tmp_path / "ok.sqlite3")
    esporta.ripristina_json(a, copy.deepcopy(backup_completo))
    pid = a.riga("SELECT id FROM percorso")["id"]
    assert len(proposte.elenco(a, pid)) == 1
    a.chiudi()


def test_g10_02_crea_usa_la_stessa_regola(cartella_dati, archivio, percorso_tutor):
    """La regola della struttura vale anche alla creazione: una citazione con id non testuale non si salva."""
    pid = percorso_tutor["id"]
    with pytest.raises(ErroreDominio, match="citazione"):
        proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito",
                      {"fase": "avvio", "titolo": "X", "proprietario": "tutor", "scadenza": None,
                       "descrizione": "", "consegna_a": ""},
                      {"documento_id": [], "pagina": 1, "testo": "abcdefghijk"})
    assert archivio.riga("SELECT 1 AS x FROM proposta_ai") is None


# ---------------------------------------------------------------- G10-03: importazione atomica e testi validati

def _risposta_pianificatore(seconda_cosa="Da verificare."):
    return json.dumps({"piano": [], "punti_aperti": [
        {"domanda": "Chi deve firmare?", "cosa_dicono_documenti": "Da verificare.", "a_chi_chiedere": "Segreteria"},
        {"domanda": "Secondo punto", "cosa_dicono_documenti": seconda_cosa, "a_chi_chiedere": "Tutor"}]})


@pytest.mark.parametrize("valore", ["\ud800", "a\x01b", "a￾b"])
def test_g10_03_risposta_con_testo_non_ammesso_rifiutata_senza_scritture(ai_ponte, archivio, percorso_tutor, valore):
    """Sul commit 72a0188 la seconda proposta con un surrogato dava UnicodeEncodeError dopo che la prima era già stata
    salvata (1 proposta rimasta); un carattere di controllo era salvato. Ora: ErroreDominio, nessuna proposta."""
    pid = percorso_tutor["id"]
    prima = esporta.confronto_canonico(archivio)
    with pytest.raises(ErroreDominio, match="non ammessi") as e:
        ponte.importa(archivio, "tutor", pid, "pianificatore", _risposta_pianificatore(valore))
    # il rifiuto viene dal controllo della risposta (con il punto esatto), non solo dalla regola di creazione
    assert "punti_aperti[1].cosa_dicono_documenti" in e.value.messaggio
    assert esporta.confronto_canonico(archivio) == prima


def test_g10_03_importazione_atomica_con_errore_alla_seconda_scrittura(ai_ponte, archivio, percorso_tutor,
                                                                       monkeypatch):
    """Indipendente dalla validazione dei testi: se la seconda creazione fallisce, la prima non resta. Sul commit
    72a0188 restava una proposta."""
    pid = percorso_tutor["id"]
    originale, chiamate = proposte.crea, []

    def crea_con_errore(*args, **kwargs):
        chiamate.append(1)
        if len(chiamate) == 2:
            raise ErroreDominio("Errore simulato alla seconda scrittura")
        return originale(*args, **kwargs)

    monkeypatch.setattr(proposte, "crea", crea_con_errore)
    prima = esporta.confronto_canonico(archivio)
    with pytest.raises(ErroreDominio, match="simulato"):
        ponte.importa(archivio, "tutor", pid, "pianificatore", _risposta_pianificatore())
    assert len(chiamate) == 2 and esporta.confronto_canonico(archivio) == prima


def test_g10_03_campi_estranei_del_modello_non_salvati(ai_ponte, archivio, percorso_tutor):
    """Stessa forma (§4.2): un punto aperto proposto conteneva tutti i campi inviati dal modello (anche sconosciuti e
    annidati); ora solo quelli dello schema."""
    pid = percorso_tutor["id"]
    testo = json.dumps({"piano": [], "punti_aperti": [
        {"domanda": "Chi firma?", "cosa_dicono_documenti": "", "a_chi_chiedere": "", "segreto": {"x": [1, 2]}}]})
    ris = ponte.importa(archivio, "tutor", pid, "pianificatore", testo)
    assert "segreto" not in ris["proposte"][0]["contenuto"]


def test_g10_03_risposta_valida_resta_importabile(ai_ponte, archivio, percorso_tutor):
    """Protettivo."""
    ris = ponte.importa(archivio, "tutor", percorso_tutor["id"], "pianificatore", _risposta_pianificatore())
    assert len(ris["proposte"]) == 2


# ---------------------------------------------------------------- G10-04: ingressi dell'assistente

@pytest.mark.parametrize("istruzione", NON_TESTI + TESTI_NON_AMMESSI)
def test_g10_04_prepara_istruzione_non_valida(ai_ponte, archivio, percorso_tutor, tmp_path, istruzione):
    """Sul commit 72a0188: istruzione=123 → AttributeError (errore imprevisto)."""
    d = _documento(archivio, percorso_tutor["id"], tmp_path)
    with pytest.raises(ErroreDominio):
        ponte.prepara(archivio, percorso_tutor["id"], "estrattore_scadenze", istruzione, [d["id"]])


@pytest.mark.parametrize("ids", [[[]], [{}], [5], "abc", {"a": 1}, 5, [None], ["a\ud800"]])
def test_g10_04_prepara_documenti_non_validi(ai_ponte, archivio, percorso_tutor, ids):
    """Sul commit 72a0188: documenti_ids=[[]] → TypeError (unhashable)."""
    with pytest.raises(ErroreDominio):
        ponte.prepara(archivio, percorso_tutor["id"], "estrattore_scadenze", "", ids)


@pytest.mark.parametrize("testo", NON_TESTI)
def test_g10_04_importa_testo_non_valido(ai_ponte, archivio, percorso_tutor, testo):
    """Sul commit 72a0188: testo_incollato=123 → TypeError."""
    with pytest.raises(ErroreDominio):
        ponte.importa(archivio, "tutor", percorso_tutor["id"], "pianificatore", testo)


@pytest.fixture
def ai_ollama(cartella_dati):
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ollama", "ai_privacy_ok": {"ollama": True},
                                "ollama_url": "http://127.0.0.1:9"})


@pytest.mark.parametrize("richiesta,ids", [(123, None), ([], None), ("a\ud800", None), ("a\x01", None),
                                           ("Domanda", [[]]), ("Domanda", "abc"), ("Domanda", [5])])
def test_g10_04_coordinatore_ingressi_non_validi(ai_ollama, archivio, percorso_tutor, richiesta, ids, monkeypatch):
    """Sul commit 72a0188: richiesta=123 → AttributeError; documenti_ids=[[]] → TypeError. Nessuna chiamata al servizio
    deve partire con ingressi non validi."""
    chiamate = []
    monkeypatch.setattr(servizi, "chiama", lambda *a, **k: chiamate.append(a) or "{}")
    with pytest.raises(ErroreDominio):
        coordinatore.esegui(archivio, "tutor", percorso_tutor["id"], richiesta, ids)
    assert chiamate == []


@pytest.fixture
def client(tmp_path, cartella_dati):
    a = Archivio(tmp_path / "api.sqlite3")
    app = create_app(a)
    c = app.test_client()
    assert c.post("/api/profilo", json={"ruolo": "tutor", "nome": "Tutor"}, headers=H).status_code == 200
    r = c.post("/api/percorsi", json={"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                      "data_presa_servizio": "2026-09-01", "nome_tutor": "T", "nome_neoassunto": "N"},
               headers=H)
    pid = r.get_json()["id"]
    did = c.post(f"/api/percorsi/{pid}/documenti", headers=H, content_type="multipart/form-data",
                 data={"tipo": "ptof", "file": (io.BytesIO(b"Il bilancio si consegna entro il 31 ottobre."),
                                                "ptof.txt")}).get_json()["id"]
    yield c, a, pid, did
    a.chiudi()


def _impostazioni_ai(c, servizio):
    r = c.post("/api/impostazioni", json={"ai_attiva": True, "ai_servizio": servizio,
                                          "ai_privacy_ok": {servizio: True}}, headers=H)
    assert r.status_code == 200, r.get_json()


def test_g10_04_matrice_api_assistente(client):
    """Matrice degli ingressi dell'assistente con corpo valido e un solo campo mutato: 400 con messaggio, archivio e
    impostazioni invariati. Sul commit 72a0188 davano 500: istruzione e documenti del ponte, testo da importare,
    richiesta e documenti del coordinatore, nome del modello con un surrogato (UnicodeEncodeError nella scrittura
    delle impostazioni)."""
    c, a, pid, did = client
    _impostazioni_ai(c, "ponte")
    casi = []
    prep = {"subagente": "estrattore_scadenze", "istruzione": "Cerca le scadenze", "documenti_ids": [did]}
    for v in NON_TESTI + TESTI_NON_AMMESSI:
        casi.append(("ponte", f"/api/percorsi/{pid}/ai/ponte/prepara", {**prep, "istruzione": v}, "istruzione", v))
        casi.append(("ponte", f"/api/percorsi/{pid}/ai/ponte/importa", {"subagente": "pianificatore", "testo": v},
                     "testo", v))
    for v in ([[]], [5], "abc", {"a": 1}, [did, []]):
        casi.append(("ponte", f"/api/percorsi/{pid}/ai/ponte/prepara", {**prep, "documenti_ids": v}, "documenti_ids",
                     v))
    for v in NON_TESTI + TESTI_NON_AMMESSI:
        casi.append(("ollama", f"/api/percorsi/{pid}/ai/esegui", {"richiesta": v, "servizio_atteso": "ollama"}, "richiesta",
                     v))
    for v in ([[]], [5], "abc", {"a": 1}):
        casi.append(("ollama", f"/api/percorsi/{pid}/ai/esegui", {"richiesta": "Domanda", "documenti_ids": v,
                                                                  "servizio_atteso": "ollama"},
                     "documenti_ids", v))
    for v in NON_TESTI + TESTI_NON_AMMESSI + ["", "   "]:
        casi.append((None, "/api/impostazioni", {"ai_modello": {"openai": v}}, "ai_modello.openai", v))
    difetti = []
    servizio_attuale = "ponte"
    for servizio, url, corpo, campo, v in casi:
        if servizio and servizio != servizio_attuale:
            _impostazioni_ai(c, servizio)
            if servizio == "ollama":
                c.post("/api/impostazioni", json={"ollama_url": "http://127.0.0.1:9"}, headers=H)
            servizio_attuale = servizio
        prima, imp_prima = esporta.confronto_canonico(a), config.leggi_impostazioni()
        r = c.open(url, method="POST", json=corpo, headers=H)
        msg = (r.get_json() or {}).get("errore") if r.is_json else None
        if r.status_code != 400 or not msg or esporta.confronto_canonico(a) != prima \
                or config.leggi_impostazioni() != imp_prima:
            difetti.append((url.rsplit("/", 1)[-1], campo, v, r.status_code))
    assert difetti == [], f"{len(difetti)}: {difetti[:12]}"


@pytest.mark.parametrize("campo", ["titolo", "descrizione", "consegna_a"])
@pytest.mark.parametrize("valore", NON_TESTI + TESTI_NON_AMMESSI)
def test_g10_04_modifiche_in_approvazione(client, campo, valore):
    """Protettivo per le modifiche dell'approvazione (la regola dei testi del compito le copre già): 400 e nessun
    compito creato."""
    c, a, pid, did = client
    _impostazioni_ai(c, "ponte")
    prop = proposte.crea(a, pid, "estrattore_scadenze", "nuovo_compito",
                         {"fase": "avvio", "titolo": "Proposta", "proprietario": "tutor", "scadenza": None,
                          "descrizione": "", "consegna_a": ""}, None)
    prima = esporta.confronto_canonico(a)
    r = c.post(f"/api/proposte/{prop['id']}/approva", json={"modifiche": {campo: valore}}, headers=H)
    assert r.status_code == 400 and esporta.confronto_canonico(a) == prima, (r.status_code, r.get_json())


# ---------------------------------------------------------------- G10-05: date che i calcoli derivati non reggono

@pytest.mark.parametrize("campi", [{"anno_scolastico": "9999/00"}, {"data_presa_servizio": "9999-12-31"},
                                   {"data_presa_servizio": "9999-11-15"}, {"anno_scolastico": "0000/01"}])
def test_g10_05_percorso_con_date_non_calcolabili(archivio, campi):
    """Sul commit 72a0188: ValueError «year 10000 is out of range» (errore imprevisto) nel calcolo del 31 agosto o del
    secondo mese."""
    dominio.imposta_profilo(archivio, "tutor", "T")
    dati = {"anno_scolastico": "2026/27", "tipo_posto": "comune", "data_presa_servizio": "2026-09-01",
            "nome_tutor": "T", "nome_neoassunto": "N", **campi}
    with pytest.raises(ErroreDominio):
        dominio.crea_percorso(archivio, "tutor", dati)
    assert archivio.riga("SELECT 1 AS x FROM percorso") is None


def test_g10_05_modifica_e_scambio_stessa_regola(archivio, percorso_tutor):
    """La regola sta in normalizza_percorso: vale anche per la modifica (e quindi per scambio e ripristino)."""
    with pytest.raises(ErroreDominio):
        dominio.aggiorna_percorso(archivio, "tutor", percorso_tutor["id"], {"data_presa_servizio": "9999-12-31"})


def test_g10_05_date_ordinarie_ammesse(archivio):
    """Protettivo: un anno lontano ma calcolabile resta ammesso."""
    dominio.imposta_profilo(archivio, "tutor", "T")
    p = dominio.crea_percorso(archivio, "tutor", {"anno_scolastico": "2098/99", "tipo_posto": "comune",
                                                  "data_presa_servizio": "2098-10-15", "nome_tutor": "T",
                                                  "nome_neoassunto": "N"})
    assert p["anno_scolastico"] == "2098/99"


# ---------------------------------------------------------------- G10-07: risposte anomale dei servizi

@pytest.fixture
def ai_tutti(cartella_dati):
    config.scrivi_impostazioni({"ai_attiva": True, "ai_privacy_ok": {s: True for s in ("openai", "anthropic",
                                                                                        "gemini", "ollama")}})


@pytest.mark.parametrize("servizio,dati", [
    ("anthropic", {"content": [{"type": "text", "text": 42}], "stop_reason": "end_turn"}),
    ("anthropic", [1, 2]),
    ("anthropic", "testo"),
    ("gemini", {"candidates": [{"content": {"parts": None}, "finishReason": "STOP"}]}),
    ("gemini", {"promptFeedback": [1]}),
    ("gemini", [1]),
    ("gemini", {"candidates": [{"content": {"parts": [{"text": 5}]}, "finishReason": "STOP"}]}),
    ("openai", [1]),
    ("openai", {"choices": [{"message": {"content": ["a"]}, "finish_reason": "stop"}]}),
    ("ollama", "testo"),
])
def test_g10_07_risposte_anomale_dei_servizi(ai_tutti, monkeypatch, servizio, dati):
    """Sul commit 72a0188: TypeError o AttributeError (errori imprevisti) per Anthropic e Gemini; ora sempre «risposta
    inattesa». Dal giro 47 le risposte con testo anomalo dichiarano una conclusione regolare (G47-02), così il controllo
    provato resta quello del testo e non quello, precedente, del motivo di conclusione."""
    monkeypatch.setattr(servizi, "_post", lambda *a, **k: dati)
    with pytest.raises(ErroreDominio, match="risposta inattesa"):
        servizi.chiama(servizio, "s", "u", "m", "k")


@pytest.mark.parametrize("servizio,dati", [
    ("anthropic", {"content": [{"type": "text", "text": "{\"a\": 1}"}], "stop_reason": "end_turn"}),
    ("gemini", {"candidates": [{"content": {"parts": [{"text": "{\"a\": 1}"}, {"thought": True, "text": "x"}]},
                                "finishReason": "STOP"}]}),
])
def test_g10_07_risposte_normali(ai_tutti, monkeypatch, servizio, dati):
    """Protettivo."""
    monkeypatch.setattr(servizi, "_post", lambda *a, **k: dati)
    assert servizi.chiama(servizio, "s", "u", "m", "k") == "{\"a\": 1}"


# ---------------------------------------------------------------- G10-06, G10-08: informazione e pacchetto

def test_g10_06_gemini_condizioni_nel_see_dichiarate():
    """Sul commit 72a0188 l'etichetta e la guida parlavano di piano gratuito senza la condizione dei termini aggiuntivi
    di Gemini API: nel SEE, in Svizzera e nel Regno Unito le applicazioni messe a disposizione di utenti usano solo i
    servizi a pagamento."""
    nome = next(s["nome"] for s in rotte.SERVIZI_AI if s["id"] == "gemini")
    assert "gratuit" not in nome.lower() and "SEE" in nome
    guida = (RADICE / "docs" / "GUIDA_UTENTE.md").read_text(encoding="utf-8")
    assert "Spazio economico europeo" in guida and "fatturazione" in guida
    assert "Gemini offre anche un piano gratuito" not in guida


def test_g10_08_evidenze_dei_test_rossi_nel_pacchetto():
    """Sul commit 72a0188 STATO.md e RIMEDIAZIONE.md citavano ROSSO_SU_dec1457.txt, ma il pacchetto includeva da LAVORI
    solo .md e .json: il riferimento non risolveva per il revisore."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("pacchetto_audit", RADICE / "strumenti" / "pacchetto_audit.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    inclusi = {f.relative_to(RADICE).as_posix() for f in mod.file_inclusi()}
    citati = set()
    for f in [RADICE / "docs" / "STATO.md", *sorted((RADICE / "LAVORI" / "AUDIT").glob("giro*/RIMEDIAZIONE.md"))]:
        citati |= set(re.findall(r"`(LAVORI/[^`\s]+\.(?:txt|md|json))`", f.read_text(encoding="utf-8")))
    mancanti = sorted(x for x in citati if (RADICE / x).exists() and x not in inclusi)
    assert "LAVORI/AUDIT/giro9/ROSSO_SU_dec1457.txt" in citati and mancanti == []


@pytest.mark.parametrize("url,corpo", [
    ("/api/verifica-cartella", {"cartella": []}),
    ("/api/verifica-cartella", {"cartella": 5}),
    ("/api/verifica-cartella", {"cartella": "C:\\cartella\x01"}),
    ("/api/scambio/importa", {"cartella": ["x"]}),
    ("/api/scambio/importa", {"cartella": "{tmp}", "motivazione_deroga": []}),
    ("/api/scambio/importa", {"cartella": "{tmp}", "file": ["a"]}),
    ("/api/scambio/importa", {"cartella": "{tmp}", "file": 5}),
])
def test_g10_04_cartelle_e_file_solo_testo(client, tmp_path, url, corpo):
    """Stessa forma (§4.2), trovata cercando: sul commit 72a0188 le rotte della cartella convertivano in testo
    qualunque valore (str([]) → «[]» come percorso; una lista come motivazione della deroga diventava «['…']»)."""
    c, a, pid, did = client
    corpo = {k: (str(tmp_path) if v == "{tmp}" else v) for k, v in corpo.items()}
    prima = esporta.confronto_canonico(a)
    r = c.post(url, json=corpo, headers=H)
    assert r.status_code == 400 and r.get_json()["errore"], (r.status_code, r.get_json())
    assert esporta.confronto_canonico(a) == prima
