"""Regressioni dell'audit giro 62: un'eliminazione fallita della chiave API non cambia la chiave in uso.

- G62-01 (Alta, condizionata): `_elimina` toglieva la chiave della sessione prima di cancellare quella del
  portachiavi; se la cancellazione falliva (503) la chiave salvata in precedenza diventava subito quella usata, e
  l'interfaccia non rileggeva lo stato. Il test dell'interfaccia è in test_ui.py.

Eseguito sul commit congelato 2728a7a prima della correzione (LAVORI/AUDIT/giro62/ROSSO_SU_2728a7a.txt)."""

import pytest

keyring = pytest.importorskip("keyring")
from keyring.errors import NoKeyringError  # noqa: E402

from tutorprova.ai import chiavi  # noqa: E402
from tutorprova.db import Archivio  # noqa: E402
from tutorprova.dominio import ErroreDominio  # noqa: E402
from tutorprova.server import create_app  # noqa: E402

H = {"X-TutorProva": "1"}   # come in test_api.py


class _Ostinato:
    """Portachiavi con una chiave vecchia; la cancellazione solleva un errore, non fa nulla, riesce o non trova il
    portachiavi, secondo il comportamento scelto."""

    def __init__(self, comportamento):
        self.comportamento = comportamento
        self.valore = "sk-vecchia-di-prova"

    def get_password(self, s, u):
        return self.valore

    def set_password(self, s, u, p):
        self.valore = p

    def delete_password(self, s, u):
        if self.comportamento == "eccezione":
            raise RuntimeError("cancellazione negata")
        if self.comportamento == "senza_portachiavi":
            raise NoKeyringError("backend non disponibile")
        if self.comportamento == "riesce":
            self.valore = None
        # "ignora": ritorna senza cancellare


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


@pytest.mark.parametrize("comportamento", ["eccezione", "ignora"])
def test_g62_01_eliminazione_fallita_non_cambia_la_chiave_in_uso(monkeypatch, comportamento):
    kr = _Ostinato(comportamento)
    monkeypatch.setattr(chiavi, "_kr", lambda: kr)
    chiavi._SESSIONE["openai"] = "sk-nuova-di-prova"
    with pytest.raises(ErroreDominio) as e:
        chiavi.elimina_chiave("openai")
    assert chiavi.leggi_chiave("openai") == "sk-nuova-di-prova"
    assert "resta in uso" in str(e.value)


def test_g62_01_rotta_delete_fallita_lascia_la_chiave_di_sessione(client, monkeypatch):
    kr = _Ostinato("ignora")
    monkeypatch.setattr(chiavi, "_kr", lambda: kr)
    chiavi._SESSIONE["openai"] = "sk-nuova-di-prova"
    r = client.delete("/api/chiavi/openai", headers=H)
    assert r.status_code == 503
    dati = client.get("/api/chiavi").get_json()
    assert dati["solo_sessione"]["openai"] is True and dati["stato_portachiavi"]["openai"] == "presente"


def test_g62_01_eliminazione_riuscita_toglie_tutto(monkeypatch):
    """Protettivo."""
    kr = _Ostinato("riesce")
    monkeypatch.setattr(chiavi, "_kr", lambda: kr)
    chiavi._SESSIONE["openai"] = "sk-nuova-di-prova"
    assert chiavi.elimina_chiave("openai") == ""
    assert chiavi.leggi_chiave("openai") is None and kr.valore is None


def test_g62_01_senza_portachiavi_toglie_la_sessione_con_l_avviso(monkeypatch):
    """Protettivo: il caso del giro 60 resta com'era (sessione tolta, avviso)."""
    kr = _Ostinato("senza_portachiavi")
    monkeypatch.setattr(chiavi, "_kr", lambda: kr)
    chiavi._SESSIONE["openai"] = "sk-nuova-di-prova"
    assert "potrebbe essere ancora lì" in chiavi.elimina_chiave("openai")
    assert "openai" not in chiavi._SESSIONE
