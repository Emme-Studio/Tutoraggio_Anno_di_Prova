# Rimediazione del giro 58 di audit

**Base congelata:** commit `0cf3767`, cioè il codice di `41c337b` più le evidenze CI.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 3 (2 Medi, 1 Basso; tutti oggettivi). Accettati 3, scartati 0, rimandati 0.

**Decisioni del committente:** nessuna nuova (D-095).

## Arbitrato

- **E2: superato.**
- **E10: i rilievi sono riprodotti con test rossi** sul codice di `0cf3767` (`ROSSO_SU_0cf3767.txt`, worktree
  separato). Falliti per la ragione attesa: 9. Verdi di controllo: 3.
  - I dati del file non validi restano attribuiti al file.
  - Senza una chiave precedente, l'avviso resta quello di sempre.
  - Con il registro scritto, il messaggio lo dice.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 0cf3767) | Prove di discriminazione |
|---|---|---|---|---|---|
| G58-01 | Media | Corretto | `scambio._applica_atomico` distingue due casi. I vincoli e i tipi violati dai dati (IntegrityError, DataError e gli errori Python dei dati) restano attribuiti al file. Ogni altro errore di SQLite (pieno, sola lettura, I/O, bloccato) diventa `ErroreArchivio`, con un messaggio che non cita il file e senza il testo interno. Stessa forma nel ripristino del backup: `ErroreArchivio` passa con il suo messaggio | `test_giro58.py::test_g58_01_errore_del_database_non_attribuito_al_file` (pieno, sola lettura, I/O); `…_ripristino_lascia_passare_l_errore_dell_archivio`; `…_dati_del_file_non_validi_restano_attribuiti_al_file` (protettivo) | G58-01, G58-01-ripristino |
| G58-02 | Media | Corretto | Se il salvataggio nel portachiavi fallisce, `_togli_precedente` toglie l'eventuale chiave precedente. Se non ci riesce, l'avviso dice che la precedente è ancora salvata e tornerebbe al prossimo avvio, e indica dove rimuoverla (`precedente_rimasta`) | `…_la_chiave_precedente_non_torna_al_riavvio`; `…_se_la_precedente_non_si_toglie_lo_si_dice`; `…_senza_chiave_precedente_messaggio_di_sempre` (protettivo) | G58-02, G58-02-avviso |
| G58-03 | Bassa | Corretto | `scrivi_registro` restituisce se ha scritto. La rotta degli errori imprevisti e il messaggio d'avvio dicono «dettagli nel registro» solo se è vero; altrimenti dicono che non è stato possibile scriverli. Il messaggio d'avvio è un'altra istanza della stessa forma, trovata dall'autore | `…_scrivi_registro_dice_se_ha_scritto`; `…_la_rotta_non_dichiara_un_registro_non_scritto`; `…_l_avvio_non_dichiara_un_registro_non_scritto`; `…_registro_scritto_si_dice` (protettivo) | G58-03-ritorno, -rotta, -avvio |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Messaggio d'avvio «Dettagli in registro.log»:** stessa forma di G58-03, corretto.
2. **Ripristino del backup:** `ErroreArchivio` veniva convertito in un errore generico: corretto (G58-01-ripristino).
3. **Altre intercettazioni ampie** (`documenti.py`, `esporta.py`, `servizi.py`): rilanciano l'errore o lo riportano
   senza attribuirlo a un file o all'utente. Nessuna modifica.

## Test esistenti modificati

- `tests/test_giro57.py::test_g57_02_lo_scambio_non_attribuisce_al_file_un_errore_dell_archivio`: ora richiede anche
  che il messaggio sia quello di recupero originale. Senza questa richiesta la prova G57-02-scambio non discriminava
  più, perché il nuovo ramo di G58-01 copre anche `ErroreArchivio`, ma con un messaggio generico.

## Prove di discriminazione

- Nuove: 7.
- Riposizionata: 1 (G7-03-registro, riga della rotta cambiata).
- Corrette nella ragione attesa: 2 (G58-01, G57-02-scambio).
- Totale: 606 prove (599 + 7).
- Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Numeri

- Suite: 1533 test verdi su Linux (1521 + 12 in `tests/test_giro58.py`).

## Non eseguito

- **Collaudo di livello C**: a cura del committente.
- **Test su macOS e Windows per questo commit:** dipendono dai runner della CI.
- **Portachiavi reali:** il comportamento di G58-02 è provato con un portachiavi simulato, non con quelli reali di
  Windows e macOS.
