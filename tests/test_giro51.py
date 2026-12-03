"""Regressioni dell'audit giro 51.

- G51-01: un nome del modello vuoto nel file delle impostazioni vale il predefinito (come in scrittura). Un indirizzo
  Ollama non locale salvato a mano resta visibile e si rifiuta con un messaggio al momento dell'uso, senza alcuna
  richiesta (non si sostituisce in silenzio con un altro indirizzo).
- G51-02: una risposta HTTP interrotta (IncompleteRead) è un errore del servizio che spiega, non un errore imprevisto.
- G51-03: con un limite di caratteri che non lascia passare testo leggibile il documento risulta NON fornito.
- G51-04: un PDF di cui non si conoscono le pagine non è un «testo unico».

Eseguito sul commit congelato del giro 51 prima della correzione: lì falliva per la ragione descritta."""

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from tutorprova import config, dominio
from tutorprova.ai import proposte, servizi, subagenti
from tutorprova.dominio import ErroreDominio


def _scrivi_file_impostazioni(dati):
    p = config.percorso_impostazioni()
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(dati), encoding="utf-8")


# ---------------------------------------------------------------- G51-01

@pytest.mark.parametrize("nome", ["", " ", "\t"])
def test_g51_01_nome_del_modello_vuoto_vale_il_predefinito(cartella_dati, nome):
    """Sul commit congelato il nome vuoto restava (''): la scrittura invece lo rifiuta."""
    _scrivi_file_impostazioni({"ai_modello": {"openai": nome}})
    assert config.leggi_impostazioni()["ai_modello"]["openai"] == "gpt-6-luna"


@pytest.mark.parametrize("url", ["https://example.invalid", "http://192.168.1.10:11434", "indirizzo non valido"])
def test_g51_01_ollama_non_locale_rifiutato_all_uso(cartella_dati, monkeypatch, url):
    """Protettivo (arbitrato del giro 51): l'indirizzo salvato resta quello scritto, così l'utente lo vede, e all'uso
    si rifiuta con il motivo; nessuna richiesta parte, né verso quell'indirizzo né verso un altro."""
    monkeypatch.setitem(servizi.URL_BASE, "ollama", None)
    _scrivi_file_impostazioni({"ai_attiva": True, "ai_servizio": "ollama", "ai_privacy_ok": {"ollama": True},
                               "ollama_url": url})
    assert config.leggi_impostazioni()["ollama_url"] == url
    chiamate = []
    monkeypatch.setattr(servizi, "_apri", lambda *a, **k: chiamate.append(a))
    with pytest.raises(ErroreDominio, match="solo sul tuo computer"):
        servizi.chiama("ollama", "s", "u", "m", None)
    assert chiamate == []


# ---------------------------------------------------------------- G51-02

class _Interrotto(BaseHTTPRequestHandler):
    def do_POST(self):
        self.rfile.read(int(self.headers.get("Content-Length") or 0))
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", "100")
        self.end_headers()
        self.wfile.write(b"{")
        self.wfile.flush()
        self.close_connection = True

    def log_message(self, *a):
        pass


@pytest.fixture
def ollama_interrotto(cartella_dati, monkeypatch):
    srv = ThreadingHTTPServer(("127.0.0.1", 0), _Interrotto)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    monkeypatch.setitem(servizi.URL_BASE, "ollama", None)
    config.scrivi_impostazioni({"ai_attiva": True, "ai_privacy_ok": {"ollama": True},
                                "ollama_url": f"http://127.0.0.1:{srv.server_address[1]}"})
    yield
    srv.shutdown()
    srv.server_close()


def test_g51_02_risposta_http_interrotta(ollama_interrotto):
    """Sul commit congelato: IncompleteRead(1 bytes read, 99 more expected), non un errore del programma."""
    with pytest.raises(ErroreDominio, match="risposta HTTP incompleta") as e:
        servizi.chiama("ollama", "s", "u", "m", None)
    assert e.value.codice == 502
    assert "99 more expected" not in e.value.messaggio


# ---------------------------------------------------------------- G51-03

def _documento(a, pid, pagine, nome, totali="auto"):
    did = dominio.nuovo_id()
    a.esegui("INSERT INTO documento (id, percorso_id, tipo, nome_originale, sha256, byte, pagine, file_interno, "
             "caricato_il, caricato_da) VALUES (?,?,?,?,?,?,?,?,?,?)",
             (did, pid, "decreto_nomina", nome, "0" * 64, 10, len(pagine) if totali == "auto" else totali,
              "documenti/x", dominio.adesso(), "tutor"))
    for i, t in enumerate(pagine, 1):
        a.esegui("INSERT INTO testo_pagina (documento_id, pagina, testo) VALUES (?,?,?)", (did, i, t))
    return did


TESTO = "Consegna il modulo entro ottobre."


@pytest.mark.parametrize("nome,totali,limite", [
    ("nota.txt", None, 1), ("nota.txt", None, 20), ("nota.txt", None, 41), ("decreto.pdf", "auto", 5),
    ("decreto.pdf", "auto", 11),
])
def test_g51_03_solo_intestazione_non_e_testo_fornito(archivio, percorso_tutor, nome, totali, limite):
    """Sul commit congelato, con il limite a 1 si trasmetteva «[» e la copertura diceva «troncato, ultima pagina
    tagliata»: nessun carattere del documento era stato fornito. L'intestazione «[testo unico — …]» è lunga 41
    caratteri con l'a capo, «[pagina 1]» 11."""
    did = _documento(archivio, percorso_tutor["id"], [TESTO], nome, totali)
    testo, copertura = subagenti.blocco_documenti(archivio, percorso_tutor["id"], [did], limite)
    c = copertura[0]
    assert c["testo_disponibile"] is False and c["pagine_incluse"] == []
    assert "NON è stato fornito" in c["dichiarazione"] and "limite di caratteri" in c["dichiarazione"]
    assert "Consegna" not in testo


def test_g51_03_pagina_tagliata_con_testo_resta_inclusa(archivio, percorso_tutor):
    """Protettivo: se nel limite entra testo leggibile la pagina è inclusa, tagliata, e lo si dichiara."""
    did = _documento(archivio, percorso_tutor["id"], [TESTO], "decreto.pdf")
    testo, copertura = subagenti.blocco_documenti(archivio, percorso_tutor["id"], [did], 11 + 8)
    c = copertura[0]
    assert c["testo_disponibile"] is True and c["pagine_incluse"] == [1] and c["ultima_pagina_parziale"] is True
    assert "Consegna" in testo and "TRONCATO" in c["dichiarazione"]


# ---------------------------------------------------------------- G51-04

def _proposta_con_citazione(archivio, pid, did, pagina=2):
    contenuto = {"risposta": "Una risposta", "citazioni": [{"documento_id": did, "pagina": pagina,
                                                           "testo": "Una frase"}], "non_riscontrato": ""}
    cit = {"documento_id": did, "pagina": pagina, "testo": "Una frase"}
    return proposte.crea(archivio, pid, "lettore_documenti", "risposta", contenuto, cit)


def test_g51_04_pdf_senza_pagine_non_e_testo_unico(archivio, percorso_tutor):
    """Sul commit congelato un PDF illeggibile (pagine sconosciute) risultava «testo unico» nella proposta e nella
    fonte, e la nota diceva che il documento non aveva la pagina indicata."""
    pid = percorso_tutor["id"]
    did = _documento(archivio, pid, [], "illeggibile.pdf", totali=None)
    p = proposte.leggi(archivio, _proposta_con_citazione(archivio, pid, did)["id"])
    assert p["citazione"]["senza_pagine"] is False
    assert p["verifica_citazione"] == "non_trovata"
    assert p["contenuto"].get("nota_verifica") == "il programma non ha potuto leggere le pagine del documento"
    assert "testo unico" not in proposte._fonte(archivio, p) and "p. 2" in proposte._fonte(archivio, p)


@pytest.mark.parametrize("nome", ["nota.txt", "verbale.docx", "appunti.md"])
def test_g51_04_testo_unico_resta_per_i_formati_senza_pagine(archivio, percorso_tutor, nome):
    """Protettivo: Word, testo e Markdown restano «testo unico»."""
    pid = percorso_tutor["id"]
    did = _documento(archivio, pid, ["Altro testo"], nome, totali=None)
    p = proposte.leggi(archivio, _proposta_con_citazione(archivio, pid, did, pagina=1)["id"])
    assert p["citazione"]["senza_pagine"] is True
    assert "testo unico" in proposte._fonte(archivio, p)
