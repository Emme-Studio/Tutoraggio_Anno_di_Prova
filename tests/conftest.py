import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


@pytest.fixture(autouse=True)
def _dati_isolati(tmp_path, monkeypatch):
    """Ogni test ha la propria cartella dei dati (impostazioni, documenti, archivio predefinito).

    Trovato dall'autore durante la rimediazione del giro 52: prima solo i test con la fixture `cartella_dati` erano
    isolati; gli altri scrivevano le impostazioni nella cartella reale dell'utente, dove restavano fra un test e
    l'altro e fra un'esecuzione e l'altra (un limite di 5 caratteri scritto da un test faceva fallire un test
    successivo)."""
    d = tmp_path / "dati"
    monkeypatch.setenv("TUTORPROVA_DATI", str(d))
    return d


@pytest.fixture(autouse=True)
def _portachiavi_neutro():
    """Ogni test parte con un portachiavi attivo noto e non sicuro (keyring.backends.fail): le chiavi restano nella
    sessione, finché il test non imposta un portachiavi suo.

    Trovato dall'autore durante la rimediazione del giro 68: il portachiavi predefinito dipendeva da quali portachiavi
    finti dei test erano già stati importati (keyring registra ogni sottoclasse di KeyringBackend). Eseguendo solo
    alcuni file, un portachiavi finto «di sistema» diventava quello attivo e i test dell'interfaccia vedevano la chiave
    salvata; sui computer della CI con un portachiavi vero, il risultato dipendeva dalla composizione automatica
    della catena. In nessun caso un test deve scrivere nel portachiavi reale del sistema."""
    try:
        import keyring
        from keyring.backends import fail
    except Exception:  # noqa: BLE001
        yield
        return
    originale = keyring.get_keyring()
    keyring.set_keyring(fail.Keyring())
    yield
    keyring.set_keyring(originale)


@pytest.fixture
def cartella_dati(_dati_isolati):
    return _dati_isolati


@pytest.fixture
def archivio(tmp_path):
    from tutorprova.db import Archivio
    a = Archivio(tmp_path / "a.sqlite3")
    yield a
    a.chiudi()


def _nuovo(archivio, ruolo, presa="2026-09-01"):
    from tutorprova import dominio
    dominio.imposta_profilo(archivio, ruolo, "Prova " + ruolo)
    return dominio.crea_percorso(archivio, ruolo, {
        "anno_scolastico": "2026/27", "tipo_posto": "comune", "data_presa_servizio": presa,
        "nome_tutor": "T", "nome_neoassunto": "N"})


@pytest.fixture
def percorso_tutor(archivio):
    return _nuovo(archivio, "tutor")


@pytest.fixture
def percorso_neo(archivio):
    return _nuovo(archivio, "neoassunto")


def attivita_ricevuta(archivio, percorso_id, categoria, data, ore, registrata_da="neoassunto"):
    """Un'attività già presente nell'archivio senza passare dall'inserimento (come arriva dallo scambio o dal
    ripristino): v27 rifiuta solo i nuovi inserimenti fuori dall'anno scolastico (D-078)."""
    from tutorprova import dominio
    aid = dominio.nuovo_id()
    archivio.esegui("INSERT INTO attivita_oraria (id, percorso_id, categoria, data, ore, descrizione, registrata_da, "
                    "aggiornato_il) VALUES (?,?,?,?,?,?,?,?)",
                    (aid, percorso_id, categoria, data, ore, "", registrata_da, dominio.adesso()))
    return aid
