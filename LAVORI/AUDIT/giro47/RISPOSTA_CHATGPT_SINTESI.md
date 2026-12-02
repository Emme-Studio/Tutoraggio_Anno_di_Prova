# Audit giro 47 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b105209-755c-83eb-ba51-38d8db3d9d19. Commit esaminato: `ecf037b`. Il codice è
quello di `5ac86a2`; `ecf037b` aggiunge solo le evidenze della CI. Contratto dei dati v27.

Risposta: 40 564 caratteri, letta per intero (§1–12 e T1–T8). Non ho scaricato né aperto i due allegati del revisore
(`audit47_pytest_parziale.txt`, `audit47_registro_file.md`).

## Controlli d'arbitrato preliminari

- **E2: superato.**
  - Il revisore dichiara 249 file su 249, con nomi, ordine e impronte coincidenti.
  - Lo SHA-256 dello zip (`168b6197…eee8db`) è esatto.
  - I nove punti di ancoraggio citati (1, 150, 151, 172, 173, 219, 220, 235, 249) corrispondono all'inventario.
- **E1: non applicabile** (c'è un rilievo Alto).
- **E10: i due rilievi sono riprodotti dall'autore** con test rossi sul commit congelato
  (`ROSSO_SU_ecf037b.txt`, 39 falliti per la ragione attesa).
  - Il revisore dice di aver aperto la documentazione delle quattro API.
  - Non ho riaperto io quelle pagine. I nomi dei campi e dei valori usati nella correzione sono quelli che lui cita:
    `finish_reason` = `stop` / `length`, `stop_reason` = `end_turn` / `max_tokens`, `finishReason` = `STOP` /
    `MAX_TOKENS`, `done` e `done_reason` = `stop` / `length`.
  - **Questa parte resta da verificare sulle fonti primarie** (vedi RIMEDIAZIONE, «Non eseguito»).

## Verdetto

- Voto: 8,7/10, lo stesso del giro 46.
- Giudizio: **non ancora idoneo**. Il criterio di arresto non è raggiunto per un rilievo Alto.
- Suite: il revisore non ha potuto installare Flask. Ha eseguito 913 test, con 10 falliti e 1 errore, tutti per
  dipendenze mancanti. Non li conta come difetti.

Indicazione strutturale del revisore: si valida il frammento utile senza validare la completezza del contenitore che
lo trasporta. Succede a due livelli:

- nel parser JSON;
- negli adattatori dei servizi, che ignorano il motivo per cui la risposta si è conclusa.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G47-01 | Alta | `estrai_json` conta solo le graffe e scarta ciò che segue l'oggetto. Così accetta un elenco che contiene l'oggetto, un elenco troncato, due oggetti consecutivi (prende il primo) e due recinti (prende il primo). Dal ponte nasce una proposta. È un caso residuo della classe di G46-03 | Riprodotto. Il revisore indica 5 forme: 3 riprodotte da lui, più il secondo oggetto troncato e i due recinti, presenti nelle regressioni che propone. Ne ho trovate altre 3 della stessa classe: recinto mai chiuso, JSON anche fuori dal recinto, oggetto valido seguito da uno malformato |
| G47-02 | Media | I quattro adattatori usano il testo senza controllare il motivo di conclusione (`length`, `max_tokens`, `MAX_TOKENS`, `done: false`): una risposta interrotta ma ancora JSON valido passa anche lo schema | Riprodotto su tutti e quattro i servizi |

## Suggerimenti che il revisore non classifica come rilievi (§8.4, §11 priorità 3)

- **C01:** `test_ore_nazionali` non vede un cambio della natura della soglia.
  - Accolto: nuovo test `test_g47_natura_delle_soglie_orarie` e prova G47-soglie.
- **C02:** `test_fonti` controlla solo la forma del riferimento («art. N»), non che l'articolo sia giusto.
  - Non accolto in questo giro.
  - Un controllo sostanziale richiede una tabella attesa costruita indipendentemente sul testo del DM. Io non ho
    aperto di persona il testo primario degli articoli 5, 7–10, 13 e 14.
  - Copiare i valori del modello nel test non sarebbe indipendente.
  - Il revisore riferisce di aver confrontato i 24 compiti con il DM senza trovare errori.

## Altro

- T1: sì. T2, T3, T5, T6 e T7: no, limitatamente a ciò che ha verificato.
- T4: no, perché le dipendenze mancavano nel suo ambiente. Il revisore precisa che questo non smentisce la CI.
- T8: nessuna conclusione a memoria, con i limiti che dichiara.
- §10.4: il CONTESTO del giro 46 dava Windows e macOS come non ancora eseguiti, mentre `CI_EVIDENZE.md` li
  documenta. Il revisore non lo considera una contraddizione, perché i due documenti sono di momenti diversi.
