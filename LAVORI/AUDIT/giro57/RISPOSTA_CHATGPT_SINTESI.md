# Audit giro 57 — sintesi della risposta di ChatGPT

- **Conversazione:** https://chatgpt.com/c/6b115819-d0ec-83ed-b28a-db627c83dfea
- **Commit esaminato:** `39cab23`, cioè il codice di `f38ab53` più le evidenze CI. Contratto v27.
- **Risposta:** completa (lunghezza stabile prima della lettura). Lette le parti che servono all'arbitrato: §1–3, i
  due rilievi, §12 e T1–T8. Il testo integrale resta nella conversazione.

## Controlli d'arbitrato preliminari

- **E2: superato.** 290 file su 290, SHA-256, CRC e ancoraggi coincidenti (T1).
- **E10:**
  - **G57-01 riprodotto dall'autore a mano**, sul codice di rev63, con `PRAGMA max_page_count`. Errore SQLITE_FULL
    nella parte interna → `in_transaction` falso → l'operazione esterna scrive ancora, poi fallisce con «cannot
    rollback - no transaction is active» → la riga 2 risulta salvata da un'altra connessione.
  - **G57-02 verificato leggendo il codice:** `_imprevisto` in `rotte.py` e il gestore ampio in `scambio.py`
    nascondono il messaggio di recupero.
  - **Test rossi sul commit congelato: non ancora scritti** (vedi «Stato»).

## Verdetto

- **Voto:** 9,0/10 (giro 56: 8,7).
- **Rilievi:** 0 Critici, 0 Alti, 2 Medi, 0 Bassi.
- **Giudizio:** idoneità subordinata alla chiusura dei rilievi e al collaudo.
- **Correzioni del giro 56:** confermate. Il revisore ha applicato una correzione sperimentale a una copia, e le otto
  regressioni del giro 56 restano verdi.
- **Suite:** il revisore ha eseguito 1101 test verdi in un'esecuzione parziale.

| ID | Gravità | Rilievo (in sintesi) |
|---|---|---|
| G57-01 | Media | Il caso inverso del giro 56. SQLite ha già annullato da solo l'intera transazione (con SQLITE_FULL, IOERR, BUSY, NOMEM o INTERRUPT, come da documentazione), ma il programma la crede ancora attiva. Le scritture successive dell'operazione esterna vanno in autocommit e restano salvate, anche se l'operazione segnala un errore |
| G57-02 | Media | Il messaggio di recupero di `_senza_orfane` («chiudi e riapri il programma») non arriva all'utente: `sqlite3.DatabaseError` diventa «errore imprevisto» nelle rotte. In `scambio.py` può essere attribuito al file di scambio |

## Indicazione del revisore

- I giri 55, 56 e 57 hanno trovato transizioni anomale diverse della stessa macchina a stati.
- Propone un giro 58 mirato che verifichi in modo sistematico le combinazioni di stato del programma, stato di SQLite e
  guasti del motore, invece di aggiungere una regressione alla volta.

## Stato

- **Non corretto:** il blocco di lavoro si è fermato alle 14:00, come chiesto dal committente. La correzione completa,
  con test rossi, prove e CI, non entrava nel tempo rimasto.
- **Correzione prevista per G57-01, non applicata:** con una transazione del programma aperta (`_profondita > 0`),
  ogni istruzione verifica che SQLite abbia ancora la transazione. Se non ce l'ha, rifiuta con un errore e segna
  l'operazione come annullata.
- **Correzione prevista per G57-02, non applicata:** un'eccezione dedicata agli errori dell'archivio controllati, con
  il messaggio mostrato nelle rotte.
