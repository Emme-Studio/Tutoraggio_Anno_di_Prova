# ESITO W1B
## Fatto
- `tutorprova/scambio.py`: `esporta`, `scrivi` (atomica, 5 tentativi su `os.replace`), `leggi_e_applica`, `importa_percorso`, `sincronizza`, piu' `hash_dati`, `nome_file`.
- Verifiche I8/C14 in ordine: JSON valido, schema, percorso_id, ruolo = altro ruolo, sha256, forma dei gruppi. Ogni rifiuto e' un `ErroreDominio` che nomina il controllo fallito ("controllo: sha256" ecc.).
- Fusione in una sola transazione (`a.transazione()`); errori imprevisti (sqlite3, KeyError, ecc.) diventano `ErroreDominio` con rollback. Regola per ogni gruppo: si applica solo se la revisione remota e' strettamente maggiore, e solo per record di cui il ruolo remoto e' autore; gli altri sono ignorati con un avviso.
- `tests/test_scambio.py`: 24 test, tutti con due archivi distinti e una cartella condivisa in tmp_path.

## File scritti (con sha256)
- 7e17ef7360e58e0f3c5859c242e1c88fea2e47dd5ac71309d4bdc0e32804542e  tutorprova/scambio.py
- a30f84d0a09d5681a9e3fd5663c140853ff6b5d50c7bc40523454f2664c56f80  tests/test_scambio.py
- LAVORI/W1B_scambio/ESITO.md, BLOCCHI.md

## Criteri e prove di discriminazione
Metodo: copia di `scambio.py` in /tmp, perturbazione con script (`/tmp/perturba.py`), esecuzione del test, ripristino, `sha256sum -c` = OK ogni volta (hash sopra), poi riesecuzione verde.
| Criterio | Test | Perturbazione | Esito rosso (messaggio) |
|---|---|---|---|
| C14 | `test_hash_alterato` | verifica hash sostituita con `if False:` | `Failed: DID NOT RAISE ErroreDominio` |
| C15 | `test_idempotenza` | `rev <= loc["rev_definizione"]` -> `rev < ...` (riapplica a parita') | `assert (0 == 0 and 1 == 0)`: la seconda applicazione riporta 1 aggiornamento |
| C16 | `test_convergenza` | tolti i confronti di revisione su stati e definizioni (vince l'ultimo file letto) | "un file vecchio ha sovrascritto dati piu' recenti" (con `-x` falliva prima `test_idempotenza`, `0 == 0 and 26 == 0`) |
| C17 | `test_dati_propri_protetti` | tolti i controlli di autore (compiti, attivita', punti, percorso) | `assert 'SOVRASCRITT' not in ...`: il titolo "SOVRASCRITTO" e' arrivato nell'archivio del tutor |
| C18 | `test_scrittura_atomica` (+ `_primo_file`, `test_replace_*`) | scrittura diretta sul nome finale, `os.replace` rimossa | "il file finale deve comparire con una sola os.replace, assert 0 == 1" |
| I8 tutto-o-niente (extra) | `test_applicazione_tutto_o_niente` | transazione tolta | stato dell'archivio diverso da quello iniziale (il percorso del primo gruppo era stato applicato) |
Altri test verdi: schema/percorso/ruolo errati (parametrizzati), JSON non valido, file assente, cartella assente o non impostata, esportazione per ruolo, importa_percorso (anche con file rifiutato: nessun percorso residuo), propagazione di stati ed eliminazioni, retry di `os.replace`, errore leggibile dopo 5 fallimenti con file precedente intatto e nessun temporaneo residuo, `sincronizza`.
Per C16 le due sequenze partono da cloni identici (backup SQLite) con modifiche concorrenti su entrambi i lati. Si confrontano lo stato di tutor e neoassunto (tutti i gruppi) in ciascuna sequenza e fra le due sequenze. Si controlla anche che lo stato finale contenga tutte le modifiche (non e' una convergenza banale).

## Suite completa
`cd /home/claude/tutoraggio_anno_di_prova && python3 -m pytest -q` -> `81 passed in 3.12s` (comprende i file degli altri subagenti presenti in quel momento).
`python3 -m pytest -q tests/test_scambio.py tests/test_dominio.py tests/test_modello.py` -> `45 passed`.

## NON provato / limiti
- Il comportamento reale di `os.replace` su Windows con file aperto da un sincronizzatore: provato solo con un'eccezione `PermissionError` simulata via monkeypatch.
- Nessun client Drive/OneDrive reale, nessuna scrittura concorrente da due processi sullo stesso file.
- Un tutor con tre percorsi/neoassunti: non provato (i test usano un percorso).
- Perturbazione di C16 verificata nella forma "ignora le revisioni"; non ho provato altre forme di "vince l'ultimo letto".
- File di scambio molto grandi o con migliaia di record: non provato.
- Il test non verifica l'interfaccia HTTP: `server.py` non e' toccato.

## Bivi incontrati
Vedi `BLOCCHI.md` (scelte conservative, nessuna richiede modifica a file altrui).
