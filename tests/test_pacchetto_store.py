"""D-116 (prova di fattibilità MSIX, 8/12/2026): nel pacchetto del Microsoft Store la cartella dei dati ha un nome suo
(niente dati divisi con la versione normale) e il programma mostra il percorso reale, che nel pacchetto è la cartella
privata sotto %LOCALAPPDATA%\\Packages. Fuori da Windows e fuori dal pacchetto nulla cambia."""
from pathlib import Path

import pytest

from tutorprova import APP_SLUG, config, dominio

FAMIGLIA = "MassimoMengozzi.TutorProva_rn425wgyff5kw"


@pytest.fixture
def windows(monkeypatch, tmp_path):
    monkeypatch.delenv("TUTORPROVA_DATI", raising=False)
    monkeypatch.setattr(config.sys, "platform", "win32")
    monkeypatch.setenv("APPDATA", str(tmp_path / "Roaming"))
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path / "Local"))
    return tmp_path


def test_nel_pacchetto_la_cartella_ha_un_nome_suo(windows, monkeypatch):
    monkeypatch.setattr(config, "pacchetto_windows", lambda: FAMIGLIA)
    p = config.cartella_dati()
    assert p == windows / "Roaming" / (APP_SLUG + "Store")
    assert p.name != APP_SLUG     # mai la cartella della versione normale: niente dati divisi


def test_fuori_dal_pacchetto_la_cartella_resta_quella_normale(windows, monkeypatch):
    monkeypatch.setattr(config, "pacchetto_windows", lambda: None)
    assert config.cartella_dati() == windows / "Roaming" / APP_SLUG
    assert config.percorso_reale(windows / "Roaming" / APP_SLUG) == windows / "Roaming" / APP_SLUG


def test_percorso_reale_nel_pacchetto(windows, monkeypatch):
    monkeypatch.setattr(config, "pacchetto_windows", lambda: FAMIGLIA)
    virtuale = windows / "Roaming" / "TutorProvaStore"
    assert config.percorso_reale(virtuale) == (windows / "Local" / "Packages" / FAMIGLIA / "LocalCache" / "Roaming"
                                               / "TutorProvaStore")
    fuori = windows / "altrove" / "dati"                  # una cartella --dati fuori da AppData non è reindirizzata
    assert config.percorso_reale(fuori) == fuori


def test_il_messaggio_d_errore_cita_il_percorso_reale(windows, monkeypatch):
    monkeypatch.setattr(config, "pacchetto_windows", lambda: FAMIGLIA)
    virtuale = windows / "Roaming" / "TutorProvaStore"
    virtuale.mkdir(parents=True)
    (virtuale / "documenti").write_text("")               # K5 nel pacchetto (M9)
    with pytest.raises(dominio.ErroreDominio) as e:
        config.cartella_dati()
    assert str(windows / "Local" / "Packages" / FAMIGLIA) in str(e.value)
    assert "al posto della sottocartella «documenti» c'è un file" in str(e.value)


def test_pacchetto_windows_fuori_da_windows_e_none(monkeypatch):
    monkeypatch.setattr(config.sys, "platform", "linux")
    assert config.pacchetto_windows() is None


def test_lo_stato_espone_la_cartella_dei_dati(tmp_path, cartella_dati):
    from test_api import _nuova_app
    app, a = _nuova_app(tmp_path)
    try:
        s = app.test_client().get("/api/stato").get_json()
        assert Path(s["cartella_dati"]) == config.cartella_dati() == Path(cartella_dati)
    finally:
        a.chiudi()
