"""Regressioni dell'audit giro 48 (parte non interfaccia; G48-04 e G48-05 sono in test_ui.py).

- G48-01: un contenitore rimasto aperto rende la risposta tagliata, qualunque cosa contenga («{» da solo compreso).
- G48-02: JSON non univoco (chiave ripetuta, NaN, Infinity, numero che diventa infinito) si rifiuta.
- G48-03: un annidamento troppo profondo è un errore del programma che spiega, mai un'eccezione imprevista.
- Stessa forma (§4.2): la decodifica rigorosa vale per ogni JSON che arriva da fuori (servizi, file di scambio,
  backup, impostazioni).

Eseguito sul commit congelato del giro 48 prima della correzione: lì falliva per la ragione descritta."""

import io
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from tutorprova import config, dominio
from tutorprova.ai import ponte, proposte, servizi, subagenti
from tutorprova.db import Archivio
from tutorprova.dominio import ErroreDominio
from tutorprova.server import create_app

R = json.dumps({"risposta": "prima", "citazioni": [], "non_riscontrato": ""})
SECONDO = json.dumps({"risposta": "seconda", "citazioni": [], "non_riscontrato": ""})
PROFONDO = "[" * 100000 + "0" + "]" * 100000

RIFIUTATI = [
    pytest.param(R + " {", id="graffa-aperta-in-fondo"),
    pytest.param(R + " [", id="quadra-aperta-in-fondo"),
    pytest.param(R + ' {"', id="virgoletta-aperta-in-fondo"),
    pytest.param('{"risposta":"prima","risposta":"seconda","citazioni":[],"non_riscontrato":""}', id="chiave-ripetuta"),
    pytest.param('{"risposta":"x","citazioni":[],"non_riscontrato":"","extra":{"a":1,"a":2}}',
                 id="chiave-ripetuta-annidata"),
    pytest.param('{"risposta":"x","citazioni":[],"non_riscontrato":"","extra":NaN}', id="nan"),
    pytest.param('{"risposta":"x","citazioni":[],"non_riscontrato":"","extra":-Infinity}', id="infinity"),
    pytest.param('{"risposta":"x","citazioni":[],"non_riscontrato":"","extra":1e400}', id="numero-infinito"),
    pytest.param("```json\n" + '{"risposta":"x","risposta":"y","citazioni":[],"non_riscontrato":""}' + "\n```",
                 id="chiave-ripetuta-nel-recinto"),
    pytest.param(R + " " + "[" * 1100 + "0" + "]" * 1100, id="elenco-annidato-dopo-la-risposta"),
    pytest.param(R + " " + PROFONDO, id="annidamento-oltre-il-limite"),
    pytest.param("```json\n" + PROFONDO + "\n```", id="annidamento-nel-recinto"),
]


@pytest.mark.parametrize("testo", RIFIUTATI)
def test_g48_estrazione_rifiuta(testo):
    """Sul commit congelato le prime forme si accettavano; le ultime due sollevavano RecursionError."""
    with pytest.raises(ErroreDominio):
        subagenti.estrai_json(testo)


@pytest.mark.parametrize("testo", RIFIUTATI)
def test_g48_ponte_nessuna_proposta(archivio, percorso_tutor, testo):
    pid = percorso_tutor["id"]
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte"})
    with pytest.raises(ErroreDominio):
        ponte.importa(archivio, "tutor", pid, "lettore_documenti", testo)
    assert proposte.elenco(archivio, pid) == []


def test_g48_01_secondo_oggetto_interrotto_in_ogni_punto():
    """La proprietà generale chiesta dal revisore (§11.3): un secondo oggetto interrotto in qualunque punto fa
    rifiutare la risposta, come la prima risposta interrotta in qualunque punto."""
    accettati = []
    for n in range(1, len(SECONDO)):
        try:
            subagenti.estrai_json(R + " " + SECONDO[:n])
            accettati.append(n)
        except ErroreDominio:
            pass
    assert accettati == []
    for n in range(1, len(R)):
        with pytest.raises(ErroreDominio):
            subagenti.estrai_json(R[:n])


def test_g48_02_il_messaggio_dice_perche():
    with pytest.raises(ErroreDominio, match="compare due volte"):
        subagenti.estrai_json('{"a": 1, "a": 2}')
    with pytest.raises(ErroreDominio, match="NaN"):
        subagenti.estrai_json('{"a": NaN}')
    with pytest.raises(ErroreDominio, match="annidate troppo"):  # D-086: l'annidamento nella risposta intera
        subagenti.estrai_json('{"a": ' + PROFONDO + "}")


@pytest.mark.parametrize("testo,atteso", [
    # D-086: la prosa con rimandi fra parentesi senza blocco ora si rifiuta (test_giro50)
    ('{"a": 1.5e3, "b": -0, "c": [1, [2]], "d": "{ ["}', {"a": 1500.0, "b": 0, "c": [1, [2]], "d": "{ ["}),
])
def test_g48_risposte_regolari_restano_accettate(testo, atteso):
    """Protettivo: i rimandi fra quadre della prosa, i numeri ordinari e gli elenchi annidati dentro l'oggetto."""
    assert subagenti.estrai_json(testo) == atteso


# ---------------------------------------------------------------- stessa forma: gli altri ingressi JSON

class _Servizio:
    corpo = b"{}"

    def __init__(self):
        servizio = self

        class H(BaseHTTPRequestHandler):
            def do_POST(self):
                self.rfile.read(int(self.headers.get("Content-Length") or 0))
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(servizio.corpo)))
                self.end_headers()
                self.wfile.write(servizio.corpo)

            def log_message(self, *a):
                pass

        self.srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
        self.url = f"http://127.0.0.1:{self.srv.server_address[1]}"
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()


@pytest.fixture
def ollama_finto(cartella_dati, monkeypatch):
    s = _Servizio()
    monkeypatch.setitem(servizi.URL_BASE, "ollama", None)
    config.scrivi_impostazioni({"ai_attiva": True, "ollama_url": s.url, "ai_privacy_ok": {"ollama": True}})
    yield s
    s.srv.shutdown()
    s.srv.server_close()


@pytest.mark.parametrize("corpo", [
    pytest.param('{"message": {"content": "{}"}, "done": false, "done": true, "done_reason": "stop"}',
                 id="chiave-ripetuta"),
    pytest.param(PROFONDO, id="annidamento"),
])
def test_g48_servizi_risposta_non_univoca(ollama_finto, corpo):
    """Sul commit congelato la chiave ripetuta faceva valere l'ultimo «done» e l'annidamento sollevava
    RecursionError."""
    ollama_finto.corpo = corpo.encode("utf-8")
    with pytest.raises(ErroreDominio, match="formato leggibile"):
        servizi.chiama("ollama", "s", "u", "m", None)


def test_g48_servizi_dettaglio_errore_senza_ricorsione():
    assert servizi._dettaglio_errore(PROFONDO.encode("utf-8"), None) == ""


def test_g48_scambio_rifiuta_json_non_univoco(tmp_path):
    from tutorprova import scambio
    for nome, testo in (("doppio.json", '{"schema": 1, "schema": 2}'), ("profondo.json", PROFONDO)):
        f = tmp_path / nome
        f.write_text(testo, encoding="utf-8")
        with pytest.raises(ErroreDominio, match="controllo: JSON valido"):
            scambio._leggi_documento(f, None, "tutor")


@pytest.mark.parametrize("contenuto", [PROFONDO, '{"schema": 1, "schema": 2}'], ids=["annidamento", "chiave-ripetuta"])
def test_g48_ripristino_rifiuta_json_non_univoco(tmp_path, cartella_dati, contenuto):
    a = Archivio(tmp_path / "r.sqlite3")
    c = create_app(a).test_client()
    r = c.post("/api/ripristina", headers={"X-TutorProva": "1"}, content_type="multipart/form-data",
               data={"file": (io.BytesIO(contenuto.encode("utf-8")), "backup.json")})
    a.chiudi()
    assert r.status_code == 400, r.status_code
    assert "non è un backup leggibile" in r.get_json()["errore"]


def test_g48_impostazioni_illeggibili_non_fermano_il_programma(cartella_dati):
    config.percorso_impostazioni().parent.mkdir(parents=True, exist_ok=True)
    config.percorso_impostazioni().write_text(PROFONDO, encoding="utf-8")
    assert config.leggi_impostazioni()["ai_attiva"] is False


def test_g48_carica_json_e_un_value_error():
    """Chi già intercetta il JSON non valido (ValueError) rifiuta anche il JSON non univoco."""
    assert issubclass(dominio.JSONNonAmmesso, ValueError)
    assert dominio.carica_json('{"a": [1, 2.5, "x"]}') == {"a": [1, 2.5, "x"]}
