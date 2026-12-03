"""Regressioni dell'audit giro 54.

- G54-01: se il browser non si apriva (webbrowser.open restituisce False) il programma taceva e, con un'istanza già
  aperta, usciva con 0.
- G54-02: se la scrittura del file di blocco falliva dopo l'avvio del server, server e blocco del processo non venivano
  chiusi esplicitamente.
- G54-03: un errore 404 di Ollama era sempre attribuito al modello mancante, anche con un indirizzo sbagliato.

Eseguito sul commit congelato 20d9a10 prima della correzione: lì i test non protettivi fallivano per la ragione
descritta (LAVORI/AUDIT/giro54/ROSSO_SU_20d9a10.txt)."""

import io
import threading
import urllib.error

import pytest

from tutorprova import avvio
from tutorprova.ai import servizi
from tutorprova.dominio import ErroreDominio


# ---------------------------------------------------------------- G54-01

def _browser_che_fallisce(monkeypatch, valore=False):
    aperti, messaggi = [], []

    def apri(url):
        aperti.append(url)
        if isinstance(valore, Exception):
            raise valore
        return valore

    monkeypatch.setattr(avvio.webbrowser, "open", apri)
    monkeypatch.setattr(avvio, "mostra_errore", messaggi.append)
    return aperti, messaggi


@pytest.mark.parametrize("valore", [False, None, OSError("nessun browser")], ids=["False", "None", "eccezione"])
def test_g54_01_istanza_gia_aperta_browser_non_aperto(valore, cartella_dati, monkeypatch):
    monkeypatch.setattr(avvio, "istanza_attiva", lambda: 12345)
    aperti, messaggi = _browser_che_fallisce(monkeypatch, valore)
    assert avvio.principale(["--dati", str(cartella_dati)]) == 1
    assert aperti == ["http://127.0.0.1:12345/"]
    assert len(messaggi) == 1 and "browser" in messaggi[0] and "http://127.0.0.1:12345/" in messaggi[0]


def test_g54_01_istanza_gia_aperta_browser_aperto(cartella_dati, monkeypatch):
    """Protettivo: con il browser aperto si esce con 0 e senza messaggi."""
    monkeypatch.setattr(avvio, "istanza_attiva", lambda: 12345)
    aperti, messaggi = _browser_che_fallisce(monkeypatch, True)
    assert avvio.principale(["--dati", str(cartella_dati)]) == 0
    assert aperti == ["http://127.0.0.1:12345/"] and messaggi == []


def test_g54_01_nuova_istanza_dice_l_indirizzo(cartella_dati, monkeypatch):
    """Una nuova istanza resta avviata (il server funziona) e dice quale indirizzo aprire a mano."""
    aperti, messaggi = _browser_che_fallisce(monkeypatch, False)
    istanze = []
    originale = avvio.avvia_server

    def avvia_e_ferma(*a, **k):
        ist = originale(*a, **k)
        istanze.append(ist)
        # arresto di sicurezza: se nessun messaggio arriva (il difetto), il test fallisce invece di restare appeso
        t = threading.Timer(3.0, ist.fermato.set)
        t.daemon = True
        t.start()
        return ist

    monkeypatch.setattr(avvio, "avvia_server", avvia_e_ferma)

    def chiudi_dopo_il_messaggio(testo):
        messaggi.append(testo)
        istanze[0].fermato.set()   # l'utente chiude il programma

    monkeypatch.setattr(avvio, "mostra_errore", chiudi_dopo_il_messaggio)
    assert avvio.principale(["--dati", str(cartella_dati)]) == 0
    assert len(aperti) == 1 and len(messaggi) == 1 and aperti[0] in messaggi[0]


# ---------------------------------------------------------------- G54-02

class _Finta:
    def __init__(self):
        self.chiusa = 0
        self.rilasciato = 0
        self.porta = 12345


def test_g54_02_pulizia_se_la_scrittura_del_blocco_fallisce(cartella_dati, monkeypatch):
    stato = _Finta()

    class Istanza:
        porta = 12345

        def chiudi(self):
            stato.chiusa += 1

    class Blocco:
        def __init__(self, percorso):
            pass

        def acquisisci(self):
            return True

        def rilascia(self):
            stato.rilasciato += 1

    def scrittura_fallita(porta):
        raise OSError("disco pieno")

    monkeypatch.setattr(avvio, "istanza_attiva", lambda: None)
    monkeypatch.setattr(avvio, "BloccoProcesso", Blocco)
    monkeypatch.setattr(avvio, "avvia_server", lambda porta: Istanza())
    monkeypatch.setattr(avvio, "scrivi_blocco", scrittura_fallita)
    monkeypatch.setattr(avvio, "mostra_errore", lambda testo: None)
    assert avvio.principale(["--dati", str(cartella_dati)]) == 1
    assert stato.chiusa == 1 and stato.rilasciato == 1


def test_g54_02_blocco_rilasciato_anche_se_la_chiusura_fallisce(cartella_dati, monkeypatch):
    stato = _Finta()

    class Istanza:
        porta = 12345

        def chiudi(self):
            raise OSError("chiusura fallita")

    class Blocco:
        def __init__(self, percorso):
            pass

        def acquisisci(self):
            return True

        def rilascia(self):
            stato.rilasciato += 1

    monkeypatch.setattr(avvio, "istanza_attiva", lambda: None)
    monkeypatch.setattr(avvio, "BloccoProcesso", Blocco)
    monkeypatch.setattr(avvio, "avvia_server", lambda porta: Istanza())
    monkeypatch.setattr(avvio, "scrivi_blocco", lambda porta: (_ for _ in ()).throw(OSError("disco pieno")))
    monkeypatch.setattr(avvio, "mostra_errore", lambda testo: None)
    assert avvio.principale(["--dati", str(cartella_dati)]) == 1
    assert stato.rilasciato == 1


# ---------------------------------------------------------------- G54-03

def test_g54_03_ollama_404_non_e_sempre_il_modello(monkeypatch):
    url = "http://127.0.0.1:11434/sbagliato/api/chat"

    def errore_404(req, timeout):
        raise urllib.error.HTTPError(req.full_url, 404, "Not Found", {}, io.BytesIO(b"404 page not found"))

    monkeypatch.setattr(servizi, "_apri", errore_404)
    with pytest.raises(ErroreDominio) as e:
        servizi._post("ollama", url, {}, {"model": "llama3.1"}, None)
    m = e.value.messaggio
    assert not m.startswith("Ollama: modello non trovato")
    assert url in m and "indirizzo" in m and "ollama pull" in m
