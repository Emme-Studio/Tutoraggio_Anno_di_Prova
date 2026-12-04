"""Regressioni dell'audit giro 68.

- G68-01 (Alta, condizionata): lo stato del portachiavi era letto sull'aggregato: con una voce vuota nel primo
  componente e una chiave nel secondo risultava «assente» (interfaccia: «Nessuna chiave salvata», niente «Elimina la
  chiave»). Il test dell'interfaccia è in test_ui.py.
- G68-02 (Media): un errore nella scrittura del file temporaneo delle impostazioni usciva come eccezione grezza.
- G68-03 (Media) e G68-04 (Bassa): due righe del collaudo di livello C (Gemini gratuito; provenienza delle attività
  fuori anno).

Eseguito sul commit congelato 713d0b5 prima della correzione (LAVORI/AUDIT/giro68/ROSSO_SU_713d0b5.txt)."""

from pathlib import Path

import pytest

keyring = pytest.importorskip("keyring")
from keyring.backend import KeyringBackend  # noqa: E402
from keyring.backends.chainer import ChainerBackend  # noqa: E402

from tutorprova import config  # noqa: E402
from tutorprova.ai import chiavi  # noqa: E402
from tutorprova.dominio import ErroreDominio  # noqa: E402

RADICE = Path(__file__).resolve().parent.parent


class _Sistema(KeyringBackend):
    priority = 1

    def __init__(self, valore=None):
        super().__init__()
        self.valore = valore

    def get_password(self, s, u):
        return self.valore

    def set_password(self, s, u, p):
        self.valore = p

    def delete_password(self, s, u):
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


def test_g68_01_voce_vuota_nel_primo_non_nasconde_la_chiave_salvata(portachiavi_attivo):
    portachiavi_attivo(_Catena([_Sistema(""), _Sistema("sk-nel-secondo")]))
    stato = chiavi.stato_chiave("openai")
    assert stato["stato_portachiavi"] == "presente"
    assert stato["presente"] is False          # il programma userebbe la voce vuota: nessuna chiave utilizzabile


def test_g68_01_chiave_utilizzabile_resta_presente(portachiavi_attivo):
    """Protettivo."""
    portachiavi_attivo(_Catena([_Sistema("sk-nel-primo"), _Sistema()]))
    assert chiavi.stato_chiave("openai") == {"presente": True, "solo_sessione": False, "stato_portachiavi": "presente",
                                             "salvata_utilizzabile": True}  # G69-01: campo aggiunto al giro 69


def test_g68_01_nessuna_voce_resta_assente(portachiavi_attivo):
    """Protettivo."""
    portachiavi_attivo(_Catena([_Sistema(), _Sistema()]))
    assert chiavi.stato_chiave("openai")["stato_portachiavi"] == "assente"


def test_g68_02_scrittura_del_temporaneo_fallita_e_errore_che_spiega(monkeypatch):
    originale = Path.write_text

    def rifiuta(self, *a, **k):
        if self.name.endswith(".tmp"):
            raise PermissionError("cartella non scrivibile")
        return originale(self, *a, **k)
    monkeypatch.setattr(Path, "write_text", rifiuta)
    with pytest.raises(ErroreDominio) as e:
        config.scrivi_impostazioni({"ai_attiva": False})
    assert "non è scrivibile" in str(e.value)


def test_g68_02_cancellazione_del_temporaneo_fallita_non_cambia_l_esito(monkeypatch):
    """G68-02, stessa forma: la cancellazione del temporaneo nel `finally` non deve trasformare un salvataggio riuscito
    in un'eccezione grezza (sul commit congelato usciva il PermissionError)."""
    def rifiuta(self, *a, **k):
        raise PermissionError("non cancellabile")
    monkeypatch.setattr(Path, "unlink", rifiuta)
    assert config.scrivi_impostazioni({"ai_attiva": False})["ai_attiva"] is False


def test_g68_03_04_collaudo_coerente_con_la_guida_e_con_il_codice():
    righe = (RADICE / "docs" / "COLLAUDO_LIVELLO_C.md").read_text(encoding="utf-8").splitlines()
    g4 = next(r for r in righe if r.startswith("| G4 |"))
    assert "Gemini gratuito" not in g4 and "fatturazione attiva" in g4
    h33 = next(r for r in righe if r.startswith("| H33 |"))
    assert "solo dallo scambio" not in h33 and "cambio d'anno" in h33


def test_g68_autore_ogni_test_parte_con_il_portachiavi_neutro():
    """Trovato dall'autore (rimediazione del giro 68): il portachiavi attivo all'inizio di un test è quello neutro
    di conftest, mai uno finto rimasto da un altro modulo né quello reale del sistema."""
    assert type(keyring.get_keyring()).__module__ == "keyring.backends.fail"
    assert chiavi._kr() is None
