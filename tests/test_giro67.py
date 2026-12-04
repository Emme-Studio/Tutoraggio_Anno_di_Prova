"""Regressioni dell'audit giro 67.

- G67-01 (Alta, condizionata): la verifica finale dell'eliminazione era sull'aggregato e booleana: con una voce vuota
  rimasta nel primo componente l'eliminazione risultava riuscita anche se una chiave restava nel secondo.
- G67-02 (Media): due prove del collaudo di livello C contraddicevano D-054/D-058 (C4) e D-078 (H33).

Eseguito sul commit congelato b98abfa prima della correzione (LAVORI/AUDIT/giro67/ROSSO_SU_b98abfa.txt)."""

from pathlib import Path

import pytest

keyring = pytest.importorskip("keyring")
from keyring.backend import KeyringBackend  # noqa: E402
from keyring.backends.chainer import ChainerBackend  # noqa: E402
from keyring.errors import PasswordDeleteError  # noqa: E402

from tutorprova.ai import chiavi  # noqa: E402
from tutorprova.dominio import ErroreDominio  # noqa: E402

RADICE = Path(__file__).resolve().parent.parent


class _Sistema(KeyringBackend):
    """Portachiavi semplice riconosciuto come di sistema; può rifiutarsi (in silenzio) di cancellare."""
    priority = 1

    def __init__(self, valore=None, cancella=True):
        super().__init__()
        self.valore, self.cancella = valore, cancella

    def get_password(self, s, u):
        return self.valore

    def set_password(self, s, u, p):
        self.valore = p

    def delete_password(self, s, u):
        if self.valore is None:
            raise PasswordDeleteError("No such password!")
        if self.cancella:
            self.valore = None


_Sistema.__module__ = "keyring.backends.SecretService"


class _Catena(ChainerBackend):
    def __init__(self, figli):
        self._figli = figli

    @property
    def backends(self):
        return self._figli


@pytest.fixture
def portachiavi_attivo():
    originale = keyring.get_keyring()
    chiavi._SESSIONE.clear()

    def usa(b):
        keyring.set_keyring(b)
        return b
    yield usa
    keyring.set_keyring(originale)
    chiavi._SESSIONE.clear()


def test_g67_01_voce_vuota_rimasta_non_nasconde_la_chiave_nel_secondo(portachiavi_attivo):
    portachiavi_attivo(_Catena([_Sistema("", cancella=False), _Sistema("sk-vecchia", cancella=False)]))
    with pytest.raises(ErroreDominio):
        chiavi.elimina_chiave("openai")


def test_g67_01_voce_vuota_rimasta_da_sola_non_e_eliminazione_riuscita(portachiavi_attivo):
    portachiavi_attivo(_Catena([_Sistema("", cancella=False), _Sistema()]))
    with pytest.raises(ErroreDominio):
        chiavi.elimina_chiave("openai")


def test_g67_01_eliminazione_effettiva_resta_riuscita(portachiavi_attivo):
    """Protettivo."""
    primo, secondo = _Sistema(""), _Sistema("sk-vecchia")
    portachiavi_attivo(_Catena([primo, secondo]))
    assert chiavi.elimina_chiave("openai") == ""
    assert primo.valore is None and secondo.valore is None


def test_g67_02_collaudo_coerente_con_d054_d058_d078():
    testo = (RADICE / "docs" / "COLLAUDO_LIVELLO_C.md").read_text(encoding="utf-8")
    c4 = next(r for r in testo.splitlines() if r.startswith("| C4 |"))
    assert "citazione verificata" not in c4.replace("nessuna citazione viene dichiarata verificata", "")
    h33 = next(r for r in testo.splitlines() if r.startswith("| H33 |"))
    assert "non si può più registrare a mano" in h33 and "ripristina un backup" in h33
