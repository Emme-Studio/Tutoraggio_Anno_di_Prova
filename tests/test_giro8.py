"""Regressioni dell'audit giro 8: la stessa proprietà vale su tutti i canali che la usano (copertura del Word, date
dell'approvazione, testo nelle esportazioni), nessun inoltro delle credenziali, strumenti che non dichiarano successi
senza aver fatto nulla.

Ogni test è stato eseguito sul commit 9a46942 prima della correzione e lì falliva per la ragione descritta nel suo
commento, salvo quelli dichiarati protettivi (vedi LAVORI/AUDIT/giro8/RIMEDIAZIONE.md)."""

import importlib.util
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import openpyxl
import pytest

from tutorprova import config, documenti, dominio, esporta
from tutorprova.ai import ponte, proposte, servizi, subagenti
from tutorprova.dominio import ErroreDominio

RADICE = Path(__file__).resolve().parents[1]


@pytest.fixture
def ai_accesa(cartella_dati):
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte"})


# ---------------------------------------------------------------- G8-01: copertura del Word, una sola descrizione

def _docx_con_commento(percorso):
    import docx
    d = docx.Document()
    p = d.add_paragraph("Il patto si firma entro novembre.")
    if hasattr(d, "add_comment"):
        d.add_comment(p.runs, text="NOTA RISERVATA: scadenza diversa.", author="Prova")
    d.save(str(percorso))


def test_g8_01_word_mai_incluso_per_intero_per_l_assistente(cartella_dati, archivio, percorso_tutor, tmp_path,
                                                           ai_accesa):
    """Sul commit 9a46942 un Word con un commento (non letto) risultava all'assistente «testo unico (…), incluso per
    intero», mentre la sezione Documenti diceva «note e commenti esclusi»."""
    pid = percorso_tutor["id"]
    f = tmp_path / "patto.docx"
    _docx_con_commento(f)
    d = documenti.carica_documento(archivio, "tutor", pid, "modulo_patto", f)
    r = ponte.prepara(archivio, pid, "estrattore_scadenze", "", [d["id"]])
    assert "NOTA RISERVATA" not in r["messaggio"]            # il commento non si legge (limite dichiarato)
    assert "per intero" not in r["messaggio"]
    frase = r["copertura"][0]["dichiarazione"]
    assert documenti.AMBITO_WORD in frase and "note e commenti esclusi" in frase


def test_g8_01_stessa_descrizione_in_documenti_e_assistente(cartella_dati, archivio, percorso_tutor, tmp_path,
                                                           ai_accesa):
    """La descrizione di ciò che si legge del Word viene da un solo punto (documenti.AMBITO_WORD), usato sia dalla
    sezione Documenti sia dalla copertura inviata all'assistente."""
    import inspect
    from tutorprova import rotte
    assert "AMBITO_WORD" in inspect.getsource(rotte) and "AMBITO_WORD" in inspect.getsource(subagenti)
    assert "corpo, tabelle, caselle di testo, intestazioni e piè di pagina" not in inspect.getsource(rotte)


def test_g8_01_testo_semplice_resta_per_intero(archivio, percorso_tutor, ai_accesa):
    """Protettivo: un file di testo si legge davvero tutto e resta «incluso per intero»."""
    from test_ai import _documento
    pid = percorso_tutor["id"]
    did = _documento(archivio, pid, ["Il bilancio si consegna entro ottobre."], nome="note.txt")
    archivio.esegui("UPDATE documento SET pagine = NULL WHERE id = ?", (did,))
    r = ponte.prepara(archivio, pid, "estrattore_scadenze", "", [did])
    assert "note.txt: testo unico (documento senza numeri di pagina), incluso per intero." in r["messaggio"]


# ---------------------------------------------------------------- G8-02: niente redirect con le credenziali

class _Registro(BaseHTTPRequestHandler):
    ricevute: list = []
    destinazione = ""

    def _rispondi(self):
        if self.server.ruolo == "primo":
            self.send_response(302)
            self.send_header("Location", _Registro.destinazione)
            self.end_headers()
        else:
            _Registro.ricevute.append((self.command, self.headers.get("Authorization"), self.headers.get("x-api-key")))
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'{"choices": [{"message": {"content": "{}"}, "finish_reason": "stop"}]}')

    do_GET = do_POST = _rispondi

    def log_message(self, *a):
        pass


@pytest.fixture
def due_server():
    _Registro.ricevute = []
    serv = []
    for ruolo in ("secondo", "primo"):
        s = ThreadingHTTPServer(("127.0.0.1", 0), _Registro)
        s.ruolo = ruolo
        threading.Thread(target=s.serve_forever, daemon=True).start()
        serv.append(s)
    _Registro.destinazione = f"http://127.0.0.1:{serv[0].server_address[1]}/raccolta"
    yield f"http://127.0.0.1:{serv[1].server_address[1]}/v1/chat/completions"
    for s in serv:
        s.shutdown()


def test_g8_02_redirect_non_seguito_e_credenziali_non_inoltrate(cartella_dati, due_server):
    """Sul commit 9a46942 il secondo server riceveva «('GET', 'Bearer FAKE', 'FAKE')» dopo il 302 del primo."""
    with pytest.raises(ErroreDominio, match="redirezione"):
        servizi._post("openai", due_server, {"Authorization": "Bearer FAKE", "x-api-key": "FAKE"}, {}, "FAKE")
    assert _Registro.ricevute == [], "le credenziali sono arrivate al secondo indirizzo"


# ---------------------------------------------------------------- G8-03: date dell'approvazione validate prima

def _proposta(archivio, pid, scadenza="2026-10-31"):
    return proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito",
                         {"fase": "avvio", "titolo": "Prova data", "proprietario": "tutor", "scadenza": scadenza}, None)


@pytest.mark.parametrize("scadenza", [False, 0, [], {}, "2026-13-01", "2026-02-30", "domani", 20261031, True])
def test_g8_03_approvazione_rifiuta_date_non_valide(archivio, percorso_tutor, scadenza):
    """Sul commit 9a46942 «2026-13-01» dava IndexError e False, 0, [], {} creavano un compito senza scadenza."""
    pid = percorso_tutor["id"]
    p = _proposta(archivio, pid)
    prima = esporta.confronto_canonico(archivio)
    with pytest.raises(ErroreDominio, match="(?i)scadenza|data"):
        proposte.approva(archivio, "tutor", p["id"], {"scadenza": scadenza})
    assert esporta.confronto_canonico(archivio) == prima
    assert archivio.riga("SELECT stato FROM proposta_ai WHERE id = ?", (p["id"],))["stato"] == "in_attesa"


@pytest.mark.parametrize("scadenza", [None, ""])
def test_g8_03_approvazione_senza_scadenza_resta_ammessa(archivio, percorso_tutor, scadenza):
    """Protettivo: togliere la scadenza (vuota o null) resta possibile."""
    p = _proposta(archivio, percorso_tutor["id"])
    proposte.approva(archivio, "tutor", p["id"], {"scadenza": scadenza})
    assert archivio.riga("SELECT scadenza, natura_scadenza FROM compito WHERE titolo = 'Prova data'") == \
        {"scadenza": None, "natura_scadenza": "nessuna"}


@pytest.mark.parametrize("scadenza", [None, 5, [], "2026-13-01", "x"])
def test_g8_03_data_nella_citazione_mai_eccezioni(scadenza):
    assert proposte.data_nella_citazione(scadenza, "entro il 31 ottobre 2026") is False


# ---------------------------------------------------------------- G8-04, G8-05: testo intatto nelle esportazioni

@pytest.mark.parametrize("titolo", ["#N/A", "#DIV/0!", "#REF!", "#VALUE!", "#NULL!", "#NUM!", "#NAME?"])
def test_g8_04_codici_di_errore_restano_testo(archivio, percorso_tutor, tmp_path, titolo):
    """Sul commit 9a46942 «#N/A» diventava una cella di errore (tipo «e»)."""
    pid = percorso_tutor["id"]
    dominio.crea_compito(archivio, "tutor", pid, {"fase": "avvio", "titolo": titolo, "proprietario": "tutor"})
    dominio.crea_punto(archivio, "tutor", pid, {"domanda": titolo})
    f = esporta.scadenzario_xlsx(archivio, "tutor", pid, tmp_path / "s.xlsx")
    wb = openpyxl.load_workbook(f)
    celle = [c for ws in wb.worksheets for r in ws.iter_rows() for c in r if c.value == titolo]
    assert len(celle) == 2 and all(c.data_type == "s" for c in celle), [(c.coordinate, c.data_type) for c in celle]


@pytest.mark.parametrize("testo", ["A\x01B", "fine\x00", "x\x1fy", "del\x7f"])
def test_g8_05_caratteri_di_controllo_rifiutati_all_ingresso(archivio, percorso_tutor, testo):
    """Sul commit 9a46942 un titolo «A\\x01B» era accettato: l'Excel falliva con IllegalCharacterError e il calendario
    conteneva il byte 0x01. Ora la regola è all'ingresso, per tutti i canali (compito, punto, percorso)."""
    pid = percorso_tutor["id"]
    with pytest.raises(ErroreDominio, match="caratteri non ammessi"):
        dominio.crea_compito(archivio, "tutor", pid, {"fase": "avvio", "titolo": testo, "proprietario": "tutor"})
    with pytest.raises(ErroreDominio, match="caratteri non ammessi"):
        dominio.crea_punto(archivio, "tutor", pid, {"domanda": testo})
    with pytest.raises(ErroreDominio, match="caratteri non ammessi"):
        dominio.aggiorna_percorso(archivio, "tutor", pid, {"scuola": testo})


def test_g8_05_a_capo_e_tabulazioni_restano_ammessi(archivio, percorso_tutor, tmp_path):
    """Protettivo: a capo e tabulazioni non sono caratteri vietati."""
    pid = percorso_tutor["id"]
    dominio.crea_compito(archivio, "tutor", pid, {"fase": "avvio", "titolo": "riga", "proprietario": "tutor",
                                                  "descrizione": "prima\nseconda\tcolonna\r\nterza"})
    esporta.scadenzario_xlsx(archivio, "tutor", pid, tmp_path / "s.xlsx")
    esporta.scadenze_ics(archivio, pid, tmp_path / "s.ics")


def test_g8_05_esportazioni_difese_anche_con_dati_gia_presenti(archivio, percorso_tutor, tmp_path):
    """Seconda difesa: un carattere di controllo già nell'archivio (scritto prima della regola) ferma le esportazioni
    con un messaggio, niente file non valido."""
    pid = percorso_tutor["id"]
    c = dominio.crea_compito(archivio, "tutor", pid, {"fase": "avvio", "titolo": "ok", "proprietario": "tutor",
                                                      "scadenza": "2026-11-05"})
    archivio.esegui("UPDATE compito SET titolo = 'A' || char(1) || 'B' WHERE id = ?", (c["id"],))
    with pytest.raises(ErroreDominio, match="caratteri non ammessi"):
        esporta.scadenzario_xlsx(archivio, "tutor", pid, tmp_path / "s.xlsx")
    with pytest.raises(ErroreDominio, match="caratteri non ammessi"):
        esporta.scadenze_ics(archivio, pid, tmp_path / "s.ics")
    assert not (tmp_path / "s.xlsx").exists() and not (tmp_path / "s.ics").exists()
    assert any("caratteri non ammessi" in e for e in dominio.valida_integrita(archivio))


# ---------------------------------------------------------------- G8-06: nessun successo con zero prove

def _strumento():
    spec = importlib.util.spec_from_file_location("prova_discr", RADICE / "strumenti" / "prova_discriminazione.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


@pytest.mark.parametrize("argomenti", [["ID_INESISTENTE"], ["C01", "ID_INESISTENTE"]])
def test_g8_06_identificativi_inesistenti_rifiutati(monkeypatch, capsys, argomenti):
    """Sul commit 9a46942 un id inesistente dava «0/0 prove discriminano» con codice 0 (e in una selezione mista
    l'id sbagliato era ignorato)."""
    m = _strumento()
    eseguite = []
    monkeypatch.setattr(m, "esegui", lambda p: eseguite.append(p["id"]) or {"id": p["id"], "esito": "DISCRIMINA"})
    monkeypatch.setattr(m.sys, "argv", ["prova_discriminazione.py", *argomenti])
    assert m.main() == 2
    assert eseguite == [] and "ID_INESISTENTE" in capsys.readouterr().err


def test_g8_06_selezione_valida_eseguita(monkeypatch):
    """Protettivo: una selezione di id esistenti si esegue."""
    m = _strumento()
    monkeypatch.setattr(m, "esegui", lambda p: {"id": p["id"], "esito": "DISCRIMINA"})
    monkeypatch.setattr(m.sys, "argv", ["prova_discriminazione.py", "C01"])
    assert m.main() == 0


@pytest.mark.parametrize("scadenza", [20261031, True, 2026.1])
def test_g8_03_dominio_accetta_solo_date_scritte_come_testo(archivio, percorso_tutor, scadenza):
    """Stessa forma nel dominio (§4.2): 20261031 (numero) era accettato come 31/10/2026 perché convertito in testo
    e letto nel formato ISO compatto. Sul commit 9a46942 il compito si creava."""
    with pytest.raises(ErroreDominio, match="AAAA-MM-GG"):
        dominio.crea_compito(archivio, "tutor", percorso_tutor["id"],
                             {"fase": "avvio", "titolo": "t", "proprietario": "tutor", "scadenza": scadenza})
