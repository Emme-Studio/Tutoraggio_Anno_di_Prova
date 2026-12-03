# Rimediazione del giro 54 di audit

**Base congelata:** commit `20d9a10`, cioè il codice di `a530f25` più le evidenze CI. I test rossi sono stati
eseguiti su questo commit.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 3 (1 Medio e 2 Bassi, tutti oggettivi). Accettati 3, scartati 0, rimandati 0.

**Decisioni del committente:** nessuna nuova (D-091). Restano aperte quelle elencate al giro 53.

## Arbitrato

- **E2: superato.** 278 file su 278, SHA-256 esatto.
- **E10: i rilievi sono riprodotti con test rossi** sul codice di `20d9a10` (`ROSSO_SU_20d9a10.txt`, worktree
  separato). Falliti per la ragione attesa: 7. Verde di controllo: 1 (browser aperto, uscita 0 senza messaggi).
- **Scelta di progetto su G54-01, diversa dalla patch del revisore.** Il revisore proponeva un'eccezione: il server
  appena avviato si sarebbe chiuso. Qui invece:
  - una nuova istanza resta avviata, perché il server funziona, e un messaggio dice quale indirizzo aprire a mano;
  - con un'istanza già aperta, il messaggio è lo stesso e l'uscita è 1.
  Il rilievo, cioè il fallimento muto con indicazione di successo, è chiuso in entrambi i casi.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 20d9a10) | Prove di discriminazione |
|---|---|---|---|---|---|
| G54-01 | Media | Corretto | `avvio._apri_browser`: un valore falso o un'eccezione di `webbrowser.open` producono un messaggio con l'indirizzo, scritto anche nel registro. Uscita 1 con un'istanza già aperta, server avviato con una nuova. Guida aggiornata | `test_giro54.py::test_g54_01_istanza_gia_aperta_browser_non_aperto` (falso, None, eccezione); `…_nuova_istanza_dice_l_indirizzo`; `…_browser_aperto` (protettivo) | G54-01-messaggio, -uscita, -eccezione |
| G54-02 | Bassa | Corretto | Avvio del server e scrittura del blocco stanno nello stesso `try`. I `finally` annidati chiudono il server, tolgono il file di blocco se è il proprio e rilasciano il blocco del processo anche se la chiusura fallisce | `…_pulizia_se_la_scrittura_del_blocco_fallisce`; `…_blocco_rilasciato_anche_se_la_chiusura_fallisce` (stessa forma, trovato dall'autore) | G54-02-perimetro, -annidato |
| G54-03 | Bassa | Corretto | Il 404 di Ollama dice «risorsa non trovata», con l'indirizzo della richiesta. Chiede di controllare indirizzo e nome del modello, e indica `ollama pull` se il modello manca | `…_ollama_404_non_e_sempre_il_modello` | G54-03 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altri valori di ritorno ignorati di aperture esterne:** nessuno. Non ci sono altre chiamate a `webbrowser`,
   `startfile` o `subprocess` nel programma.
2. **Altre risorse acquisite fuori dal perimetro di pulizia:** il blocco dell'archivio (`db.py`, `__enter__`)
   rilascia già il lock in caso d'errore. Nella stessa funzione dell'avvio c'era un secondo caso, il blocco non
   rilasciato se la chiusura del server falliva: è nel test `…_blocco_rilasciato_anche_se_la_chiusura_fallisce`.

## Test esistenti modificati

- `tests/test_avvio.py`: i tre sostituti di `webbrowser.open` ora restituiscono vero, cioè simulano un'apertura
  riuscita (indicazione del revisore). Prima restituivano `None`, che con la correzione vale come fallimento.

## Prove di discriminazione

- Nuove: 6.
- Totale: 583 prove (577 + 6).
- Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Numeri

- Suite: 1499 test verdi su Linux (1491 + 8 in `tests/test_giro54.py`).

## Non eseguito

- **Collaudo di livello C** (A2, H1–H34): da eseguire a cura del committente.
- **Test su macOS e Windows per questo commit:** dipendono dai runner della CI.
