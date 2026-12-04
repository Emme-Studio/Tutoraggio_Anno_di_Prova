# Rimediazione del giro 70 di audit (conferma)

**Base congelata:** commit `6eb703c`, cioè il codice di `eb8595e` (rev76) più le evidenze CI.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 2 (0 Critici, 0 Alti, 0 Medi, 2 Bassi oggettivi). Accettati 2, scartati 0, rimandati 0.

**Decisione del committente:** opzione A (4/12, 14:16): correggere il giro 69 e fare il giro 70 di conferma. Per
chiudere il criterio di arresto i due Bassi vanno chiusi o rinviati con un motivo. Li ho chiusi, perché la
correzione è piccola e si può annullare; dopo questa correzione non ho fatto un altro giro di audit.

## Arbitrato

- **E1 ed E2:** vedi `RISPOSTA_CHATGPT_SINTESI.md`.
- **E10:** test sul commit congelato (`ROSSO_SU_6eb703c.txt`): i 3 casi di G70-01 falliscono per la ragione attesa
  (disco pieno e altre cause spiegati come «file» o «permessi»). Il test d'interfaccia di G69-03 rafforzato resta
  verde su 6eb703c, com'è giusto: lì la frase sui modelli «cloud» c'è già. Il difetto era la debolezza del test,
  e lo dimostra la prova nuova G70-02 (togliendo la frase il test ora fallisce).
- **Entrambi vengono dalla mia rimediazione del giro 69.**

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test | Prove di discriminazione |
|---|---|---|---|---|---|
| G70-01 | Bassa | Corretto | `config.cartella_dati`: la spiegazione segue la causa (file al posto della cartella; permessi; disco di sola lettura; disco pieno); per le altre cause riporta la risposta del sistema | `test_giro69.py::test_g70_01_spiegazione_secondo_la_causa[disco_pieno]`, `[permessi]`, `[altra_causa]` (rossi su 6eb703c); il test G69-02 ora controlla anche la spiegazione «c'è un file» | G70-01, G69-02 (riposizionata) |
| G70-02 | Bassa | Corretto | Il test G69-03 controlla anche l'avvertenza sui modelli «cloud» di Ollama | `test_ui.py::test_g69_03_avviso_privacy_di_ollama_distingue_locale_e_cloud` | G70-02 (nuova: toglie la frase sui modelli «cloud») |

## Cercando la stessa forma (§4.2)

- **Altri messaggi d'errore che danno una causa per una classe intera di eccezioni**, fra quelli introdotti in questi
  giri: G68-02 («la cartella dei dati non è scrivibile o il disco è pieno», per la scrittura del temporaneo). Dice due
  cause possibili come possibilità e non ne esclude altre. Non l'ho cambiato; lo dichiaro.
- **Altre prove che perturbano la scelta di un ramo invece del contenuto che il test dovrebbe sorvegliare:** non ho
  fatto una revisione sistematica delle 664 prove. Dichiarato come non fatto.

## Prove di discriminazione

- Nuove: 2. Riposizionata: 1 (G69-02).
- Totale: 664 prove (662 + 2). Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Non eseguito

- **Un giro di audit dopo questa correzione:** non fatto, perché la scelta del committente prevedeva un solo giro di
  conferma (il 70).
- **Collaudo di livello C**, a cura del committente.
