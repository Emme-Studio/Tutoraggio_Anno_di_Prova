"""Regressioni dell'audit giro 60: senza portachiavi raggiungibile, né l'eliminazione né il salvataggio di una chiave
API si dichiarano verificati; e una chiave valida solo per la sessione non è presentata come salvata.

- G60-01 (Alta, condizionata): con il portachiavi non raggiungibile, «Elimina la chiave» toglieva la chiave della
  sessione e rispondeva come riuscita, mentre una chiave salvata in precedenza poteva tornare attiva al prossimo
  avvio; anche il salvataggio non diceva nulla della chiave precedente.
- G60-02 (Bassa): l'interfaccia scriveva «Una chiave è salvata» anche per una chiave solo di sessione (il test
  dell'interfaccia è in test_ui.py; qui la parte dell'API).

Eseguito sul commit congelato 5b5f478 prima della correzione (LAVORI/AUDIT/giro60/ROSSO_SU_5b5f478.txt)."""

import pytest

from tutorprova.ai import chiavi
from tutorprova.db import Archivio
from tutorprova.server import create_app

FRASE = "potrebbe essere ancora lì"
H = {"X-TutorProva": "1"}   # come in test_api.py


class _Sicuro:
    def __init__(self):
        self.dati = {}

    def set_password(self, s, u, p):
        self.dati[(s, u)] = p

    def get_password(self, s, u):
        return self.dati.get((s, u))

    def delete_password(self, s, u):
        self.dati.pop((s, u), None)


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


# ---------------------------------------------------------------- G60-01

def test_g60_01_elimina_senza_portachiavi_non_si_dichiara_verificata(monkeypatch):
    monkeypatch.setattr(chiavi, "_kr", lambda: None)
    chiavi._SESSIONE["openai"] = "sk-prova-1234567890"
    avviso = chiavi.elimina_chiave("openai")
    assert chiavi.leggi_chiave("openai") is None          # la chiave della sessione è tolta
    assert avviso and FRASE in avviso


def test_g60_01_rotta_delete_riporta_l_avviso(client, monkeypatch):
    monkeypatch.setattr(chiavi, "_kr", lambda: None)
    chiavi._SESSIONE["openai"] = "sk-prova-1234567890"
    r = client.delete("/api/chiavi/openai", headers=H)
    assert r.status_code == 200
    corpo = r.get_json()
    assert corpo["presente"] is False
    assert FRASE in (corpo.get("avviso") or "")


def test_g60_01_elimina_con_portachiavi_verificata_senza_avviso(monkeypatch):
    """Protettivo: con il portachiavi raggiungibile e la chiave tolta davvero, nessun avviso."""
    kr = _Sicuro()
    kr.dati[(chiavi.APP_SLUG, "openai")] = "sk-prova-1234567890"
    monkeypatch.setattr(chiavi, "_kr", lambda: kr)
    assert chiavi.elimina_chiave("openai") == ""
    assert kr.dati == {}


def test_g60_01_salva_senza_portachiavi_dice_che_la_precedente_non_e_verificata(monkeypatch):
    monkeypatch.setattr(chiavi, "_kr", lambda: None)
    esito = chiavi.imposta_chiave("openai", "sk-prova-1234567890")
    assert esito["persistente"] is False
    assert esito.get("precedente_incerta") is True
    assert FRASE in esito["avviso"]
    assert "reinserita al prossimo avvio" in esito["avviso"]          # resta vero (G58-02)


def test_g60_01_salva_con_backend_non_sicuro_dice_che_la_precedente_non_e_verificata(monkeypatch):
    monkeypatch.setattr(chiavi, "_kr_e_motivo", lambda: (None, "non sicuro:PlaintextKeyring"))
    esito = chiavi.imposta_chiave("openai", "sk-prova-1234567890")
    assert "non è uno di quelli sicuri" in esito["avviso"] and FRASE in esito["avviso"]
    assert esito.get("precedente_incerta") is True


def test_g60_01_salva_con_portachiavi_nessun_avviso_sulla_precedente(monkeypatch):
    """Protettivo: con il portachiavi che conserva la chiave, nessun avviso e nessuna incertezza."""
    monkeypatch.setattr(chiavi, "_kr", lambda: _Sicuro())
    esito = chiavi.imposta_chiave("openai", "sk-prova-1234567890")
    assert esito == {"persistente": True, "avviso": ""}


# ---------------------------------------------------------------- G60-02

def test_g60_02_api_distingue_la_chiave_di_sessione(client, monkeypatch):
    monkeypatch.setattr(chiavi, "_kr", lambda: None)
    client.post("/api/chiavi/openai", json={"chiave": "sk-prova-1234567890"}, headers=H)
    corpo = client.get("/api/chiavi").get_json()
    assert corpo["openai"] is True
    assert corpo["solo_sessione"]["openai"] is True


def test_g60_02_api_chiave_nel_portachiavi_non_e_di_sessione(client, monkeypatch):
    kr = _Sicuro()   # una sola istanza: il portachiavi deve conservare la chiave fra una chiamata e l'altra
    monkeypatch.setattr(chiavi, "_kr", lambda: kr)
    client.post("/api/chiavi/openai", json={"chiave": "sk-prova-1234567890"}, headers=H)
    corpo = client.get("/api/chiavi").get_json()
    assert corpo["openai"] is True
    assert corpo["solo_sessione"]["openai"] is False
