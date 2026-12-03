# Rimediazione del giro 56 di audit

**Base congelata:** commit `bdca96c`, cioè il codice di `a2701c0` più le evidenze CI. I test rossi sono stati
eseguiti su questo commit.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 2 (1 Alto e 1 Medio, oggettivi). Accettati 2, scartati 0, rimandati 0.

**Decisioni del committente:** nessuna nuova (D-093).

## Arbitrato

- **E2: superato.**
- **E10: i rilievi sono riprodotti con test rossi** sul codice di `bdca96c` (`ROSSO_SU_bdca96c.txt`, worktree
  separato). Falliti per la ragione attesa: 4. Verdi: 4.
  - Tre eventi erano già corretti: BEGIN, SAVEPOINT e ROLLBACK TO. Restano nella tabella come sorveglianza
    dell'intera macchina a stati, come chiede il revisore.
  - Il percorso ordinario: test protettivo.
- **G56-02 smentisce una mia affermazione del giro 55.** Nella rimediazione 55 avevo scritto che un RELEASE fallito
  era innocuo («non si perde nulla in silenzio»). Era sbagliato: il chiamante riceve un errore, quindi la parte
  interna non deve essere salvata. Riconosciuto e corretto.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su bdca96c) | Prove di discriminazione |
|---|---|---|---|---|---|
| G56-01 | Alta | Corretto | Regola unica `Archivio._senza_orfane`, chiamata da `riga`, `righe`, `esegui` e dall'ingresso di una transazione esterna. Fuori da una transazione del programma, una transazione aperta è orfana e si annulla prima di leggere o scrivere. Se l'annullamento non riesce, l'operazione si rifiuta con un messaggio: non si mostrano mai dati non confermati | `test_giro56.py::test_g56_01_commit_e_rollback_falliti_nessuna_lettura_della_transazione_orfana` (riga, righe, esegui); `…_profilo_fallito_non_si_legge`; `…_rollback_fallito_errore_dell_operazione_e_nessuna_lettura` | G56-01-regola, -riga, -righe, -esegui; G55-01-ingresso riposizionata |
| G56-02 | Media | Corretto | Se RELEASE fallisce, la transazione esterna è segnata da annullare: all'uscita si annulla tutta, con un messaggio. Se la parte interna era riuscita, l'errore si propaga; se era fallita, si propaga l'errore originale | `…_release_fallito_parte_interna_mai_salvata` | G56-02 |
| (macchina a stati) | — | Sorveglianza | Un test per ciascuno dei sei eventi SQL, con il guasto iniettato dal meccanismo di autorizzazione di SQLite sul motore vero | `…_begin_fallito…`, `…_savepoint_fallito…`, `…_rollback_to_fallito…` (verdi anche sul congelato); `…_percorso_ordinario_invariato` (protettivo) | — |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altri accessi alla connessione che possono leggere un'orfana:** nessuno. Solo `db.py` usa la connessione, con
   `riga`, `righe`, `esegui` e la transazione; tutti passano dalla regola unica.
2. **La riga di G55-01-ingresso è cambiata** (ora c'è la chiamata alla regola unica): la prova è stata riposizionata e
   discrimina.

## Test esistenti modificati

Nessuno.

## Prove di discriminazione

- Nuove: 5.
- Riposizionata: 1 (G55-01-ingresso).
- Totale: 594 prove (589 + 5).
- G56-01-esegui inizialmente non discriminava, perché nessun test leggeva con `esegui` durante un'orfana: ho aggiunto
  quella lettura al test, prima di registrare il rosso sul congelato.
- Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Numeri

- Suite: 1513 test verdi su Linux (1505 + 8 in `tests/test_giro56.py`).

## Non eseguito

- **Collaudo di livello C**: a cura del committente.
- **Test su macOS e Windows per questo commit:** dipendono dai runner della CI.
