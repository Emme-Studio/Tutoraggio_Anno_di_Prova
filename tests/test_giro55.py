"""Regressioni dell'audit giro 55.

- G55-01 (Alta): se il COMMIT falliva, la transazione SQLite restava aperta; l'operazione successiva era presa per una
  transazione annidata (SAVEPOINT) e, pur riuscendo in apparenza, non veniva mai salvata.
- G55-02: se la costruzione dell'app o del server falliva dentro avvia_server, l'archivio già aperto non veniva chiuso.

Eseguito sul commit congelato 68456c6 prima della correzione: lì i test non protettivi fallivano per la ragione
descritta (LAVORI/AUDIT/giro55/ROSSO_SU_68456c6.txt)."""

import sqlite3

import pytest

from tutorprova import avvio, config
from tutorprova.db import Archivio


def _nega(con, istruzione):
    stato = {"attivo": True}

    def autorizza(azione, arg1, arg2, db, trigger):
        if stato["attivo"] and azione == sqlite3.SQLITE_TRANSACTION and arg1 == istruzione:
            return sqlite3.SQLITE_DENY
        return sqlite3.SQLITE_OK

    con.set_authorizer(autorizza)
    return stato


def _righe(percorso):
    c = sqlite3.connect(percorso)
    try:
        return c.execute("SELECT count(*) FROM prova").fetchone()[0]
    finally:
        c.close()


# ---------------------------------------------------------------- G55-01

def test_g55_01_commit_fallito_chiude_la_transazione(tmp_path):
    percorso = tmp_path / "a.sqlite3"
    a = Archivio(percorso)
    try:
        a._con.execute("CREATE TABLE prova(x)")
        stato = _nega(a._con, "COMMIT")
        with pytest.raises(sqlite3.DatabaseError):
            with a.transazione():
                a._con.execute("INSERT INTO prova VALUES (1)")
        assert not a._con.in_transaction, "la transazione è rimasta aperta dopo il COMMIT fallito"
        stato["attivo"] = False
        with a.transazione():                      # l'operazione successiva deve essere salvata davvero
            a._con.execute("INSERT INTO prova VALUES (2)")
        assert not a._con.in_transaction
        assert _righe(percorso) == 1               # solo la seconda: la prima è stata annullata
    finally:
        a.chiudi()


def test_g55_01_rollback_fallito_non_lascia_la_transazione_aperta(tmp_path):
    """Stessa forma: se il ROLLBACK di un'operazione fallita non riesce, si propaga l'errore dell'operazione (non quello
    del ROLLBACK) e la prossima operazione non viene scambiata per una transazione annidata: si salva davvero."""
    percorso = tmp_path / "a.sqlite3"
    a = Archivio(percorso)
    try:
        a._con.execute("CREATE TABLE prova(x)")
        stato = _nega(a._con, "ROLLBACK")
        with pytest.raises(ValueError):
            with a.transazione():
                a._con.execute("INSERT INTO prova VALUES (1)")
                raise ValueError("errore del dominio")
        stato["attivo"] = False
        with a.transazione():
            a._con.execute("INSERT INTO prova VALUES (2)")
        assert not a._con.in_transaction
        assert _righe(percorso) == 1
    finally:
        a.chiudi()


def test_g55_01_transazioni_annidate_invariate(tmp_path):
    """Protettivo: un errore in una transazione interna annulla solo la sua parte; quella esterna si salva."""
    percorso = tmp_path / "a.sqlite3"
    a = Archivio(percorso)
    try:
        a._con.execute("CREATE TABLE prova(x)")
        with a.transazione():
            a._con.execute("INSERT INTO prova VALUES (1)")
            with pytest.raises(ValueError):
                with a.transazione():
                    a._con.execute("INSERT INTO prova VALUES (2)")
                    raise ValueError("interna")
        assert not a._con.in_transaction and _righe(percorso) == 1
    finally:
        a.chiudi()


# ---------------------------------------------------------------- G55-02

@pytest.mark.parametrize("dove", ["create_app", "create_server"])
def test_g55_02_archivio_chiuso_se_la_costruzione_fallisce(dove, cartella_dati, monkeypatch):
    aperti = []
    originale = Archivio.__init__

    def registra(self, *a, **k):
        originale(self, *a, **k)
        aperti.append(self)

    monkeypatch.setattr(Archivio, "__init__", registra)
    if dove == "create_app":
        import tutorprova.server as server
        monkeypatch.setattr(server, "create_app", lambda *a, **k: (_ for _ in ()).throw(OSError("app fallita")))
    else:
        import waitress
        monkeypatch.setattr(waitress, "create_server", lambda *a, **k: (_ for _ in ()).throw(OSError("bind fallito")))
    with pytest.raises(OSError):
        avvio.avvia_server(None)
    assert len(aperti) == 1
    with pytest.raises(sqlite3.ProgrammingError):     # connessione chiusa
        aperti[0]._con.execute("SELECT 1")
    assert config.percorso_archivio().exists()


def test_g55_01_savepoint_non_annullabile_annulla_la_transazione_esterna(tmp_path):
    """Stessa forma, segnalata dal revisore per SAVEPOINT, ROLLBACK TO e RELEASE: se la parte interna fallita non si può
    annullare, la transazione esterna non deve salvarla con il COMMIT; si annulla tutta e lo si dice."""
    percorso = tmp_path / "a.sqlite3"
    a = Archivio(percorso)
    try:
        a._con.execute("CREATE TABLE prova(x)")
        stato = {"attivo": True}

        def autorizza(azione, arg1, arg2, db, trigger):
            if stato["attivo"] and azione == sqlite3.SQLITE_SAVEPOINT and arg1 == "ROLLBACK":
                return sqlite3.SQLITE_DENY
            return sqlite3.SQLITE_OK

        a._con.set_authorizer(autorizza)
        with pytest.raises(sqlite3.DatabaseError):
            with a.transazione():
                a._con.execute("INSERT INTO prova VALUES (1)")
                try:
                    with a.transazione():
                        a._con.execute("INSERT INTO prova VALUES (2)")
                        raise ValueError("interna")
                except ValueError:
                    pass                              # l'operazione esterna prosegue
        stato["attivo"] = False
        assert not a._con.in_transaction
        assert _righe(percorso) == 0                  # niente della transazione esterna è stato salvato
        with a.transazione():                         # e la successiva si salva normalmente
            a._con.execute("INSERT INTO prova VALUES (3)")
        assert _righe(percorso) == 1
    finally:
        a.chiudi()
