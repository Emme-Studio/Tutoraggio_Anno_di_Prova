"""Regressioni dell'audit giro 69 (decisione del committente del 4/12, 14:16: correggere i tre rilievi).

- G69-01 (Media): una chiave salvata con caratteri non ammessi risultava «utilizzabile» (poi rifiutata dal servizio),
  e con una chiave di sessione si diceva che quella salvata «tornerà attiva» anche se inutilizzabile.
- G69-02 (Media): un errore nel preparare la cartella dei dati usciva come eccezione grezza.
- G69-03 (Bassa): l'avviso privacy diceva che Ollama è «un servizio esterno su internet» (test dell'interfaccia in
  test_ui.py).

Eseguito sul commit congelato 7d79d8c prima della correzione (LAVORI/AUDIT/giro69/ROSSO_SU_7d79d8c.txt)."""

import pytest

keyring = pytest.importorskip("keyring")
from keyring.backend import KeyringBackend  # noqa: E402

from tutorprova import config  # noqa: E402
from tutorprova.ai import chiavi  # noqa: E402
from tutorprova.db import Archivio  # noqa: E402
from tutorprova.dominio import ErroreDominio  # noqa: E402
from tutorprova.server import create_app  # noqa: E402

H = {"X-TutorProva": "1"}   # come in test_api.py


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


def test_g69_01_chiave_con_caratteri_non_ammessi_non_e_utilizzabile(portachiavi_attivo):
    portachiavi_attivo(_Sistema("sk-prova con spazio"))
    stato = chiavi.stato_chiave("openai")
    assert stato["presente"] is False and stato["stato_portachiavi"] == "presente"
    assert stato["salvata_utilizzabile"] is False


def test_g69_01_api_dice_se_la_voce_salvata_e_utilizzabile(tmp_path, portachiavi_attivo):
    portachiavi_attivo(_Sistema("sk-prova con spazio"))
    chiavi._SESSIONE["openai"] = "sk-di-sessione-1234567890"
    a = Archivio(tmp_path / "a.sqlite3")
    try:
        dati = create_app(a).test_client().get("/api/chiavi").get_json()
    finally:
        a.chiudi()
    assert dati["solo_sessione"]["openai"] is True and dati["stato_portachiavi"]["openai"] == "presente"
    assert dati["salvata_utilizzabile"]["openai"] is False


def test_g69_01_chiave_valida_resta_utilizzabile(portachiavi_attivo):
    """Protettivo."""
    portachiavi_attivo(_Sistema("sk-prova-valida-1234567890"))
    stato = chiavi.stato_chiave("openai")
    assert stato["presente"] is True and stato["salvata_utilizzabile"] is True


def test_g69_02_cartella_documenti_sostituita_da_un_file_e_errore_che_spiega(_dati_isolati):
    _dati_isolati.mkdir(parents=True, exist_ok=True)
    (_dati_isolati / "documenti").write_text("non sono una cartella", encoding="utf-8")
    with pytest.raises(ErroreDominio) as e:
        config.scrivi_impostazioni({"ai_attiva": False})
    assert "«documenti»" in str(e.value) and "c'è un file" in str(e.value)


def test_g69_02_cartella_regolare_invariata(_dati_isolati):
    """Protettivo."""
    assert config.scrivi_impostazioni({"ai_attiva": False})["ai_attiva"] is False
    assert (_dati_isolati / "documenti").is_dir()


# ---------------------------------------------------------------- G69-02, trovato dall'autore (§4.2)
# Con la correzione, `cartella_dati` solleva ErroreDominio invece di OSError: il registro e il file del blocco, che
# prima intercettavano solo OSError, non devono far fallire l'avvio né nascondere il messaggio d'errore.

from tutorprova import avvio  # noqa: E402


def _cartella_rotta(d):
    d.mkdir(parents=True, exist_ok=True)
    (d / "documenti").write_text("non sono una cartella", encoding="utf-8")


def test_g69_02_registro_con_cartella_rotta_non_solleva(_dati_isolati):
    _cartella_rotta(_dati_isolati)
    assert avvio.scrivi_registro("prova") is False
    assert avvio.leggi_blocco() is None


def test_g69_02_avvio_con_cartella_rotta_mostra_il_motivo(_dati_isolati, monkeypatch):
    _cartella_rotta(_dati_isolati)
    mostrati = []
    monkeypatch.setattr(avvio, "mostra_errore", mostrati.append)
    assert avvio.principale(["--senza-browser"]) == 1
    assert len(mostrati) == 1 and "«documenti»" in mostrati[0]
    assert "Non è stato possibile scrivere i dettagli" in mostrati[0]


# ---------------------------------------------------------------- G70-01 (audit giro 70)
# La spiegazione dell'errore di preparazione della cartella segue la causa (prima citava sempre «file» o «permessi»).
# Sul commit congelato 6eb703c il disco pieno era spiegato come file o permessi (LAVORI/AUDIT/giro70/ROSSO_SU_6eb703c.txt).

import errno  # noqa: E402
from pathlib import Path  # noqa: E402


@pytest.mark.parametrize("codice, attesa", [(errno.ENOSPC, "il disco è pieno"),
                                            (errno.EACCES, "mancano i permessi"),
                                            (errno.EIO, "il sistema ha risposto")],
                         ids=["disco_pieno", "permessi", "altra_causa"])
def test_g70_01_spiegazione_secondo_la_causa(_dati_isolati, monkeypatch, codice, attesa):
    def rifiuta(self, *a, **k):
        raise OSError(codice, "simulato")
    monkeypatch.setattr(Path, "mkdir", rifiuta)
    with pytest.raises(ErroreDominio) as e:
        config.cartella_dati()
    assert attesa in str(e.value)
    assert "c'è un file" not in str(e.value)
