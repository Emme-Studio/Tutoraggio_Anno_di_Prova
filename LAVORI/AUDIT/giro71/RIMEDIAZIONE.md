# Rimediazione del giro 71 di audit (ultima, senza altri giri)

**Base congelata:** commit `03ae03c`, cioè il codice di `aa9b4f4` (rev77) più le evidenze CI.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 3 (0 Critici, 0 Alti, 1 Medio, 2 Bassi; tutti oggettivi). Accettati 3, scartati 0,
rimandati 0.

**Decisione del committente (4/12, 18:27) e regola applicata:** un giro 71 di conferma. Senza Critici né Alti si
correggono Medi e Bassi senza altri giri e ci si ferma.

## Arbitrato

- **E1 ed E2:** vedi `RISPOSTA_CHATGPT_SINTESI.md`.
- **E10:** test sul commit congelato (`ROSSO_SU_03ae03c.txt`): 7 test, 6 falliti per la ragione attesa, 1
  protettivo verde.
  - G71-01: «file bloccato» con una cartella al suo posto.
  - G71-02: la causa attribuita alla cartella finale.
  - G71-03 e stessa forma: `OSError` grezzo nel documento provvisorio e nella cartella temporanea; risposta 500
    nelle esportazioni.
- **G71-02 viene dalla mia correzione del giro 70** (stessa voce per `EEXIST` e `ENOTDIR`).

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 03ae03c) | Prove di discriminazione |
|---|---|---|---|---|---|
| G71-01 | Bassa | Corretto | Impostazioni: se al posto del file c'è una cartella lo si dice subito, senza i tentativi e senza «bloccato» | `test_giro71.py::test_g71_01_cartella_al_posto_del_file_delle_impostazioni` | G71-01 |
| G71-02 | Bassa | Corretto | `cartella_dati`: `ENOTDIR` = «uno degli elementi del percorso è un file e non una cartella»; `EEXIST` resta «al posto della cartella o di «documenti» c'è un file» | `…_file_piu_a_monte_del_percorso`; protettivo `…_file_al_posto_di_documenti_resta_spiegato` | G71-02 |
| G71-03 | Media | Corretto | Caricamento di un documento: errori della cartella temporanea e del file provvisorio diventano `ErroreDominio` (503) con la causa e «Nessun documento è stato aggiunto» | `…_disco_pieno_nel_file_provvisorio`; `…_cartella_temporanea_non_creabile` | G71-03-file, G71-03-cartella |

## Trovato dall'autore cercando la stessa forma (§4.2)

- **Esportazioni in Excel e in calendario** (`rotte.py`): usano anch'esse una cartella temporanea senza gestione
  degli errori. Con il disco pieno davano «errore imprevisto» (500); ora 503 con la causa.
  Test: `test_g71_03_esportazione_con_cartella_temporanea_non_creabile[xlsx]` e `[ics]`, rossi su 03ae03c.
  Prove: G71-03-esporta-xlsx, G71-03-esporta-ics.
- **Altri usi di file temporanei o copie, già gestiti:**
  - la copia del documento nella cartella dei dati (`OSError` → `ErroreDominio`);
  - la prova di scrittura nella cartella di scambio (`OSError` → messaggio);
  - la scrittura dello scambio (G15).
- **`esporta.scadenze_ics`:** scrive nella cartella temporanea passata dalla rotta; l'errore ora è gestito nella rotta.

## Prove di discriminazione

- Nuove: 6. Totale: 670 prove (664 + 6). Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Non eseguito

- **Un giro di audit dopo questa correzione:** non fatto, per la regola concordata.
- **Collaudo di livello C**, a cura del committente.
