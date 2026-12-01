# Audit giro 28 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0f1dcd-4c40-83eb-89a0-295aee2aad43 (sforzo Alto). Commit esaminato: `cb4d762`
(codice di `180f47b`). Risposta: 44 112 caratteri. Letti per intero: §0–4 e l'inizio del §5 (fino al criterio C27),
circa 17 500 caratteri. Il resto non è stato riletto per questa sintesi.

## Controlli d'arbitrato preliminari

- **E2:** superato. Il revisore ha confrontato tutti i 180 file della tabella di ancoraggio e ha trovato esatta
  l'impronta dell'archivio.
- **E1:** non applicabile (3 Alti, 1 Medio).
- **E10:**
  - G28-01, -02 (in entrambi i casi) e -03 sono riprodotti dall'autore con test rossi nel browser
    (`ROSSO_SU_3b7f5b0.txt`). Il commit `3b7f5b0` registra soltanto il pacchetto: il suo codice è identico a
    `180f47b`.
  - G28-04 è riscontrato dall'autore su due fonti secondarie concordi, entrambe di Orizzonte Scuola: per l'art. 13
    del DM 226/2022 la procedura si svolge fra il termine delle attività didattiche, «compresi gli esami di qualifica
    e di Stato», e la conclusione dell'anno.
  - **Il testo del DM non è stato aperto personalmente dall'autore.** La verifica sul testo primario resta del
    committente, come per gli artt. 5 e 14.
- Il revisore non ha potuto eseguire la suite completa: dichiara 90 test eseguiti su un sottoinsieme.

## Verdetto

8,0/10 (giro 27: 7,5), **non idoneo**.

Indicazione strutturale: la protezione delle bozze del giro 27 considerava distruttiva solo la ricostruzione della
vista intera. Anche la sostituzione di una singola scheda o voce e l'azzeramento di un campo dopo una risposta sono
operazioni distruttive.

Il revisore ripropone l'invariante sulle operazioni asincrone, ora con un testo («I13») e un numero. Non conta la sua
assenza come difetto. La decisione resta del committente.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G28-01 | Alta | Checklist: il motivo scritto dopo il clic, nella stessa voce, viene sostituito da quello inviato | Riprodotto nel browser |
| G28-02 | Alta | Una chiave API, o una risposta incollata nel ponte, scritta mentre il salvataggio precedente era in corso viene cancellata; il messaggio dice che il testo non è stato toccato | Riprodotto nel browser (due casi) |
| G28-03 | Alta | L'arrivo di nuove proposte ricostruisce quella corrente e cancella le correzioni dell'utente, che potrebbe poi approvarla credendo che le contenga | Riprodotto nel browser |
| G28-04 | Media | N23: la finestra del colloquio non dice che il termine delle attività didattiche comprende gli esami di qualifica e di Stato (art. 13 c. 1) | Riscontrato su fonti secondarie (vedi E10) |

## Arbitrato

Tutti e quattro i rilievi sono accolti. G28-01 è un difetto della mia correzione del giro 27: il ridisegno per voce
proteggeva le altre voci, ma non quella salvata. Per l'interfaccia ho scelto un rimedio diverso da quello proposto dal
revisore, che era una revisione per voce e per campo: mentre una scrittura è in corso, i campi che essa consuma sono
disabilitati, così nessuna risposta può cancellare un testo scritto dopo il clic. Il rimedio vale per tutti i punti in
cui una risposta sostituisce, chiude o svuota qualcosa: è la classe intera, non solo i quattro casi.
