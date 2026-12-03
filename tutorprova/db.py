"""Archivio SQLite: schema e accesso di basso livello."""

from __future__ import annotations

import sqlite3
import threading
from pathlib import Path

from . import modello_nazionale as _mn

SCHEMA_VERSIONE = 3


class ErroreArchivio(sqlite3.DatabaseError):
    """G57-02 (audit giro 57): errore controllato dell'archivio, con un messaggio per l'utente. Le rotte lo mostrano
    così com'è (non come «errore imprevisto») e lo scambio non lo attribuisce al file ricevuto."""

    def __init__(self, messaggio: str, codice: int = 503):
        super().__init__(messaggio)
        self.messaggio = messaggio
        self.codice = codice


MESSAGGIO_ORFANA = ("L'archivio ha un'operazione non conclusa che non si è potuta annullare: chiudi e riapri il "
                    "programma. Nessun dato non salvato viene mostrato.")
MESSAGGIO_PERSA = ("Il database ha annullato l'operazione (per esempio per disco pieno o file non scrivibile): non è "
                   "stato salvato nulla. Controlla lo spazio su disco e riprova.")
MESSAGGIO_ANNULLATA = ("Operazione annullata: una sua parte non riuscita non si è potuta annullare da sola, quindi non "
                       "è stato salvato nulla. Riprova.")


def _in(valori) -> str:
    return "(" + ",".join(f"'{v}'" for v in valori) + ")"


_STATI = _in(("da_fare", "in_corso", "fatto", "non_applicabile"))
_FASI = _in(_mn.FASI)
_TIPI_DOC = _in(_mn.TIPI_DOCUMENTO)
_TIPI_OBBLIGATORI = _in(k for k, v in _mn.TIPI_DOCUMENTO.items() if v["obbligatorio"])

# R08 (audit giro 1): i valori ammessi sono vincoli del database, così valgono per ogni canale d'ingresso
# (interfaccia, assistente AI, file di scambio, ripristino del backup), non solo per le funzioni di dominio.
SCHEMA = """
CREATE TABLE IF NOT EXISTS meta (chiave TEXT PRIMARY KEY, valore TEXT NOT NULL);

CREATE TABLE IF NOT EXISTS profilo (
    id INTEGER PRIMARY KEY CHECK (id = 1),
    ruolo TEXT NOT NULL CHECK (ruolo IN ('tutor','neoassunto')),
    nome TEXT NOT NULL CHECK (length(trim(nome)) > 0),
    id_installazione TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS percorso (
    id TEXT PRIMARY KEY,
    anno_scolastico TEXT NOT NULL CHECK (anno_scolastico GLOB '[0-9][0-9][0-9][0-9]/[0-9][0-9]'
        AND (CAST(substr(anno_scolastico, 1, 4) AS INTEGER) + 1) % 100 = CAST(substr(anno_scolastico, 6, 2) AS INTEGER)),
    scuola TEXT NOT NULL DEFAULT '',
    nome_tutor TEXT NOT NULL DEFAULT '',
    nome_neoassunto TEXT NOT NULL DEFAULT '',
    tipo_posto TEXT NOT NULL CHECK (tipo_posto IN ('comune','sostegno')),
    classe_concorso TEXT NOT NULL DEFAULT '',
    data_presa_servizio TEXT,
    percentuale_orario INTEGER NOT NULL DEFAULT 100 CHECK (typeof(percentuale_orario) = 'integer'
        AND percentuale_orario BETWEEN 1 AND 100),
    cartella_scambio TEXT,
    creato_da TEXT NOT NULL CHECK (creato_da IN ('tutor','neoassunto')),
    avvio_completato INTEGER NOT NULL DEFAULT 0 CHECK (avvio_completato IN (0, 1)),
    motivazione_deroga TEXT NOT NULL DEFAULT '',
    rev INTEGER NOT NULL DEFAULT 1,
    aggiornato_il TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS compito (
    id TEXT PRIMARY KEY,
    percorso_id TEXT NOT NULL REFERENCES percorso(id) ON DELETE CASCADE,
    codice_modello TEXT,
    fase TEXT NOT NULL CHECK (fase IN """ + _FASI + """),
    titolo TEXT NOT NULL CHECK (length(trim(titolo)) > 0),
    descrizione TEXT NOT NULL DEFAULT '',
    proprietario TEXT NOT NULL CHECK (proprietario IN ('tutor','neoassunto','entrambi','scuola')),
    scadenza TEXT,
    natura_scadenza TEXT NOT NULL CHECK (natura_scadenza IN ('documento','norma','stimata','utente','nessuna')),
    fonte TEXT NOT NULL CHECK (length(trim(fonte)) > 0),
    origine TEXT NOT NULL CHECK (origine IN ('modello_nazionale','utente','ai_approvato')),
    creato_da TEXT NOT NULL CHECK (creato_da IN ('tutor','neoassunto')),
    stato_tutor TEXT NOT NULL DEFAULT 'da_fare' CHECK (stato_tutor IN """ + _STATI + """),
    stato_neoassunto TEXT NOT NULL DEFAULT 'da_fare' CHECK (stato_neoassunto IN """ + _STATI + """),
    consegna_a TEXT NOT NULL DEFAULT '',
    note TEXT NOT NULL DEFAULT '',
    documento_tipo TEXT CHECK (documento_tipo IS NULL OR documento_tipo IN """ + _TIPI_DOC + """),
    ore REAL CHECK (ore IS NULL OR ore >= 0),
    ordine INTEGER NOT NULL DEFAULT 0,
    eliminato INTEGER NOT NULL DEFAULT 0,
    rev_definizione INTEGER NOT NULL DEFAULT 1,
    rev_stato_tutor INTEGER NOT NULL DEFAULT 0,
    rev_stato_neoassunto INTEGER NOT NULL DEFAULT 0,
    -- D-035 (G4-07): revisione della definizione sotto cui ciascun ruolo ha impostato il proprio stato
    rifdef_stato_tutor INTEGER NOT NULL DEFAULT 0 CHECK (rifdef_stato_tutor >= 0),
    rifdef_stato_neoassunto INTEGER NOT NULL DEFAULT 0 CHECK (rifdef_stato_neoassunto >= 0),
    aggiornato_il TEXT NOT NULL,
    CHECK ((scadenza IS NULL AND natura_scadenza = 'nessuna') OR (scadenza IS NOT NULL AND natura_scadenza <> 'nessuna'))
);

-- D-035 (G4-07): proprietario del compito a partire da una revisione della definizione (si scrive solo quando
-- cambia; il proprietario valido alla revisione X è quello della riga con la revisione più alta <= X)
CREATE TABLE IF NOT EXISTS storia_proprietario (
    compito_id TEXT NOT NULL REFERENCES compito(id) ON DELETE CASCADE,
    rev_definizione INTEGER NOT NULL CHECK (typeof(rev_definizione) = 'integer' AND rev_definizione >= 1),
    proprietario TEXT NOT NULL CHECK (proprietario IN ('tutor','neoassunto','entrambi','scuola')),
    PRIMARY KEY (compito_id, rev_definizione)
);

CREATE TABLE IF NOT EXISTS attivita_oraria (
    id TEXT PRIMARY KEY,
    percorso_id TEXT NOT NULL REFERENCES percorso(id) ON DELETE CASCADE,
    categoria TEXT NOT NULL CHECK (categoria IN ('incontri','laboratori','peer_to_peer','online')),
    data TEXT NOT NULL,
    ore REAL NOT NULL CHECK (ore > 0 AND ore <= 12),
    descrizione TEXT NOT NULL DEFAULT '',
    registrata_da TEXT NOT NULL CHECK (registrata_da IN ('tutor','neoassunto')),
    rev INTEGER NOT NULL DEFAULT 1,
    eliminata INTEGER NOT NULL DEFAULT 0,
    aggiornato_il TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS giorni_servizio (
    id TEXT PRIMARY KEY,
    percorso_id TEXT NOT NULL REFERENCES percorso(id) ON DELETE CASCADE,
    mese TEXT NOT NULL,
    giorni_servizio INTEGER NOT NULL CHECK (typeof(giorni_servizio) = 'integer' AND giorni_servizio BETWEEN 0 AND 31),
    giorni_didattici INTEGER NOT NULL CHECK (typeof(giorni_didattici) = 'integer'
        AND giorni_didattici >= 0 AND giorni_didattici <= giorni_servizio),
    eliminato INTEGER NOT NULL DEFAULT 0 CHECK (eliminato IN (0, 1)),  -- D-030: un mese eliminato si propaga
    rev INTEGER NOT NULL DEFAULT 1,
    aggiornato_il TEXT NOT NULL,
    UNIQUE (percorso_id, mese)
);

CREATE TABLE IF NOT EXISTS documento (
    id TEXT PRIMARY KEY,
    percorso_id TEXT NOT NULL REFERENCES percorso(id) ON DELETE CASCADE,
    tipo TEXT NOT NULL CHECK (tipo IN """ + _TIPI_DOC + """),
    nome_originale TEXT NOT NULL,
    sha256 TEXT NOT NULL,
    byte INTEGER NOT NULL,
    pagine INTEGER,
    file_interno TEXT NOT NULL CHECK (file_interno LIKE 'documenti/%' AND instr(file_interno, '..') = 0),
    caricato_il TEXT NOT NULL,
    caricato_da TEXT NOT NULL,
    avvisi TEXT NOT NULL DEFAULT '[]'  -- G21-02 (schema 3): avvisi dell'estrazione, elenco JSON di testi
);

CREATE TABLE IF NOT EXISTS testo_pagina (
    documento_id TEXT NOT NULL REFERENCES documento(id) ON DELETE CASCADE,
    pagina INTEGER NOT NULL,
    testo TEXT NOT NULL,
    PRIMARY KEY (documento_id, pagina)
);

CREATE TABLE IF NOT EXISTS checklist (
    percorso_id TEXT NOT NULL REFERENCES percorso(id) ON DELETE CASCADE,
    tipo TEXT NOT NULL CHECK (tipo IN """ + _TIPI_DOC + """),
    esito TEXT NOT NULL CHECK (esito IN ('caricato','non_disponibile','non_pertinente')),
    nota TEXT NOT NULL DEFAULT '',
    -- G2-02 (audit giro 2): le regole della checklist valgono anche per i dati ripristinati
    CHECK (esito <> 'non_disponibile' OR length(trim(nota)) > 0),
    CHECK (esito <> 'non_pertinente' OR tipo NOT IN """ + _TIPI_OBBLIGATORI + """ OR length(trim(nota)) > 0),
    PRIMARY KEY (percorso_id, tipo)
);

CREATE TABLE IF NOT EXISTS punto_aperto (
    id TEXT PRIMARY KEY,
    percorso_id TEXT NOT NULL REFERENCES percorso(id) ON DELETE CASCADE,
    domanda TEXT NOT NULL CHECK (length(trim(domanda)) > 0),
    cosa_dicono_documenti TEXT NOT NULL DEFAULT '',
    a_chi_chiedere TEXT NOT NULL DEFAULT '',
    risposta TEXT NOT NULL DEFAULT '',
    stato TEXT NOT NULL DEFAULT 'aperto' CHECK (stato IN ('aperto','chiuso')),
    creato_da TEXT NOT NULL CHECK (creato_da IN ('tutor','neoassunto')),
    rev INTEGER NOT NULL DEFAULT 1,
    aggiornato_il TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS proposta_ai (
    id TEXT PRIMARY KEY,
    percorso_id TEXT NOT NULL REFERENCES percorso(id) ON DELETE CASCADE,
    subagente TEXT NOT NULL,
    tipo TEXT NOT NULL CHECK (tipo IN ('nuovo_compito','punto_aperto','risposta')),
    contenuto TEXT NOT NULL,
    citazione TEXT,
    verifica_citazione TEXT NOT NULL CHECK (verifica_citazione IN ('trovata','non_trovata','assente')),
    stato TEXT NOT NULL DEFAULT 'in_attesa' CHECK (stato IN ('in_attesa','approvata','rifiutata')),
    creata_il TEXT NOT NULL,
    decisa_il TEXT
);
"""


class Archivio:
    """Connessione serializzata all'archivio. Un solo processo per volta (blocco in main)."""

    def __init__(self, percorso: Path | str):
        self.percorso = str(percorso)
        self._lock = threading.RLock()
        # G6-01 (audit giro 6): serializza la pubblicazione del file di scambio (istantanea + scrittura), senza
        # tenere bloccato l'archivio durante la scrittura su disco
        self._lock_pubblicazione = threading.Lock()
        self._con = sqlite3.connect(self.percorso, check_same_thread=False, isolation_level=None)
        self._con.row_factory = sqlite3.Row
        self._con.execute("PRAGMA foreign_keys = ON")
        self._con.execute("PRAGMA journal_mode = WAL")
        with self._lock:
            esistente = self._con.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name='meta'").fetchone()
            versione = None
            if esistente:
                r = self._con.execute("SELECT valore FROM meta WHERE chiave='schema_versione'").fetchone()
                versione = int(r[0]) if r else None
            if versione is not None and versione > SCHEMA_VERSIONE:
                raise RuntimeError(f"L'archivio è di una versione più recente del programma (schema {versione}): "
                                   "aggiorna il programma.")
            if versione is not None and versione < SCHEMA_VERSIONE:
                self._migra(versione)
            self._con.executescript(SCHEMA)
            self._con.execute(
                "INSERT OR IGNORE INTO meta (chiave, valore) VALUES ('schema_versione', ?)",
                (str(SCHEMA_VERSIONE),),
            )

    def _migra(self, da: int) -> None:
        """Migrazioni in avanti. 1 -> 2: colonna motivazione_deroga e vincoli CHECK (R08), che in SQLite
        richiedono di ricostruire le tabelle copiando i dati. Una riga che viola i nuovi vincoli fa fallire
        la migrazione senza modificare nulla (transazione)."""
        c = self._con
        if da == 1:
            c.execute("PRAGMA foreign_keys = OFF")
            try:
                c.execute("BEGIN IMMEDIATE")
                # Procedura raccomandata da SQLite (https://www.sqlite.org/lang_altertable.html, "Making Other
                # Kinds Of Table Schema Changes"): tabella nuova, copia, eliminazione della vecchia, rinomina
                # della nuova. Rinominare la vecchia sposterebbe i riferimenti delle altre tabelle verso di lei.
                for t in ("percorso", "compito", "giorni_servizio", "documento", "checklist"):
                    istruzione = next(i for i in SCHEMA.split(";") if f"CREATE TABLE IF NOT EXISTS {t} (" in i)
                    c.execute(istruzione.replace(f"CREATE TABLE IF NOT EXISTS {t} (", f"CREATE TABLE {t}_nuova ("))
                    cols = [r[1] for r in c.execute(f"PRAGMA table_info({t})")]
                    elenco = ", ".join(cols)
                    c.execute(f"INSERT INTO {t}_nuova ({elenco}) SELECT {elenco} FROM {t}")
                    c.execute(f"DROP TABLE {t}")  # i dati sono già copiati in {t}_nuova, nella stessa transazione
                    c.execute(f"ALTER TABLE {t}_nuova RENAME TO {t}")
                # D-035: storia dei proprietari e origine degli stati per i compiti esistenti
                c.execute("""CREATE TABLE IF NOT EXISTS storia_proprietario (
                    compito_id TEXT NOT NULL REFERENCES compito(id) ON DELETE CASCADE,
                    rev_definizione INTEGER NOT NULL CHECK (typeof(rev_definizione) = 'integer' AND rev_definizione >= 1),
                    proprietario TEXT NOT NULL CHECK (proprietario IN ('tutor','neoassunto','entrambi','scuola')),
                    PRIMARY KEY (compito_id, rev_definizione))""")
                c.execute("INSERT INTO storia_proprietario (compito_id, rev_definizione, proprietario) "
                          "SELECT id, 1, proprietario FROM compito")
                c.execute("UPDATE compito SET rifdef_stato_tutor = CASE WHEN rev_stato_tutor > 0 THEN 1 ELSE 0 END, "
                          "rifdef_stato_neoassunto = CASE WHEN rev_stato_neoassunto > 0 THEN 1 ELSE 0 END")
                c.execute("UPDATE meta SET valore = '2' WHERE chiave = 'schema_versione'")
                violazioni = c.execute("PRAGMA foreign_key_check").fetchall()
                if violazioni:
                    raise RuntimeError(f"Migrazione annullata: riferimenti non validi ({len(violazioni)}).")
                c.execute("COMMIT")
            except Exception:
                c.execute("ROLLBACK")
                raise
            finally:
                c.execute("PRAGMA foreign_keys = ON")
            da = 2
        if da == 2:
            # G21-02 (audit giro 21): 2 -> 3, avvisi dell'estrazione conservati con il documento. La ricostruzione
            # 1 -> 2 usa già lo schema attuale: la colonna si aggiunge solo se manca.
            c.execute("BEGIN IMMEDIATE")
            try:
                if "avvisi" not in [r[1] for r in c.execute("PRAGMA table_info(documento)")]:
                    c.execute("ALTER TABLE documento ADD COLUMN avvisi TEXT NOT NULL DEFAULT '[]'")
                c.execute("UPDATE meta SET valore = '3' WHERE chiave = 'schema_versione'")
                c.execute("COMMIT")
            except Exception:
                c.execute("ROLLBACK")
                raise

    def _senza_orfane(self) -> None:
        """Regola unica dello stato delle transazioni (G55-01, G56-01, G57-01), da chiamare con il lock preso prima di
        ogni istruzione: lo stato del programma (profondità delle sue transazioni) e quello di SQLite devono coincidere.
        - Fuori da una transazione del programma, una transazione aperta è orfana (resta da un COMMIT o un ROLLBACK
          fallito, il suo esito è già stato dichiarato fallito): si annulla; se non si riesce, l'operazione si rifiuta
          e non si mostrano mai dati non confermati.
        - Dentro una transazione del programma, se SQLite non ne ha più una l'ha annullata lui (database pieno, errore
          di I/O, interruzione): ogni istruzione successiva andrebbe in autocommit e resterebbe salvata, quindi si
          rifiuta e l'operazione è annullata."""
        profondita = getattr(self, "_profondita", 0)
        if profondita == 0 and self._con.in_transaction:
            try:
                self._con.execute("ROLLBACK")
            except sqlite3.Error:
                raise ErroreArchivio(MESSAGGIO_ORFANA) from None
        elif profondita > 0 and not self._con.in_transaction:
            self._da_annullare = True
            raise ErroreArchivio(MESSAGGIO_PERSA)

    def esegui(self, sql: str, parametri: tuple | dict = ()) -> sqlite3.Cursor:
        with self._lock:
            self._senza_orfane()
            return self._con.execute(sql, parametri)

    def righe(self, sql: str, parametri: tuple | dict = ()) -> list[dict]:
        with self._lock:
            self._senza_orfane()
            return [dict(r) for r in self._con.execute(sql, parametri).fetchall()]

    def riga(self, sql: str, parametri: tuple | dict = ()) -> dict | None:
        with self._lock:
            self._senza_orfane()
            r = self._con.execute(sql, parametri).fetchone()
            return dict(r) if r else None

    def transazione(self):
        return _Transazione(self)

    def esclusiva(self):
        """G4-02 (audit giro 4): blocco dell'archivio per un'operazione che, oltre al database, tocca file (sposta
        un documento in quarantena): nessun'altra transazione del programma si inserisce finché non è conclusa."""
        return self._lock

    def pubblicazione(self):
        """G6-01 (audit giro 6): blocco della pubblicazione del file di scambio. Due scritture non si sovrappongono:
        la seconda costruisce la sua istantanea solo dopo che la prima ha finito di scrivere, così nella cartella
        resta sempre l'istantanea più recente."""
        return self._lock_pubblicazione

    def chiudi(self) -> None:
        with self._lock:
            self._con.close()


class _Transazione:
    """Transazione rientrante: al primo livello BEGIN IMMEDIATE / COMMIT / ROLLBACK; ai livelli interni un
    SAVEPOINT, così una funzione di dominio transazionale si può chiamare dentro un'altra transazione
    (scambio, importazione, approvazione delle proposte) e un suo errore annulla solo la sua parte."""

    def __init__(self, archivio: Archivio):
        self.a = archivio
        self.nome = None

    def __enter__(self):
        a = self.a
        a._lock.acquire()
        try:
            # G55-01 (audit giro 55): l'annidamento si decide con la profondità delle transazioni del programma, non con
            # in_transaction. Prima di iniziare, la regola unica controlla che i due stati coincidano (G56-01, G57-01):
            # al primo livello annulla un'orfana, ai livelli interni rifiuta se SQLite ha già annullato tutto (un
            # SAVEPOINT in autocommit aprirebbe una transazione nuova, scollegata da quella del programma)
            profondita = getattr(a, "_profondita", 0)
            a._senza_orfane()
            if profondita > 0:
                nome = f"sp{getattr(a, '_livello', 0) + 1}"
                a._con.execute(f"SAVEPOINT {nome}")
                a._livello = getattr(a, "_livello", 0) + 1
                self.nome = nome
            else:
                a._con.execute("BEGIN IMMEDIATE")
                a._da_annullare = False
            a._profondita = profondita + 1
        except BaseException:
            a._lock.release()
            raise
        return a

    def __exit__(self, tipo, valore, tb):
        a = self.a
        try:
            if self.nome:
                try:
                    if not a._con.in_transaction:
                        # G57-01 (audit giro 57): SQLite ha già annullato tutta la transazione; niente ROLLBACK TO né
                        # RELEASE (non c'è più nulla); l'operazione esterna è annullata
                        a._da_annullare = True
                        if tipo is None:
                            raise ErroreArchivio(MESSAGGIO_PERSA)
                    else:
                        if tipo is not None:
                            try:
                                a._con.execute(f"ROLLBACK TO {self.nome}")
                            except sqlite3.Error:
                                # G55-01, stessa forma: la parte interna fallita non si è potuta annullare; la
                                # transazione esterna non la salverà (si annulla tutta all'uscita) e si propaga
                                # l'errore dell'operazione
                                a._da_annullare = True
                        try:
                            a._con.execute(f"RELEASE {self.nome}")
                        except sqlite3.Error:
                            # G56-02 (audit giro 56): RELEASE fallito: la parte interna è dichiarata fallita, quindi la
                            # transazione esterna non deve salvarla; si annulla tutta all'uscita
                            a._da_annullare = True
                            if tipo is None:
                                raise
                finally:
                    a._livello -= 1
            else:
                try:
                    if not a._con.in_transaction:
                        # G57-01: SQLite ha già annullato tutto: non c'è nulla da confermare; se l'operazione non ha
                        # già un suo errore, lo si dice
                        if tipo is None:
                            raise ErroreArchivio(MESSAGGIO_PERSA)
                    elif tipo is None and getattr(a, "_da_annullare", False):
                        a._con.execute("ROLLBACK")
                        raise ErroreArchivio(MESSAGGIO_ANNULLATA)
                    elif tipo is None:
                        a._con.execute("COMMIT")
                    else:
                        try:
                            a._con.execute("ROLLBACK")
                        except sqlite3.Error:
                            pass  # si propaga l'errore dell'operazione; la transazione si chiude qui sotto o dopo
                finally:
                    # G55-01: dopo un COMMIT o un ROLLBACK fallito la transazione non resta aperta per la prossima
                    # operazione; se nemmeno questo riesce, la annulla la prossima transazione esterna prima di iniziare
                    if a._con.in_transaction:
                        try:
                            a._con.execute("ROLLBACK")
                        except sqlite3.Error:
                            pass
        finally:
            a._profondita -= 1
            a._lock.release()
        return False
