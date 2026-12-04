"""Regressioni dell'audit giro 63: eliminazione della chiave da un portachiavi composto (ChainerBackend).

- G63-01 (Alta, condizionata): `get_password` del portachiavi composto cerca in tutti i componenti, `delete_password`
  agisce solo sul primo. Con la chiave in un componente successivo l'eliminazione falliva sempre (503), e dopo un
  salvataggio fallito la chiave precedente non si toglieva.

Eseguito sul commit congelato 369d47b prima della correzione (LAVORI/AUDIT/giro63/ROSSO_SU_369d47b.txt)."""

import pytest

keyring = pytest.importorskip("keyring")
from keyring.backends.chainer import ChainerBackend  # noqa: E402
from keyring.errors import PasswordDeleteError  # noqa: E402

from tutorprova.ai import chiavi  # noqa: E402


class _Semplice:
    """Un portachiavi semplice con la semantica di keyring: cancellare una chiave assente è un errore."""

    def __init__(self, valore=None, rifiuta_scrittura=False, rifiuta_cancellazione=False):
        self.valore = valore
        self.rifiuta_scrittura = rifiuta_scrittura
        self.rifiuta_cancellazione = rifiuta_cancellazione

    def get_password(self, s, u):
        return self.valore

    def set_password(self, s, u, p):
        if self.rifiuta_scrittura:
            raise RuntimeError("scrittura rifiutata")
        self.valore = p

    def delete_password(self, s, u):
        if self.rifiuta_cancellazione:
            raise RuntimeError("cancellazione rifiutata")
        if self.valore is None:
            raise PasswordDeleteError("No such password!")
        self.valore = None


class _Catena(ChainerBackend):
    def __init__(self, figli):
        self._figli = figli

    @property
    def backends(self):
        return self._figli


@pytest.fixture(autouse=True)
def _sessione_pulita():
    chiavi._SESSIONE.clear()
    yield
    chiavi._SESSIONE.clear()


def test_g63_01_eliminazione_dal_secondo_componente(monkeypatch):
    primo, secondo = _Semplice(), _Semplice("sk-nel-secondo")
    catena = _Catena([primo, secondo])
    monkeypatch.setattr(chiavi, "_kr", lambda: catena)
    assert chiavi.elimina_chiave("openai") == ""
    assert secondo.valore is None and catena.get_password(chiavi.APP_SLUG, "openai") is None


def test_g63_01_eliminazione_da_entrambi_i_componenti(monkeypatch):
    primo, secondo = _Semplice("sk-nel-primo"), _Semplice("sk-nel-secondo")
    catena = _Catena([primo, secondo])
    monkeypatch.setattr(chiavi, "_kr", lambda: catena)
    assert chiavi.elimina_chiave("openai") == ""
    assert primo.valore is None and secondo.valore is None


def test_g63_01_salvataggio_fallito_toglie_la_precedente_dal_secondo_componente(monkeypatch):
    primo, secondo = _Semplice(rifiuta_scrittura=True), _Semplice("sk-vecchia")
    catena = _Catena([primo, secondo])
    monkeypatch.setattr(chiavi, "_kr", lambda: catena)
    esito = chiavi.imposta_chiave("openai", "sk-nuova-di-prova")
    assert esito["persistente"] is False
    assert not esito.get("precedente_rimasta") and not esito.get("precedente_incerta")
    assert secondo.valore is None


def test_g63_01_un_componente_che_rifiuta_non_ferma_gli_altri(monkeypatch):
    """Un componente rifiuta la cancellazione: gli altri si puliscono comunque, e l'esito è un errore (la chiave nel
    componente che rifiuta resta, e lo si dice)."""
    primo, secondo = _Semplice("sk-nel-primo", rifiuta_cancellazione=True), _Semplice("sk-nel-secondo")
    catena = _Catena([primo, secondo])
    monkeypatch.setattr(chiavi, "_kr", lambda: catena)
    with pytest.raises(chiavi.ErroreDominio):
        chiavi.elimina_chiave("openai")
    assert secondo.valore is None and primo.valore == "sk-nel-primo"


def test_g63_01_portachiavi_semplice_invariato(monkeypatch):
    """Protettivo: con un portachiavi semplice l'eliminazione resta com'era."""
    solo = _Semplice("sk-unica")
    monkeypatch.setattr(chiavi, "_kr", lambda: solo)
    assert chiavi.elimina_chiave("openai") == "" and solo.valore is None


# ---------------------------------------------------------------- G64-01 (audit giro 64)
# Gli stessi casi, ma dal percorso reale: nessuna sostituzione di `_kr`; il portachiavi attivo si imposta con
# keyring.set_keyring e il controllo `_backend_sicuro` è quello di produzione. Sul commit congelato 87697b7 la
# scomposizione non avveniva, perché `_kr()` restituiva il modulo keyring (LAVORI/AUDIT/giro64/ROSSO_SU_87697b7.txt).

from keyring.backend import KeyringBackend  # noqa: E402


class _SistemaFinto(KeyringBackend):
    """Un portachiavi semplice che `_backend_sicuro` riconosce come di sistema (modulo di keyring per Secret Service)."""
    priority = 1

    def __init__(self, valore=None, rifiuta_scrittura=False):
        super().__init__()
        self.valore = valore
        self.rifiuta_scrittura = rifiuta_scrittura

    def get_password(self, s, u):
        return self.valore

    def set_password(self, s, u, p):
        if self.rifiuta_scrittura:
            raise RuntimeError("scrittura rifiutata")
        self.valore = p

    def delete_password(self, s, u):
        if self.valore is None:
            raise PasswordDeleteError("No such password!")
        self.valore = None


_SistemaFinto.__module__ = "keyring.backends.SecretService"


@pytest.fixture
def portachiavi_attivo():
    originale = keyring.get_keyring()

    def usa(b):
        keyring.set_keyring(b)
        return b
    yield usa
    keyring.set_keyring(originale)


def test_g64_01_kr_restituisce_il_backend_verificato(portachiavi_attivo):
    catena = portachiavi_attivo(_Catena([_SistemaFinto(), _SistemaFinto("sk-x")]))
    assert chiavi._kr() is catena


def test_g64_01_eliminazione_dal_secondo_componente_nel_percorso_reale(portachiavi_attivo):
    primo, secondo = _SistemaFinto(), _SistemaFinto("sk-nel-secondo")
    portachiavi_attivo(_Catena([primo, secondo]))
    assert chiavi.elimina_chiave("openai") == ""
    assert secondo.valore is None and chiavi.stato_chiave("openai")["stato_portachiavi"] == "assente"


def test_g64_01_salvataggio_fallito_toglie_la_precedente_nel_percorso_reale(portachiavi_attivo):
    primo, secondo = _SistemaFinto(rifiuta_scrittura=True), _SistemaFinto("sk-vecchia")
    portachiavi_attivo(_Catena([primo, secondo]))
    esito = chiavi.imposta_chiave("openai", "sk-nuova-di-prova")
    assert esito["persistente"] is False and not esito.get("precedente_rimasta")
    assert secondo.valore is None


def test_g64_01_salvataggio_riuscito_nel_percorso_reale(portachiavi_attivo):
    """Protettivo: con il backend restituito al posto del modulo il salvataggio resta persistente."""
    primo, secondo = _SistemaFinto(), _SistemaFinto()
    portachiavi_attivo(_Catena([primo, secondo]))
    assert chiavi.imposta_chiave("openai", "sk-nuova-di-prova") == {"persistente": True, "avviso": ""}
    assert primo.valore == "sk-nuova-di-prova" and chiavi.leggi_chiave("openai") == "sk-nuova-di-prova"
