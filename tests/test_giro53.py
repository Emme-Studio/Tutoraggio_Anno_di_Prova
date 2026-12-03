"""Regressioni dell'audit giro 53.

- G53-01: un indirizzo Ollama con un percorso non valido (non ASCII, sequenze % malformate, barra rovescia) passava il
  controllo e falliva solo al momento della richiesta.
- G53-02: il messaggio di Ollama non raggiungibile rileggeva l'indirizzo dalle impostazioni invece di usare quello
  della richiesta fallita, e affermava che Ollama «non risulta avviato».
- G53-03: la rotta delle impostazioni accettava un modello per il ponte, che la lettura poi scartava.
- G53-04: l'avvio riconosceva come altra istanza del programma qualunque servizio locale che rispondesse
  {"ok": true} su /api/salute, senza guardare l'applicazione; l'autotest accettava una versione mancante.
- G53-05: un file di blocco con una porta non rappresentabile (1e309) bloccava l'avvio; booleani e numeri con la
  virgola diventavano una porta.

Eseguito sul commit congelato 91e77d8 prima della correzione: lì i test non protettivi fallivano per la ragione
descritta (LAVORI/AUDIT/giro53/ROSSO_SU_91e77d8.txt)."""

import json
import threading
import urllib.error
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest

from tutorprova import APP_NAME, APP_VERSION, avvio, config
from tutorprova.ai import servizi
from tutorprova.dominio import ErroreDominio


# ---------------------------------------------------------------- G53-01

@pytest.mark.parametrize("url", [
    "http://localhost:11434/é",
    "http://localhost:11434/%ZZ",
    "http://localhost:11434/%",
    "http://localhost:11434/a%2",
    "http://localhost:11434/a\\b",
    "http://localhost:11434/a​",
    "http://localhost:11434/a<b>",
])
def test_g53_01_percorso_non_valido_rifiutato(url):
    assert not servizi.url_locale(url)


@pytest.mark.parametrize("url", [
    "http://localhost:11434",
    "http://127.0.0.1:11434",
    "http://[::1]:11434",
    "https://127.0.0.1:8443/ollama",
    "http://localhost:11434/caf%C3%A9/",
])
def test_g53_01_indirizzi_validi_restano_ammessi(url):
    """Protettivo: un prefisso di percorso valido resta ammesso (scelta dichiarata al giro 52)."""
    assert servizi.url_locale(url)


# ---------------------------------------------------------------- G53-02

def test_g53_02_messaggio_con_l_indirizzo_della_richiesta(cartella_dati, monkeypatch):
    iniziale = "http://127.0.0.1:11434"
    config.scrivi_impostazioni({"ollama_url": iniziale})
    monkeypatch.setitem(servizi.URL_BASE, "ollama", None)
    richieste = []

    def cambia_poi_fallisce(req, timeout):
        richieste.append(req.full_url)
        config.scrivi_impostazioni({"ollama_url": ""})   # un'altra operazione cambia le impostazioni
        raise urllib.error.URLError("connessione rifiutata")

    monkeypatch.setattr(servizi, "_apri", cambia_poi_fallisce)
    with pytest.raises(ErroreDominio) as e:
        servizi._post("ollama", servizi._base("ollama") + "/api/chat", {}, {}, None)
    assert richieste == [iniziale + "/api/chat"]
    assert "nessuna richiesta è stata inviata" not in e.value.messaggio
    assert iniziale in e.value.messaggio
    assert "non risulta avviato" not in e.value.messaggio   # un errore di connessione non prova che sia spento


# ---------------------------------------------------------------- G53-03

def _client(tmp_path):
    from tutorprova.db import Archivio
    from tutorprova.server import create_app
    a = Archivio(tmp_path / "r.sqlite3")
    return a, create_app(a).test_client()


def test_g53_03_nessun_modello_per_il_ponte(tmp_path, cartella_dati):
    a, c = _client(tmp_path)
    try:
        r = c.post("/api/impostazioni", headers={"X-TutorProva": "1"}, json={"ai_modello": {"ponte": "x"}})
        assert r.status_code == 400
        assert "ponte" not in config.leggi_impostazioni()["ai_modello"]
    finally:
        a.chiudi()


def test_g53_03_modello_e_consenso_dei_servizi_restano_ammessi(tmp_path, cartella_dati):
    """Protettivo: il modello di un servizio vero si salva; il consenso del ponte resta ammesso."""
    a, c = _client(tmp_path)
    try:
        r = c.post("/api/impostazioni", headers={"X-TutorProva": "1"},
                   json={"ai_modello": {"ollama": "llama3.2"}, "ai_privacy_ok": {"ponte": True}})
        assert r.status_code == 200
        imp = config.leggi_impostazioni()
        assert imp["ai_modello"]["ollama"] == "llama3.2" and imp["ai_privacy_ok"]["ponte"] is True
    finally:
        a.chiudi()


# ---------------------------------------------------------------- G53-04

def _server(risposta=None, stato=200, intestazioni=()):
    class Gestore(BaseHTTPRequestHandler):
        def do_GET(self):
            corpo = json.dumps(risposta).encode() if risposta is not None else b""
            self.send_response(stato)
            for k, v in intestazioni:
                self.send_header(k, v)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(corpo)))
            self.end_headers()
            self.wfile.write(corpo)

        def log_message(self, *a):
            pass

    srv = HTTPServer(("127.0.0.1", 0), Gestore)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


@pytest.mark.parametrize("risposta", [
    {"ok": True, "app": "finta", "versione": "0"},
    {"ok": True},
    {"ok": True, "versione": APP_VERSION},
    {"ok": True, "app": APP_NAME},
    {"ok": True, "app": APP_NAME, "versione": ""},
    {"ok": True, "app": APP_NAME, "versione": 1},
    {"ok": False, "app": APP_NAME, "versione": APP_VERSION},
])
def test_g53_04_servizio_estraneo_non_e_un_istanza(risposta, cartella_dati):
    srv = _server(risposta)
    try:
        porta = srv.server_address[1]
        assert not avvio.risponde_salute(porta, timeout=2)
        avvio.scrivi_blocco(porta)
        assert avvio.istanza_attiva() is None
    finally:
        srv.shutdown()
        srv.server_close()


def test_g53_04_redirezione_non_seguita(cartella_dati):
    """Un servizio che risponde con una redirezione verso un'istanza vera non è un'istanza."""
    vera = _server({"ok": True, "app": APP_NAME, "versione": APP_VERSION})
    rinvio = _server(stato=302, intestazioni=[("Location", f"http://127.0.0.1:{vera.server_address[1]}/api/salute")])
    try:
        assert avvio.risponde_salute(vera.server_address[1], timeout=2)
        assert not avvio.risponde_salute(rinvio.server_address[1], timeout=2)
    finally:
        for s in (vera, rinvio):
            s.shutdown()
            s.server_close()


def test_g53_04_controllo_locale_senza_proxy(cartella_dati, monkeypatch):
    """Il controllo dell'istanza parla direttamente con 127.0.0.1 anche se l'ambiente indica un proxy HTTP.
    Protettivo: verde anche sul commit congelato su Linux (la libreria esclude già l'indirizzo locale dal proxy);
    sorveglia che il controllo esplicito senza proxy, aggiunto con G53-04, non lo cambi."""
    vera = _server({"ok": True, "app": APP_NAME, "versione": APP_VERSION})
    for v in ("HTTP_PROXY", "http_proxy"):
        monkeypatch.setenv(v, "http://127.0.0.1:9")   # porta chiusa
    for v in ("NO_PROXY", "no_proxy"):
        monkeypatch.delenv(v, raising=False)
    try:
        assert avvio.risponde_salute(vera.server_address[1], timeout=2)
    finally:
        vera.shutdown()
        vera.server_close()


def test_g53_04_autotest_rifiuta_una_versione_diversa(cartella_dati, monkeypatch, capsys):
    monkeypatch.setattr(avvio, "APP_VERSION", "9.9.9-attesa")
    assert avvio.autotest() == 1
    uscita = capsys.readouterr().out
    assert "AUTOTEST FALLITO" in uscita and "AUTOTEST OK" not in uscita


# ---------------------------------------------------------------- G53-05

@pytest.mark.parametrize("contenuto", [
    '{"porta": 1e309}', '{"porta": true}', '{"porta": 12.5}', '{"porta": 0}', '{"porta": -1}',
    '{"porta": 65536}', '{"porta": "12345"}', '{"porta": null}', '[]', '{"porta": 1, "porta": 2}',
    pytest.param('{"porta": 1' + '0' * 5000 + '}', id="intero-di-5000-cifre"),
])
def test_g53_05_blocco_non_valido_e_orfano(contenuto, cartella_dati):
    avvio.percorso_blocco().write_text(contenuto, encoding="utf-8")
    assert avvio.leggi_blocco() is None
    assert avvio.istanza_attiva() is None


def test_g53_05_blocco_valido_letto(cartella_dati):
    """Protettivo: una porta intera valida si legge."""
    avvio.percorso_blocco().write_text('{"porta": 12345}', encoding="utf-8")
    assert avvio.leggi_blocco() == 12345


def test_g53_03_stessi_servizi_in_scrittura_e_in_lettura():
    """La rotta accetta il modello per servizi.SERVIZI; la lettura delle impostazioni conserva i modelli dei servizi
    predefiniti. Le due liste devono coincidere, altrimenti torna l'asimmetria di G53-03."""
    assert set(config.IMPOSTAZIONI_PREDEFINITE["ai_modello"]) == set(servizi.SERVIZI)
