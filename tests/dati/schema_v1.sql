-- Schema dell'archivio, versione 1 (commit 405ffc7): usato solo dal test di migrazione.

CREATE TABLE IF NOT EXISTS meta (chiave TEXT PRIMARY KEY, valore TEXT NOT NULL);

CREATE TABLE IF NOT EXISTS profilo (
    id INTEGER PRIMARY KEY CHECK (id = 1),
    ruolo TEXT NOT NULL CHECK (ruolo IN ('tutor','neoassunto')),
    nome TEXT NOT NULL CHECK (length(trim(nome)) > 0),
    id_installazione TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS percorso (
    id TEXT PRIMARY KEY,
    anno_scolastico TEXT NOT NULL,
    scuola TEXT NOT NULL DEFAULT '',
    nome_tutor TEXT NOT NULL DEFAULT '',
    nome_neoassunto TEXT NOT NULL DEFAULT '',
    tipo_posto TEXT NOT NULL CHECK (tipo_posto IN ('comune','sostegno')),
    classe_concorso TEXT NOT NULL DEFAULT '',
    data_presa_servizio TEXT,
    percentuale_orario INTEGER NOT NULL DEFAULT 100 CHECK (percentuale_orario BETWEEN 1 AND 100),
    cartella_scambio TEXT,
    creato_da TEXT NOT NULL CHECK (creato_da IN ('tutor','neoassunto')),
    avvio_completato INTEGER NOT NULL DEFAULT 0,
    rev INTEGER NOT NULL DEFAULT 1,
    aggiornato_il TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS compito (
    id TEXT PRIMARY KEY,
    percorso_id TEXT NOT NULL REFERENCES percorso(id) ON DELETE CASCADE,
    codice_modello TEXT,
    fase TEXT NOT NULL,
    titolo TEXT NOT NULL CHECK (length(trim(titolo)) > 0),
    descrizione TEXT NOT NULL DEFAULT '',
    proprietario TEXT NOT NULL CHECK (proprietario IN ('tutor','neoassunto','entrambi','scuola')),
    scadenza TEXT,
    natura_scadenza TEXT NOT NULL CHECK (natura_scadenza IN ('documento','norma','stimata','utente','nessuna')),
    fonte TEXT NOT NULL CHECK (length(trim(fonte)) > 0),
    origine TEXT NOT NULL CHECK (origine IN ('modello_nazionale','utente','ai_approvato')),
    creato_da TEXT NOT NULL CHECK (creato_da IN ('tutor','neoassunto')),
    stato_tutor TEXT NOT NULL DEFAULT 'da_fare',
    stato_neoassunto TEXT NOT NULL DEFAULT 'da_fare',
    consegna_a TEXT NOT NULL DEFAULT '',
    note TEXT NOT NULL DEFAULT '',
    documento_tipo TEXT,
    ore REAL,
    ordine INTEGER NOT NULL DEFAULT 0,
    eliminato INTEGER NOT NULL DEFAULT 0,
    rev_definizione INTEGER NOT NULL DEFAULT 1,
    rev_stato_tutor INTEGER NOT NULL DEFAULT 0,
    rev_stato_neoassunto INTEGER NOT NULL DEFAULT 0,
    aggiornato_il TEXT NOT NULL,
    CHECK ((scadenza IS NULL AND natura_scadenza = 'nessuna') OR (scadenza IS NOT NULL AND natura_scadenza <> 'nessuna'))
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
    giorni_servizio INTEGER NOT NULL CHECK (giorni_servizio BETWEEN 0 AND 31),
    giorni_didattici INTEGER NOT NULL CHECK (giorni_didattici >= 0 AND giorni_didattici <= giorni_servizio),
    rev INTEGER NOT NULL DEFAULT 1,
    aggiornato_il TEXT NOT NULL,
    UNIQUE (percorso_id, mese)
);

CREATE TABLE IF NOT EXISTS documento (
    id TEXT PRIMARY KEY,
    percorso_id TEXT NOT NULL REFERENCES percorso(id) ON DELETE CASCADE,
    tipo TEXT NOT NULL,
    nome_originale TEXT NOT NULL,
    sha256 TEXT NOT NULL,
    byte INTEGER NOT NULL,
    pagine INTEGER,
    file_interno TEXT NOT NULL,
    caricato_il TEXT NOT NULL,
    caricato_da TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS testo_pagina (
    documento_id TEXT NOT NULL REFERENCES documento(id) ON DELETE CASCADE,
    pagina INTEGER NOT NULL,
    testo TEXT NOT NULL,
    PRIMARY KEY (documento_id, pagina)
);

CREATE TABLE IF NOT EXISTS checklist (
    percorso_id TEXT NOT NULL REFERENCES percorso(id) ON DELETE CASCADE,
    tipo TEXT NOT NULL,
    esito TEXT NOT NULL CHECK (esito IN ('caricato','non_disponibile','non_pertinente')),
    nota TEXT NOT NULL DEFAULT '',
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
