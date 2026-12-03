# Rimediazione del giro 57 di audit

**Base congelata:** commit `39cab23`, cioè il codice di `f38ab53` più le evidenze CI. I test rossi sono stati
eseguiti su questo commit.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 2 (2 Medi, oggettivi). Accettati 2, scartati 0, rimandati 0.

**Decisioni del committente:** nessuna nuova (D-094).

## Arbitrato

- **E2: superato.**
- **E10:** G57-01 riprodotto a mano dall'autore prima dei test (vedi la sintesi). Esito dei test sul commit
  congelato (`ROSSO_SU_39cab23.txt`, worktree separato): 6 falliti, 2 verdi.
  - **Falliti per la ragione di comportamento:**
    - la riga scritta dopo l'annullamento di SQLite resta salvata in autocommit;
    - un SAVEPOINT dopo l'annullamento apre una transazione nuova e la riga resta salvata;
    - la rotta risponde 500.
  - **Falliti anche perché `ErroreArchivio` non esisteva ancora:** l'operazione esterna dichiarata riuscita, lo
    scambio, la parte interna che ha intercettato l'errore. Per questi la discriminazione sul comportamento è nelle
    prove G57-01-uscita-esterna, G57-01-uscita-interna e G57-02-scambio.
  - **Verdi:**
    - il ritorno al funzionamento dopo il guasto: test protettivo;
    - l'errore originale della parte interna: sul congelato era già propagato, perché il ROLLBACK TO fallito veniva
      assorbito. Resta come sorveglianza.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 39cab23) | Prove di discriminazione |
|---|---|---|---|---|---|
| G57-01 | Media | Corretto | La regola unica `_senza_orfane` controlla entrambe le incoerenze. Se dentro una transazione del programma SQLite non ne ha più una, l'ha annullata lui (database pieno, I/O, interruzione): ogni istruzione si rifiuta, e anche l'apertura di una parte interna. All'uscita della parte interna non si tentano ROLLBACK TO né RELEASE; all'uscita esterna non c'è COMMIT, e l'operazione è dichiarata annullata dal database | `test_giro57.py::test_g57_01_dopo_l_annullamento_di_sqlite_nessuna_scrittura_in_autocommit`; `…_l_operazione_esterna_non_risulta_riuscita`; `…_nessuna_transazione_interna_dopo_l_annullamento`; `…_parte_interna_che_ha_intercettato_l_errore`; `…_errore_originale_della_parte_interna` e `…_dopo_il_guasto_si_salva_di_nuovo` (protettivi) | G57-01-istruzione, -savepoint, -uscita-interna, -uscita-esterna |
| G57-02 | Media | Corretto | `db.ErroreArchivio` (sottoclasse di `sqlite3.DatabaseError`, codice 503) per orfana non annullabile, transazione persa e operazione annullata. `server.py` lo mostra con il suo messaggio; `scambio._applica_atomico` lo propaga senza attribuirlo al file | `…_le_rotte_mostrano_il_messaggio_dell_archivio`; `…_lo_scambio_non_attribuisce_al_file_un_errore_dell_archivio` | G57-02-rotte, G57-02-scambio |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altri punti che intercettano `sqlite3.Error` in modo ampio:** solo `scambio._applica_atomico`, corretto.
2. **Altri gestori d'errore delle rotte:** `_imprevisto` (per tutte le eccezioni non previste) e il gestore di
   `ErroreDominio`. Ora c'è anche quello di `ErroreArchivio`.
3. **Prove con ancore spostate dalla riscrittura di `_Transazione`:** G55-01-ingresso, G55-01-savepoint,
   G56-01-regola, G56-02. Riposizionate; discriminano.

## Test esistenti modificati

Nessuno.

## Prove di discriminazione

- Nuove: 6.
- Riposizionate: 4.
- Tolta: 1, G55-01-profondita, che non discriminava più. La regola unica ora garantisce che
  la condizione del ramo di annidamento sia equivalente a quella che la prova sostituiva; la protezione è nelle prove
  sulla regola unica.
- Totale: 599 prove (594 + 6 − 1).
- Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Numeri

- Suite: 1521 test verdi su Linux (1513 + 8 in `tests/test_giro57.py`).

## Limiti dichiarati

- **Riproduzione del guasto.** L'annullamento da parte di SQLite si riproduce con `PRAGMA max_page_count` (database
  pieno). Gli altri casi documentati da SQLite (I/O, BUSY, NOMEM, INTERRUPT) passano dallo stesso controllo, ma non
  sono riprodotti uno per uno.

## Non eseguito

- **Collaudo di livello C**: a cura del committente.
- **Test su macOS e Windows per questo commit:** dipendono dai runner della CI.
