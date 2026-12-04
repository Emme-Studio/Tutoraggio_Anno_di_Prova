"""Regressioni dell'audit giro 61: «non verificabile» non è «assente», in nessun punto della catena portachiavi →
Python → API → interfaccia.

- G61-01 (Alta, condizionata): dopo un salvataggio fallito, se anche la lettura della chiave precedente sollevava
  «nessun portachiavi», l'esito era «nessuna»: nessun avviso, mentre la chiave precedente poteva tornare.
- G61-02 (Alta, condizionata): un portachiavi non leggibile risultava «nessuna chiave salvata» (API `false`,
  interfaccia senza «Elimina la chiave»). I test dell'interfaccia sono in test_ui.py.

Eseguito sul commit congelato 351b5af prima della correzione (LAVORI/AUDIT/giro61/ROSSO_SU_351b5af.txt)."""

import pytest

keyring = pytest.importorskip("keyring")
from keyring.errors import NoKeyringError  # noqa: E402

from tutorprova.ai import chiavi  # noqa: E402
from tutorprova.db import Archivio  # noqa: E402
from tutorprova.server import create_app  # noqa: E402

H = {"X-TutorProva": "1"}   # come in test_api.py


class _Intermittente:
    """Portachiavi che contiene una chiave vecchia e, finché non è disponibile, solleva NoKeyringError."""

    def __init__(self, valore="sk-vecchia-di-prova"):
        self.disponibile = False
        self.valore = valore

    def _controlla(self):
        if not self.disponibile:
            raise NoKeyringError("backend non disponibile")

    def get_password(self, s, u):
        self._controlla()
        return self.valore

    def set_password(self, s, u, p):
        self._controlla()
        self.valore = p

    def delete_password(self, s, u):
        self._controlla()
        self.valore = None


@pytest.fixture(autouse=True)
def _sessione_pulita():
    chiavi._SESSIONE.clear()
    yield
    chiavi._SESSIONE.clear()


@pytest.fixture
def client(tmp_path):
    a = Archivio(tmp_path / "a.sqlite3")
    yield create_app(a).test_client()
    a.chiudi()


# ---------------------------------------------------------------- G61-01

def test_g61_01_nessun_portachiavi_durante_il_salvataggio_non_e_nessuna_precedente(monkeypatch):
    kr = _Intermittente()
    monkeypatch.setattr(chiavi, "_kr", lambda: kr)
    esito = chiavi.imposta_chiave("openai", "sk-nuova-di-prova")
    assert esito["persistente"] is False
    assert esito.get("precedente_incerta") is True
    assert "potrebbe tornare" in esito["avviso"]
    assert chiavi.leggi_chiave("openai") == "sk-nuova-di-prova"
    chiavi._SESSIONE.clear()          # chiusura del programma
    kr.disponibile = True             # il portachiavi torna raggiungibile
    assert chiavi.leggi_chiave("openai") == "sk-vecchia-di-prova", "la simulazione deve riprodurre il rischio"


# ---------------------------------------------------------------- G61-02

def test_g61_02_portachiavi_non_raggiungibile_e_non_verificabile(monkeypatch):
    monkeypatch.setattr(chiavi, "_kr", lambda: _Intermittente())
    assert chiavi.stato_chiave("openai") == {"presente": False, "solo_sessione": False,
                                             "stato_portachiavi": "non_verificabile",
                                             "salvata_utilizzabile": False}  # G69-01: campo aggiunto al giro 69


def test_g61_02_senza_portachiavi_e_non_verificabile(monkeypatch):
    monkeypatch.setattr(chiavi, "_kr", lambda: None)
    assert chiavi.stato_chiave("openai")["stato_portachiavi"] == "non_verificabile"


def test_g61_02_api_distingue_assenza_e_incertezza(client, monkeypatch):
    monkeypatch.setattr(chiavi, "_kr", lambda: _Intermittente())
    dati = client.get("/api/chiavi").get_json()
    assert dati["openai"] is False
    assert dati["stato_portachiavi"]["openai"] == "non_verificabile"


def test_g61_02_assenza_verificata(monkeypatch):
    """Protettivo: portachiavi leggibile e vuoto."""
    kr = _Intermittente(valore=None)
    kr.disponibile = True
    monkeypatch.setattr(chiavi, "_kr", lambda: kr)
    assert chiavi.stato_chiave("openai") == {"presente": False, "solo_sessione": False, "stato_portachiavi": "assente",
                                             "salvata_utilizzabile": False}  # G69-01: campo aggiunto al giro 69


def test_g61_02_chiave_salvata_leggibile(client, monkeypatch):
    """Protettivo: portachiavi leggibile con la chiave."""
    kr = _Intermittente()
    kr.disponibile = True
    monkeypatch.setattr(chiavi, "_kr", lambda: kr)
    dati = client.get("/api/chiavi").get_json()
    assert dati["openai"] is True
    assert dati["solo_sessione"]["openai"] is False
    assert dati["stato_portachiavi"]["openai"] == "presente"


def test_g61_02_sessione_e_portachiavi_indipendenti(monkeypatch):
    """Una chiave di sessione non dice nulla della copia nel portachiavi: lo stato del portachiavi si legge comunque."""
    kr = _Intermittente()
    kr.disponibile = True
    monkeypatch.setattr(chiavi, "_kr", lambda: kr)
    chiavi._SESSIONE["openai"] = "sk-di-sessione"
    assert chiavi.stato_chiave("openai") == {"presente": True, "solo_sessione": True, "stato_portachiavi": "presente",
                                             "salvata_utilizzabile": True}  # G69-01: campo aggiunto al giro 69


def test_g61_02_mai_il_valore(client, monkeypatch):
    """C29: lo stato non contiene mai la chiave."""
    kr = _Intermittente("sk-SEGRETISSIMA-1234567890")
    kr.disponibile = True
    monkeypatch.setattr(chiavi, "_kr", lambda: kr)
    chiavi._SESSIONE["anthropic"] = "sk-ALTRA-SEGRETA-1234567890"
    testo = client.get("/api/chiavi").get_data(as_text=True)
    assert "SEGRETISSIMA" not in testo and "ALTRA-SEGRETA" not in testo
