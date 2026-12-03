"""Regressioni dell'audit giro 57.

- G57-01: il caso inverso di G56-01. SQLite può annullare da solo l'intera transazione (database pieno, errore di I/O,
  interruzione) mentre il programma la crede ancora aperta: le istruzioni successive dell'operazione andavano in
  autocommit e restavano salvate, anche se l'operazione falliva.
- G57-02: il messaggio di recupero dell'archivio non arrivava all'utente: le rotte lo mostravano come «errore
  imprevisto» e lo scambio lo attribuiva al file ricevuto.

Eseguito sul commit congelato 39cab23 prima della correzione (LAVORI/AUDIT/giro57/ROSSO_SU_39cab23.txt)."""

import sqlite3

import pytest

from tutorprova import db as moddb
from tutorprova import scambio
from tutorprova.db import Archivio


def _pieno(a):
    """Il database non può più crescere: un inserimento grande provoca SQLITE_FULL, che annulla tutta la transazione."""
    n = a._con.execute("PRAGMA page_count").fetchone()[0]
    a._con.execute(f"PRAGMA max_page_count={n + 1}")


def _libero(a):
    a._con.execute("PRAGMA max_page_count=1073741823")


GRANDE = "x" * 200_000


@pytest.fixture
def arch(tmp_path):
    percorso = tmp_path / "a.sqlite3"
    a = Archivio(percorso)
    a._con.execute("CREATE TABLE prova(x)")
    yield a, percorso
    a.chiudi()


def _salvate(percorso):
    c = sqlite3.connect(percorso)
    try:
        return [r[0] for r in c.execute("SELECT x FROM prova WHERE length(x) < 100")]
    finally:
        c.close()


# ---------------------------------------------------------------- G57-01

def test_g57_01_dopo_l_annullamento_di_sqlite_nessuna_scrittura_in_autocommit(arch):
    a, percorso = arch
    _pieno(a)
    with pytest.raises(sqlite3.DatabaseError):
        with a.transazione():
            a.esegui("INSERT INTO prova VALUES ('1')")
            try:
                with a.transazione():
                    a.esegui("INSERT INTO prova VALUES (?)", (GRANDE,))   # SQLITE_FULL: SQLite annulla tutto
            except sqlite3.OperationalError:
                pass                                                    # l'operazione esterna prosegue
            a.esegui("INSERT INTO prova VALUES ('2')")                  # non deve finire in autocommit
    _libero(a)
    assert _salvate(percorso) == []
    assert not a._con.in_transaction


def test_g57_01_l_operazione_esterna_non_risulta_riuscita(arch):
    """Se dopo l'annullamento di SQLite l'operazione esterna non scrive più, non deve comunque risultare riuscita."""
    a, percorso = arch
    _pieno(a)
    with pytest.raises(moddb.ErroreArchivio) as e:
        with a.transazione():
            a.esegui("INSERT INTO prova VALUES ('1')")
            try:
                with a.transazione():
                    a.esegui("INSERT INTO prova VALUES (?)", (GRANDE,))
            except sqlite3.OperationalError:
                pass
    assert "non è stato salvato nulla" in e.value.messaggio
    _libero(a)
    assert _salvate(percorso) == []


def test_g57_01_nessuna_transazione_interna_dopo_l_annullamento(arch):
    """Un SAVEPOINT dopo l'annullamento aprirebbe in SQLite una transazione nuova, scollegata da quella del programma."""
    a, percorso = arch
    _pieno(a)
    with pytest.raises(sqlite3.DatabaseError):
        with a.transazione():
            try:
                with a.transazione():
                    a.esegui("INSERT INTO prova VALUES (?)", (GRANDE,))
            except sqlite3.OperationalError:
                pass
            with a.transazione():                                       # deve essere rifiutata
                a.esegui("INSERT INTO prova VALUES ('3')")
    _libero(a)
    assert _salvate(percorso) == []


def test_g57_01_dopo_il_guasto_si_salva_di_nuovo(arch):
    """Protettivo: liberato lo spazio, le operazioni successive si salvano normalmente."""
    a, percorso = arch
    _pieno(a)
    with pytest.raises(sqlite3.DatabaseError):
        with a.transazione():
            a.esegui("INSERT INTO prova VALUES (?)", (GRANDE,))
    _libero(a)
    with a.transazione():
        a.esegui("INSERT INTO prova VALUES ('4')")
    assert _salvate(percorso) == ["4"] and not a._con.in_transaction


# ---------------------------------------------------------------- G57-02

def test_g57_02_le_rotte_mostrano_il_messaggio_dell_archivio(tmp_path, cartella_dati, monkeypatch):
    from tutorprova.server import create_app
    a = Archivio(tmp_path / "r.sqlite3")
    try:
        c = create_app(a).test_client()

        def guasto(self, *x, **k):
            raise moddb.ErroreArchivio(moddb.MESSAGGIO_ORFANA)

        monkeypatch.setattr(Archivio, "riga", guasto)
        r = c.get("/api/stato")
        assert r.status_code == 503
        assert "chiudi e riapri il programma" in r.get_json()["errore"]
        assert "imprevisto" not in r.get_json()["errore"]
    finally:
        monkeypatch.undo()
        a.chiudi()


def test_g57_02_lo_scambio_non_attribuisce_al_file_un_errore_dell_archivio(arch, monkeypatch):
    a, percorso = arch

    def guasto(*x, **k):
        raise moddb.ErroreArchivio(moddb.MESSAGGIO_PERSA)

    monkeypatch.setattr(scambio, "_applica_dati", guasto)
    monkeypatch.setattr(scambio.dominio, "valida_integrita", lambda a: [])
    with pytest.raises(moddb.ErroreArchivio) as e:
        scambio._applica_atomico(a, "p", "tutor", "neoassunto", {})
    assert "file di scambio" not in e.value.messaggio
    assert e.value.messaggio == moddb.MESSAGGIO_PERSA     # il messaggio di recupero originale, non uno generico


def test_g57_01_errore_originale_della_parte_interna(arch):
    """Dopo l'annullamento di SQLite, all'uscita della parte interna non si tenta ROLLBACK TO né RELEASE (non c'è più
    nulla): si propaga l'errore vero (database pieno), non un «no such savepoint» che lo nasconderebbe."""
    a, percorso = arch
    _pieno(a)
    visto = []
    with pytest.raises(sqlite3.DatabaseError):
        with a.transazione():
            try:
                with a.transazione():
                    a.esegui("INSERT INTO prova VALUES (?)", (GRANDE,))
            except sqlite3.Error as e:
                visto.append(str(e))
    _libero(a)
    assert len(visto) == 1 and "full" in visto[0], visto


def test_g57_01_parte_interna_che_ha_intercettato_l_errore(arch):
    """La parte interna intercetta da sola l'errore ed esce normalmente: all'uscita SQLite non ha più la transazione,
    quindi l'operazione è dichiarata annullata dal database, con il messaggio che lo spiega."""
    a, percorso = arch
    _pieno(a)
    with pytest.raises(moddb.ErroreArchivio) as e:
        with a.transazione():
            with a.transazione():
                try:
                    a.esegui("INSERT INTO prova VALUES (?)", (GRANDE,))
                except sqlite3.OperationalError:
                    pass
    assert e.value.messaggio == moddb.MESSAGGIO_PERSA
    _libero(a)
    assert _salvate(percorso) == []
