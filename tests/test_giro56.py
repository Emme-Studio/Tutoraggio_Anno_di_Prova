"""Regressioni dell'audit giro 56: la macchina a stati delle transazioni, un guasto per ciascun evento SQL.

- G56-01 (Alta): se dopo un COMMIT fallito falliva anche il ROLLBACK, la transazione orfana restava leggibile: il
  programma diceva che la scrittura era fallita e poi la mostrava (fino alla transazione successiva).
- G56-02 (Media): se RELEASE falliva dopo una parte interna riuscita, l'operazione interna risultava fallita ma il
  COMMIT esterno la salvava.

Il revisore chiede di verificare in modo sistematico tutti gli eventi (BEGIN, SAVEPOINT, COMMIT, ROLLBACK, ROLLBACK TO,
RELEASE) con la proprietà che ciascuno deve garantire: un test per evento, con il guasto iniettato dal meccanismo di
autorizzazione di SQLite, sul motore vero.

Eseguito sul commit congelato bdca96c prima della correzione (LAVORI/AUDIT/giro56/ROSSO_SU_bdca96c.txt)."""

import sqlite3

import pytest

from tutorprova import dominio
from tutorprova.db import Archivio


class _Guasto:
    """Nega le istruzioni indicate finché è attivo. azioni: insiemi (codice SQLite, primo argomento)."""

    def __init__(self, con, *azioni):
        self.azioni = set(azioni)
        self.attivo = True
        con.set_authorizer(self)

    def __call__(self, azione, arg1, arg2, db, trigger):
        if self.attivo and (azione, arg1) in self.azioni:
            return sqlite3.SQLITE_DENY
        return sqlite3.SQLITE_OK


T, S = sqlite3.SQLITE_TRANSACTION, sqlite3.SQLITE_SAVEPOINT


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
        return sorted(r[0] for r in c.execute("SELECT x FROM prova"))
    finally:
        c.close()


def _si_salva_ancora(a, percorso, valore=99):
    with a.transazione():
        a._con.execute("INSERT INTO prova VALUES (?)", (valore,))
    assert not a._con.in_transaction
    assert valore in _salvate(percorso)


# ---------------------------------------------------------------- un evento per volta

def test_g56_begin_fallito_nessuna_operazione_iniziata(arch):
    a, percorso = arch
    g = _Guasto(a._con, (T, "BEGIN"))
    with pytest.raises(sqlite3.DatabaseError):
        with a.transazione():
            a._con.execute("INSERT INTO prova VALUES (1)")
    g.attivo = False
    assert not a._con.in_transaction and _salvate(percorso) == []
    _si_salva_ancora(a, percorso)


def test_g56_savepoint_fallito_nessuna_operazione_interna_iniziata(arch):
    a, percorso = arch
    g = _Guasto(a._con, (S, "BEGIN"))
    with a.transazione():
        a._con.execute("INSERT INTO prova VALUES (1)")
        with pytest.raises(sqlite3.DatabaseError):
            with a.transazione():
                a._con.execute("INSERT INTO prova VALUES (2)")   # non deve essere eseguita
    g.attivo = False
    assert _salvate(percorso) == [1]
    _si_salva_ancora(a, percorso)


def test_g56_01_commit_e_rollback_falliti_nessuna_lettura_della_transazione_orfana(arch):
    a, percorso = arch
    g = _Guasto(a._con, (T, "COMMIT"), (T, "ROLLBACK"))
    with pytest.raises(sqlite3.DatabaseError):
        with a.transazione():
            a._con.execute("INSERT INTO prova VALUES (1)")
    with pytest.raises(sqlite3.DatabaseError):             # finché l'orfana non si annulla, nessuna lettura
        a.riga("SELECT count(*) AS n FROM prova")
    with pytest.raises(sqlite3.DatabaseError):
        a.righe("SELECT x FROM prova")
    with pytest.raises(sqlite3.DatabaseError):
        a.esegui("SELECT count(*) FROM prova")
    g.attivo = False
    assert a.riga("SELECT count(*) AS n FROM prova")["n"] == 0   # appena si può, l'orfana è annullata
    assert not a._con.in_transaction
    _si_salva_ancora(a, percorso)


def test_g56_01_profilo_fallito_non_si_legge(arch):
    """Il caso riprodotto dal revisore, con le funzioni del dominio: la scrittura del profilo fallisce e il profilo non
    deve comparire in lettura."""
    a, percorso = arch
    g = _Guasto(a._con, (T, "COMMIT"), (T, "ROLLBACK"))
    with pytest.raises(sqlite3.DatabaseError):
        dominio.imposta_profilo(a, "tutor", "Profilo fallito")
    with pytest.raises(sqlite3.DatabaseError):
        dominio.leggi_profilo(a)
    g.attivo = False
    assert dominio.leggi_profilo(a) is None


def test_g56_rollback_fallito_errore_dell_operazione_e_nessuna_lettura(arch):
    a, percorso = arch
    g = _Guasto(a._con, (T, "ROLLBACK"))
    with pytest.raises(ValueError):
        with a.transazione():
            a._con.execute("INSERT INTO prova VALUES (1)")
            raise ValueError("errore del dominio")
    with pytest.raises(sqlite3.DatabaseError):
        a.riga("SELECT count(*) AS n FROM prova")
    g.attivo = False
    assert a.riga("SELECT count(*) AS n FROM prova")["n"] == 0
    _si_salva_ancora(a, percorso)


def test_g56_rollback_to_fallito_transazione_esterna_annullata(arch):
    a, percorso = arch
    g = _Guasto(a._con, (S, "ROLLBACK"))
    with pytest.raises(sqlite3.DatabaseError):
        with a.transazione():
            a._con.execute("INSERT INTO prova VALUES (1)")
            try:
                with a.transazione():
                    a._con.execute("INSERT INTO prova VALUES (2)")
                    raise ValueError("interna")
            except ValueError:
                pass
    g.attivo = False
    assert _salvate(percorso) == []
    _si_salva_ancora(a, percorso)


def test_g56_02_release_fallito_parte_interna_mai_salvata(arch):
    a, percorso = arch
    g = _Guasto(a._con, (S, "RELEASE"))
    with pytest.raises(sqlite3.DatabaseError):
        with a.transazione():
            a._con.execute("INSERT INTO prova VALUES (1)")
            try:
                with a.transazione():
                    a._con.execute("INSERT INTO prova VALUES (2)")
            except sqlite3.DatabaseError:
                pass                                         # l'operazione esterna prosegue
    g.attivo = False
    assert 2 not in _salvate(percorso) and _salvate(percorso) == []
    _si_salva_ancora(a, percorso)


def test_g56_percorso_ordinario_invariato(arch):
    """Protettivo: senza guasti, scritture semplici e annidate si salvano come prima."""
    a, percorso = arch
    with a.transazione():
        a._con.execute("INSERT INTO prova VALUES (1)")
        with a.transazione():
            a._con.execute("INSERT INTO prova VALUES (2)")
    assert _salvate(percorso) == [1, 2] and not a._con.in_transaction
