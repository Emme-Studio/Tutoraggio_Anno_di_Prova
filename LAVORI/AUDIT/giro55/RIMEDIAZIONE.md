# Rimediazione del giro 55 di audit

**Base congelata:** commit `68456c6`, cioè il codice di `0db6dc4` più le evidenze CI. I test rossi sono stati
eseguiti su questo commit.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 2 (1 Alto e 1 Basso, oggettivi). Accettati 2, scartati 0, rimandati 0.

**Decisioni del committente:** nessuna nuova (D-092).

## Arbitrato

- **E2: superato.** 282 file su 282, SHA-256 esatto.
- **E10: i rilievi sono riprodotti con test rossi** sul codice di `68456c6` (`ROSSO_SU_68456c6.txt`, worktree
  separato). Falliti per la ragione attesa: 4. Verdi: 2.
  - Le transazioni annidate ordinarie: test protettivo.
  - Il caso del savepoint non annullabile, che è verde anche sul commit congelato, per questo motivo. Lì l'errore del
    ROLLBACK TO interno sostituiva quello dell'operazione e annullava tutto. Il rischio l'ha creato la mia prima
    correzione, che propaga l'errore originale invece di quello del ROLLBACK. Lo chiude il segno «da annullare» della
    transazione esterna; la prova G55-01-savepoint dimostra che il test lo sorveglia.
- **Scelta di progetto su G55-01, diversa dalla patch del revisore.**
  - *Patch del revisore:* se anche il ROLLBACK fallisce, chiudere la connessione e chiedere di riavviare.
  - *Scelta qui:* l'annidamento si decide con la profondità delle transazioni del programma, non con `in_transaction`.
    Una transazione rimasta aperta è orfana: il suo esito è già stato dichiarato fallito, e la prossima transazione
    esterna la annulla prima di iniziare. Il programma resta utilizzabile e nulla si salva in silenzio.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 68456c6) | Prove di discriminazione |
|---|---|---|---|---|---|
| G55-01 | Alta | Corretto | `db._Transazione`: (1) profondità delle transazioni (`_profondita`) al posto di `in_transaction` per decidere l'annidamento; (2) all'uscita del primo livello, se dopo COMMIT o ROLLBACK la transazione è ancora aperta, ROLLBACK; (3) all'ingresso del primo livello, una transazione orfana si annulla prima del BEGIN; (4) se il ROLLBACK di un'operazione fallita non riesce, si propaga l'errore dell'operazione; (5) se un ROLLBACK TO interno non riesce, la transazione esterna è segnata e all'uscita si annulla tutta, con un messaggio | `test_giro55.py::test_g55_01_commit_fallito_chiude_la_transazione`; `…_rollback_fallito_non_lascia_la_transazione_aperta`; `…_savepoint_non_annullabile_annulla_la_transazione_esterna` (verde sul congelato, vedi sopra); `…_transazioni_annidate_invariate` (protettivo) | G55-01-uscita, -ingresso, -profondita, -errore-originale, -savepoint |
| G55-02 | Bassa | Corretto | `avvia_server`: se la costruzione dell'app, del server o del thread fallisce, si chiudono il server (se creato) e l'archivio, poi si propaga l'errore | `…_archivio_chiuso_se_la_costruzione_fallisce` (create_app, create_server) | G55-02 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altre gestioni di transazioni:** solo le migrazioni in `db.Archivio._migra`, che hanno già il COMMIT dentro il
   `try` con ROLLBACK in caso d'errore. Limite: se in una migrazione fallisce anche il ROLLBACK, l'apertura
   dell'archivio fallisce con quell'errore. Il programma non parte e lo dice, quindi nulla va perso in silenzio.
2. **Guasti di SAVEPOINT, ROLLBACK TO e RELEASE** (indicati dal revisore):
   - SAVEPOINT fallito: l'operazione non parte e il lock si rilascia, come prima;
   - ROLLBACK TO fallito: corretto con il punto (5);
   - RELEASE fallito dopo un'operazione riuscita: la parte interna resta nella transazione esterna, che la salva o la
     annulla con il resto. Non si perde nulla in silenzio.

## Test esistenti modificati

Nessuno.

## Prove di discriminazione

- Nuove: 6.
- Totale: 589 prove (583 + 6).
- La ragione attesa di G55-01-ingresso è l'errore di SQLite «cannot start a transaction within a transaction», non
  un'asserzione: senza la correzione è questo che succede.
- Esito completo in `LAVORI/DISCRIMINAZIONE.md`.
- Prima esecuzione completa fermata e scartata: avevo modificato `db.py` e i test durante l'esecuzione (caso del
  savepoint). Un file rimasto perturbato dall'interruzione è stato ripristinato dalla copia verificata. L'esecuzione
  è ripartita da capo sul codice definitivo.

## Numeri

- Suite: 1505 test verdi su Linux (1499 + 6 in `tests/test_giro55.py`).

## Non eseguito

- **Collaudo di livello C**: a cura del committente.
- **Test su macOS e Windows per questo commit:** dipendono dai runner della CI.
