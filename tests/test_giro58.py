"""Regressioni dell'audit giro 58: non comunicare come accertato uno stato che il programma non ha potuto garantire.

- G58-01: un errore del database stesso (pieno, non scrivibile) durante lo scambio era attribuito al file ricevuto.
- G58-02: se il portachiavi non accettava la nuova chiave API, quella precedente restava salvata e tornava attiva al
  riavvio, mentre il messaggio diceva che la chiave andava reinserita.
- G58-03: il programma diceva «dettagli scritti nel registro» anche quando la scrittura del registro era fallita.

Eseguito sul commit congelato 0cf3767 prima della correzione (LAVORI/AUDIT/giro58/ROSSO_SU_0cf3767.txt)."""

import sqlite3

import pytest

from tutorprova import avvio, scambio
from tutorprova.ai import chiavi
from tutorprova.db import Archivio
from tutorprova.dominio import ErroreDominio


# ---------------------------------------------------------------- G58-01

@pytest.fixture
def archivio_vuoto(tmp_path):
    a = Archivio(tmp_path / "a.sqlite3")
    yield a
    a.chiudi()


def _scambio_con(errore, monkeypatch, a):
    def applica(*x, **k):
        raise errore

    monkeypatch.setattr(scambio, "_applica_dati", applica)
    monkeypatch.setattr(scambio.dominio, "valida_integrita", lambda a: [])
    return lambda: scambio._applica_atomico(a, "p", "tutor", "neoassunto", {})


@pytest.mark.parametrize("errore", [sqlite3.OperationalError("database or disk is full"),
                                    sqlite3.OperationalError("attempt to write a readonly database"),
                                    sqlite3.DatabaseError("disk I/O error")], ids=["pieno", "sola-lettura", "io"])
def test_g58_01_errore_del_database_non_attribuito_al_file(errore, archivio_vuoto, monkeypatch):
    esegui = _scambio_con(errore, monkeypatch, archivio_vuoto)
    with pytest.raises(sqlite3.DatabaseError) as e:
        esegui()
    messaggio = getattr(e.value, "messaggio", str(e.value))
    assert "file di scambio" not in messaggio
    assert "archivio" in messaggio and "spazio su disco" in messaggio


def test_g58_01_dati_del_file_non_validi_restano_attribuiti_al_file(archivio_vuoto, monkeypatch):
    """Protettivo: un vincolo violato dai dati ricevuti resta un problema del file."""
    esegui = _scambio_con(sqlite3.IntegrityError("CHECK constraint failed"), monkeypatch, archivio_vuoto)
    with pytest.raises(ErroreDominio, match="file di scambio"):
        esegui()


# ---------------------------------------------------------------- G58-02

class _Portachiavi:
    def __init__(self, vecchia, cancellabile=True):
        self.dati = {("tutorprova", "openai"): vecchia} if vecchia else {}
        self.cancellabile = cancellabile

    def set_password(self, app, servizio, chiave):
        raise RuntimeError("portachiavi bloccato")

    def get_password(self, app, servizio):
        return self.dati.get((app, servizio))

    def delete_password(self, app, servizio):
        if not self.cancellabile:
            raise RuntimeError("non cancellabile")
        self.dati.pop((app, servizio), None)


@pytest.fixture
def portachiavi(monkeypatch):
    def installa(kr):
        monkeypatch.setattr(chiavi, "_kr", lambda: kr)
        monkeypatch.setattr(chiavi, "APP_SLUG", "tutorprova")
        chiavi._SESSIONE.clear()
        return kr
    yield installa
    chiavi._SESSIONE.clear()


def test_g58_02_la_chiave_precedente_non_torna_al_riavvio(portachiavi):
    kr = portachiavi(_Portachiavi("sk-vecchia-1234567890"))
    esito = chiavi.imposta_chiave("openai", "sk-nuova-1234567890")
    assert esito["persistente"] is False
    assert chiavi.leggi_chiave("openai") == "sk-nuova-1234567890"
    chiavi._SESSIONE.clear()                                   # riavvio: la memoria della sessione si perde
    assert chiavi.leggi_chiave("openai") is None, "al riavvio è tornata la chiave precedente"
    assert kr.get_password("tutorprova", "openai") is None


def test_g58_02_se_la_precedente_non_si_toglie_lo_si_dice(portachiavi):
    portachiavi(_Portachiavi("sk-vecchia-1234567890", cancellabile=False))
    esito = chiavi.imposta_chiave("openai", "sk-nuova-1234567890")
    assert esito["persistente"] is False and esito.get("precedente_rimasta") is True
    assert "precedente" in esito["avviso"] and "prossimo avvio" in esito["avviso"]


def test_g58_02_senza_chiave_precedente_messaggio_di_sempre(portachiavi):
    """Protettivo: senza una chiave precedente l'avviso resta quello della sola sessione."""
    portachiavi(_Portachiavi(None))
    esito = chiavi.imposta_chiave("openai", "sk-nuova-1234567890")
    assert esito["persistente"] is False and not esito.get("precedente_rimasta")
    assert "reinserita al prossimo avvio" in esito["avviso"]


# ---------------------------------------------------------------- G58-03

def test_g58_03_scrivi_registro_dice_se_ha_scritto(cartella_dati, monkeypatch, tmp_path):
    assert avvio.scrivi_registro("prova") is True
    cartella = tmp_path / "non_un_file"
    cartella.mkdir()
    monkeypatch.setattr(avvio, "percorso_registro", lambda: cartella)   # aprire una cartella in scrittura fallisce
    assert avvio.scrivi_registro("prova") is False


def test_g58_03_la_rotta_non_dichiara_un_registro_non_scritto(tmp_path, cartella_dati, monkeypatch):
    from tutorprova import dominio
    from tutorprova.server import create_app
    a = Archivio(tmp_path / "r.sqlite3")
    try:
        c = create_app(a).test_client()
        monkeypatch.setattr(dominio, "leggi_profilo", lambda a: (_ for _ in ()).throw(RuntimeError("imprevisto")))
        monkeypatch.setattr(avvio, "scrivi_registro", lambda riga: False)
        r = c.get("/api/stato")
        assert r.status_code == 500
        assert "sono stati scritti" not in r.get_json()["errore"]
        assert "Non è stato possibile scrivere" in r.get_json()["errore"]
    finally:
        monkeypatch.undo()
        a.chiudi()


def test_g58_03_l_avvio_non_dichiara_un_registro_non_scritto(cartella_dati, monkeypatch):
    messaggi = []
    monkeypatch.setattr(avvio, "_esegui", lambda args: (_ for _ in ()).throw(RuntimeError("guasto")))
    monkeypatch.setattr(avvio, "scrivi_registro", lambda riga: False)
    monkeypatch.setattr(avvio, "mostra_errore", messaggi.append)
    assert avvio.principale(["--dati", str(cartella_dati)]) == 1
    assert len(messaggi) == 1 and "Dettagli in" not in messaggi[0] and "Non è stato possibile" in messaggi[0]


def test_g58_03_registro_scritto_si_dice(cartella_dati, monkeypatch):
    """Protettivo: con il registro scritto il messaggio lo indica."""
    messaggi = []
    monkeypatch.setattr(avvio, "_esegui", lambda args: (_ for _ in ()).throw(RuntimeError("guasto")))
    monkeypatch.setattr(avvio, "mostra_errore", messaggi.append)
    assert avvio.principale(["--dati", str(cartella_dati)]) == 1
    assert "Dettagli in registro.log" in messaggi[0]


def test_g58_01_ripristino_lascia_passare_l_errore_dell_archivio(tmp_path, monkeypatch):
    """Stessa forma, nel ripristino del backup: l'errore dell'archivio arriva con il suo messaggio di recupero."""
    from tutorprova import db as moddb
    from tutorprova import esporta
    sorgente = Archivio(tmp_path / "s.sqlite3")
    dati = esporta.backup_json(sorgente)
    sorgente.chiudi()
    a = Archivio(tmp_path / "d.sqlite3")
    try:
        monkeypatch.setattr(esporta.dominio, "valida_integrita",
                            lambda a: (_ for _ in ()).throw(moddb.ErroreArchivio(moddb.MESSAGGIO_PERSA)))
        with pytest.raises(moddb.ErroreArchivio):
            esporta.ripristina_json(a, dati)
    finally:
        a.chiudi()
