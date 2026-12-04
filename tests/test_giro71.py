"""Regressioni dell'audit giro 71 (correzione senza altri giri, decisione del committente delle 18:27).

- G71-01 (Bassa): una cartella al posto del file delle impostazioni era spiegata come «file bloccato».
- G71-02 (Bassa): un file in una cartella più a monte del percorso dei dati era attribuito alla cartella finale.
- G71-03 (Media): il caricamento di un documento poteva dare un OSError grezzo (cartella temporanea, disco pieno).

Eseguito sul commit congelato 03ae03c prima della correzione (LAVORI/AUDIT/giro71/ROSSO_SU_03ae03c.txt)."""

import errno
from pathlib import Path

import pytest

from tutorprova import config, documenti
from tutorprova.dominio import ErroreDominio


def test_g71_01_cartella_al_posto_del_file_delle_impostazioni(_dati_isolati, monkeypatch):
    monkeypatch.setattr(config.time, "sleep", lambda s: None)
    config.percorso_impostazioni().mkdir(parents=True)
    with pytest.raises(ErroreDominio) as e:
        config.scrivi_impostazioni({"ai_attiva": False})
    assert "c'è una cartella" in str(e.value) and "bloccato" not in str(e.value)


def test_g71_02_file_piu_a_monte_del_percorso(tmp_path, monkeypatch):
    (tmp_path / "ostacolo").write_text("file", encoding="utf-8")
    monkeypatch.setenv("TUTORPROVA_DATI", str(tmp_path / "ostacolo" / "sotto" / "dati"))
    with pytest.raises(ErroreDominio) as e:
        config.cartella_dati()
    # G71-02, CI Windows: il messaggio nomina l'elemento che è un file, su ogni sistema
    assert "«" + str(tmp_path / "ostacolo") + "» del percorso è un file" in str(e.value)


def test_g71_02_file_al_posto_di_documenti_resta_spiegato(_dati_isolati):
    """Protettivo: il caso del giro 69 resta spiegato come prima."""
    _dati_isolati.mkdir(parents=True, exist_ok=True)
    (_dati_isolati / "documenti").write_text("file", encoding="utf-8")
    with pytest.raises(ErroreDominio) as e:
        config.cartella_dati()
    assert "al posto della sottocartella «documenti» c'è un file" in str(e.value)


def test_g71_03_disco_pieno_nel_file_provvisorio(archivio, monkeypatch):
    originale = Path.write_bytes

    def rifiuta(self, *a, **k):
        if "tutorprova_" in str(self.parent):
            raise OSError(errno.ENOSPC, "No space left on device")
        return originale(self, *a, **k)
    monkeypatch.setattr(Path, "write_bytes", rifiuta)
    with pytest.raises(ErroreDominio) as e:
        documenti.carica_da_bytes(archivio, "tutor", "p-inesistente", "altro", "nota.txt", b"testo")
    assert "il disco è pieno" in str(e.value) and "Nessun documento è stato aggiunto" in str(e.value)


def test_g71_03_cartella_temporanea_non_creabile(archivio, monkeypatch):
    def rifiuta(*a, **k):
        raise OSError(errno.EACCES, "Permission denied")
    monkeypatch.setattr(documenti.tempfile, "TemporaryDirectory", rifiuta)
    with pytest.raises(ErroreDominio) as e:
        documenti.carica_da_bytes(archivio, "tutor", "p-inesistente", "altro", "nota.txt", b"testo")
    assert "cartella temporanea" in str(e.value)


# ---------------------------------------------------------------- G71-03, stessa forma (§4.2, trovato dall'autore)
# Le esportazioni in Excel e in calendario usano anch'esse una cartella temporanea: un errore lì (disco pieno) era
# un «errore imprevisto». Sul commit congelato 03ae03c la risposta era 500.

from tests.test_api import _avvia, _nuova_app  # noqa: E402


@pytest.mark.parametrize("formato", ["xlsx", "ics"])
def test_g71_03_esportazione_con_cartella_temporanea_non_creabile(tmp_path, cartella_dati, monkeypatch, formato):
    app, a = _nuova_app(tmp_path, "x")
    try:
        c = app.test_client()
        pid = _avvia(c, "tutor")
        from tutorprova import rotte

        def rifiuta(*args, **kw):
            raise OSError(errno.ENOSPC, "No space left on device")
        monkeypatch.setattr(rotte.tempfile, "TemporaryDirectory", rifiuta)
        r = c.get(f"/api/percorsi/{pid}/esporta/{formato}")
        assert r.status_code == 503
        assert "il disco è pieno" in r.get_json()["errore"]
    finally:
        a.chiudi()



def test_g71_02_file_al_posto_della_cartella_dei_dati(tmp_path, monkeypatch):
    """G71-02, CI Windows: un file al posto della cartella dei dati stessa."""
    (tmp_path / "dati").write_text("file", encoding="utf-8")
    monkeypatch.setenv("TUTORPROVA_DATI", str(tmp_path / "dati"))
    with pytest.raises(ErroreDominio) as e:
        config.cartella_dati()
    assert "al posto della cartella c'è un file" in str(e.value)


def test_g71_02_come_su_windows_eexist_per_un_file_nel_percorso(tmp_path, monkeypatch):
    """G71-02, CI Windows: lì un file più a monte dà EEXIST, non ENOTDIR. Si simula quel codice d'errore."""
    (tmp_path / "ostacolo").write_text("file", encoding="utf-8")
    monkeypatch.setenv("TUTORPROVA_DATI", str(tmp_path / "ostacolo" / "sotto" / "dati"))

    def come_windows(self, *a, **k):
        raise FileExistsError(errno.EEXIST, "Cannot create a file when that file already exists")
    monkeypatch.setattr(Path, "mkdir", come_windows)
    with pytest.raises(ErroreDominio) as e:
        config.cartella_dati()
    assert "«" + str(tmp_path / "ostacolo") + "» del percorso è un file" in str(e.value)
