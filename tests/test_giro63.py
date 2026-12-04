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
