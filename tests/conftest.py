import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


@pytest.fixture
def cartella_dati(tmp_path, monkeypatch):
    d = tmp_path / "dati"
    monkeypatch.setenv("TUTORPROVA_DATI", str(d))
    return d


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
