# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 1 |
| Data di questa consegna | 2026-11-30 |
| Commit esaminato | `405ffc7` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 148807 | `a7a116e5a9a7ca1bd40457de94c2ca5af176767f66c48ae31da71884f90e1d4c` | artefatto principale: 51 file |
| `CONTESTO.md` | (questo file) | vedi MANIFEST lato autore | contesto |

## 2-bis. Tabella di ancoraggio (estratta programmaticamente dall'archivio)

Unità = file. Prima dell'esame granulare verifica il tuo elenco contro questa tabella su almeno
cinque punti distribuiti (primo, ultimo, e i confini fra le cartelle `docs/`, `tests/`, `tutorprova/`);
se il tuo conteggio diverge, fermati e ricalcola.

| N. | File | Righe | SHA-256 (primi 16) |
|---|---|---|---|
| 1 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 2 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 3 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 4 | `tutorprova/ai/chiavi.py` | 73 | 5a56830a8aeb35dd |
| 5 | `tutorprova/ai/coordinatore.py` | 152 | 45cabbc1bc1b8de6 |
| 6 | `tutorprova/ai/ponte.py` | 64 | 51567ce5fd959c97 |
| 7 | `tutorprova/ai/proposte.py` | 189 | 06e6f23e9a415c33 |
| 8 | `tutorprova/ai/servizi.py` | 212 | 1337b0e18359e186 |
| 9 | `tutorprova/ai/subagenti.py` | 305 | c5ca6c164bb1f8eb |
| 10 | `tutorprova/avvio.py` | 298 | d75fa6d4ab37a3d9 |
| 11 | `tutorprova/config.py` | 92 | 02f849c2dbd0a6c7 |
| 12 | `tutorprova/db.py` | 202 | a5eedad137a97624 |
| 13 | `tutorprova/documenti.py` | 279 | 0be3568f363ee5e4 |
| 14 | `tutorprova/dominio.py` | 539 | 644f4428ce5c7efd |
| 15 | `tutorprova/esporta.py` | 196 | fe3727a912a8c27d |
| 16 | `tutorprova/modello_nazionale.py` | 119 | a604d22737d8b4da |
| 17 | `tutorprova/rotte.py` | 517 | 408eeb6d5627fd31 |
| 18 | `tutorprova/scambio.py` | 465 | 7e17ef7360e58e0f |
| 19 | `tutorprova/server.py` | 59 | 4ce22050d6cdcae8 |
| 20 | `tutorprova/static/app.js` | 883 | def7e7eac4e32e8c |
| 21 | `tutorprova/static/index.html` | 18 | 22f6d74032c00e96 |
| 22 | `tutorprova/static/stile.css` | 59 | 4be124f7300ff0ae |
| 23 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 24 | `tests/test_ai.py` | 720 | 3156068b7995e294 |
| 25 | `tests/test_api.py` | 490 | 7ef7354e6eec6543 |
| 26 | `tests/test_avvio.py` | 248 | d4441e8ade06cb74 |
| 27 | `tests/test_documenti.py` | 211 | fbf37af1c8a8797d |
| 28 | `tests/test_dominio.py` | 157 | 6cea140956ad0921 |
| 29 | `tests/test_esporta.py` | 200 | e120e164cc94389f |
| 30 | `tests/test_modello.py` | 33 | 94746a4283974ef2 |
| 31 | `tests/test_scambio.py` | 527 | fc5f7793d3546417 |
| 32 | `tests/test_ui.py` | 519 | 9cf1da0cc30165eb |
| 33 | `docs/COLLAUDO_LIVELLO_C.md` | 79 | c5983369343592dd |
| 34 | `docs/CONTRATTO_DATI.md` | 146 | 793f99764094f546 |
| 35 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | 16a85aa98b0d960e |
| 36 | `docs/DECISIONI.md` | 30 | 06c904df600162bb |
| 37 | `docs/STATO.md` | 55 | 852c22ee993d76bc |
| 38 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 39 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 40 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 41 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 42 | `.github/workflows/ci.yml` | 40 | be8b6452842cf0b5 |
| 43 | `strumenti/audit_contesto_modello.md` | 87 | 946b7c98930156b8 |
| 44 | `strumenti/audit_prompt_modello.md` | 46 | 0d385325acc9e74b |
| 45 | `strumenti/pacchetto_audit.py` | 99 | 5f79f039b316ad32 |
| 46 | `strumenti/prova_discriminazione.py` | 69 | 6c78ed50ec46f0d0 |
| 47 | `strumenti/prove_discriminazione.json` | 261 | 22df38de2f3d3d15 |
| 48 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 49 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 50 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 51 | `README.md` | 9 | 82953015c6a9891a |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 183 tests collected in 0.63s); la CI GitHub la esegue su Ubuntu, Windows e macOS
(`.github/workflows/ci.yml`) e compila gli eseguibili (`build.yml`).

**Limiti già dichiarati dall'autore (non ripresentarli come rilievi indipendenti; puoi contestarli se
ritieni la dichiarazione insufficiente):** servizi AI reali mai chiamati (solo server finti locali);
portachiavi reale provato solo in CI; nessun collaudo a occhio ancora eseguito
(`docs/COLLAUDO_LIVELLO_C.md`); licenza provvisoria da rivedere con un legale; le date annuali
dell'anno di prova non sono nel programma per scelta (D-015).

## 4. Criteri di accettazione

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I9 in
`docs/CONTRATTO_DATI.md` §2. Vanno verificati uno per uno **sul codice**, non sulla
documentazione. In aggiunta:

| # | Criterio | Come verificarlo |
|---|---|---|
| A1 | Ogni regola presentata come derivante dal DM 226/2022 corrisponde al testo del decreto (articolo e comma) | apri dal vivo il testo del DM 226 del 16/08/2022 e confronta `tutorprova/modello_nazionale.py` |
| A2 | Nessuna data annuale o dato di una scuola specifica inserito nel codice | ricerca testuale |
| A3 | Sicurezza locale: server solo su 127.0.0.1, protezione da richieste di altri siti (Host, Origin, intestazione), chiavi API mai su disco | leggere `server.py`, `avvio.py`, `ai/chiavi.py`, `config.py` |
| A4 | Ogni rifiuto all'utente ha un messaggio leggibile, mai un'azione muta | rotte, `dominio.py`, interfaccia |
| A5 | L'AI non crea mai dati senza approvazione esplicita una per una; le citazioni sono verificate dal codice | `ai/proposte.py`, `ai/coordinatore.py`, `ai/ponte.py` |
| A6 | Test che sorvegliano davvero ciò che dichiarano (un test che non può fallire è un difetto) | per i criteri principali indica una perturbazione del codice che il test NON intercetterebbe |

### 4-bis. Criteri di forma (codice e interfaccia)

| # | Criterio | Come verificarlo |
|---|---|---|
| F1 | Interfaccia interamente in italiano, nessun testo segnaposto o residuo di modello | ricerca testuale in `tutorprova/static/` |
| F2 | Nessuna risorsa esterna (CDN, font, script remoti): il programma lavora offline | ricerca di `http` in HTML/JS/CSS |
| F3 | Controlli disabilitati sempre accompagnati dalla spiegazione visibile | `app.js` |
| F4 | Riferimenti interni validi: ogni file citato dalla documentazione o dagli spec esiste | confronto con l'archivio |
| F5 | Nessun codice morto o duplicato evidente fra moduli | lettura |

Tolleranze: nessuna.

## 5. Regole di calibrazione (vedi PROMPT)

## 6. Tabella di rimediazione

Primo giro: nessuna tabella di rimediazione.

## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
