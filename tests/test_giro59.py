"""Regressioni dell'audit giro 59: le chiavi API solo nei portachiavi sicuri del sistema, e mai dichiarate salvate o
rimaste senza averlo accertato.

- G59-01 (Alta, condizionata): qualunque backend della libreria keyring era accettato, anche uno che salva in chiaro
  su disco (per esempio PlaintextKeyring di keyrings.alt), contro C29.
- G59-02: un salvataggio senza errori era preso per prova di persistenza; con un backend che non conserva nulla la
  chiave risultava salvata ma era persa.
- G59-03: l'avviso del giro 58 dichiarava «ancora salvata» la chiave precedente anche quando non si era potuto
  verificarlo.

Eseguito sul commit congelato b63f72d prima della correzione (LAVORI/AUDIT/giro59/ROSSO_SU_b63f72d.txt)."""

import pytest

keyring = pytest.importorskip("keyring")
from keyring.backend import KeyringBackend  # noqa: E402
from keyring.backends import null  # noqa: E402

from tutorprova.ai import chiavi  # noqa: E402


class _InChiaro(KeyringBackend):
    """Simula un backend che salva le chiavi in un file in chiaro (come PlaintextKeyring di keyrings.alt)."""
    priority = 1

    def __init__(self):
        super().__init__()
        self.dati = {}

    def set_password(self, s, u, p):
        self.dati[(s, u)] = p

    def get_password(self, s, u):
        return self.dati.get((s, u))

    def delete_password(self, s, u):
        self.dati.pop((s, u), None)


class _CheButta(_InChiaro):
    """Accetta il salvataggio senza errori ma non conserva nulla."""

    def set_password(self, s, u, p):
        pass


@pytest.fixture
def backend(monkeypatch):
    originale = keyring.get_keyring()
    chiavi._SESSIONE.clear()

    def usa(b):
        keyring.set_keyring(b)
        return b
    yield usa
    keyring.set_keyring(originale)
    chiavi._SESSIONE.clear()


# ---------------------------------------------------------------- G59-01

def test_g59_01_backend_non_di_sistema_non_riceve_la_chiave(backend):
    b = backend(_InChiaro())
    esito = chiavi.imposta_chiave("openai", "sk-prova-1234567890")
    assert esito["persistente"] is False
    assert b.dati == {}, "la chiave è finita in un backend non sicuro"
    assert "non è uno di quelli sicuri" in esito["avviso"]
    assert chiavi.leggi_chiave("openai") == "sk-prova-1234567890"     # vale per la sessione


def test_g59_01_backend_nullo_non_ammesso(backend):
    backend(null.Keyring())
    esito = chiavi.imposta_chiave("openai", "sk-prova-1234567890")
    assert esito["persistente"] is False


def test_g59_01_backend_di_sistema_riconosciuti():
    """Protettivo: i portachiavi di sistema sono ammessi, gli altri no."""
    for modulo in chiavi.MODULI_PORTACHIAVI_SICURI:
        finto = type("Keyring", (), {"__module__": modulo})()
        assert chiavi._backend_sicuro(finto), modulo
    for modulo in ("keyrings.alt.file", "keyring.backends.null", "keyring.backends.fail", "tests.qualcosa"):
        assert not chiavi._backend_sicuro(type("Keyring", (), {"__module__": modulo})()), modulo


def test_g59_01_catena_ammessa_solo_se_tutti_i_componenti_lo_sono():
    from keyring.backends.chainer import ChainerBackend
    sicuro = type("Keyring", (), {"__module__": "keyring.backends.Windows"})()
    insicuro = _InChiaro()

    class Catena(ChainerBackend):
        def __init__(self, figli):
            self._figli = figli

        @property
        def backends(self):
            return self._figli

    assert chiavi._backend_sicuro(Catena([sicuro]))
    assert not chiavi._backend_sicuro(Catena([sicuro, insicuro]))
    assert not chiavi._backend_sicuro(Catena([]))


# ---------------------------------------------------------------- G59-02

def test_g59_02_salvataggio_non_conservato_non_e_persistente(backend, monkeypatch):
    backend(_CheButta())
    monkeypatch.setattr(chiavi, "_backend_sicuro", lambda b: True)   # anche un backend «sicuro» può non conservare
    esito = chiavi.imposta_chiave("openai", "sk-prova-1234567890")
    assert esito["persistente"] is False
    assert chiavi.leggi_chiave("openai") == "sk-prova-1234567890"     # resta almeno per la sessione


# ---------------------------------------------------------------- G59-03

class _NonVerificabile:
    def set_password(self, *a):
        raise RuntimeError("portachiavi bloccato")

    def get_password(self, *a):
        raise RuntimeError("lettura non riuscita")

    def delete_password(self, *a):
        raise RuntimeError("non cancellabile")


def test_g59_03_precedente_non_verificabile_non_dichiarata_rimasta(monkeypatch):
    monkeypatch.setattr(chiavi, "_kr", lambda: _NonVerificabile())
    chiavi._SESSIONE.clear()
    try:
        esito = chiavi.imposta_chiave("openai", "sk-prova-1234567890")
        assert not esito.get("precedente_rimasta")
        assert esito.get("precedente_incerta") is True
        assert "ancora salvata" not in esito["avviso"] and "non è stato possibile verificare" in esito["avviso"]
    finally:
        chiavi._SESSIONE.clear()
