# Rimediazione del giro 28 di audit

Base congelata: commit `cb4d762` (codice di `180f47b`). I test rossi sono stati eseguiti su `3b7f5b0`, che registra
soltanto il pacchetto del giro 28 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto).

Rilievi ricevuti: 4 (Alti 3, Medio 1). Accettati: 4. Scartati: 0. Rimandati: 0.

Decisioni del committente:
- Nessuna nuova decisione necessaria: correzioni tecniche (D-062).
- Da sottoporre al committente: l'invariante sulle operazioni asincrone («I13» nella proposta del revisore).
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato. Il revisore ha confrontato tutti i 180 file del pacchetto.
- **E10, interfaccia:** G28-01, G28-02 (entrambi i casi) e G28-03 sono riprodotti con test rossi sul codice di
  180f47b (`ROSSO_SU_3b7f5b0.txt`, worktree separato: 6 falliti, uno è il test della stessa forma).
- **E10, G28-04:** riscontrato su due fonti secondarie concordi. Per l'art. 13 la procedura si svolge fra il termine
  delle attività didattiche, «compresi gli esami di qualifica e di Stato», e la conclusione dell'anno. **Non ho aperto
  il testo primario del DM.** La verifica resta al committente, insieme agli artt. 5 e 14.
- **Responsabilità:**
  - G28-01 è un difetto della mia correzione del giro 27: il ridisegno per voce proteggeva le altre voci, non quella
    salvata.
  - G28-02 e G28-03 c'erano già prima, e anche il giro 27 li ha lasciati scoperti.
  - G28-02a peggiorava con il giro 27, perché il messaggio diceva che il testo non era stato toccato.
- **Indicazione strutturale accolta, con un rimedio diverso da quello proposto.** Non ho introdotto una revisione per
  voce e per campo. Ho fatto in modo che, mentre una scrittura è in corso, i campi che essa consuma siano disabilitati
  (`bloccaDurante`). Una risposta non può così cancellare un testo scritto dopo il clic, perché quel testo non si può
  scrivere. Il rimedio vale per ogni sito in cui una risposta sostituisce, chiude o svuota qualcosa.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 3b7f5b0) | Prove di discriminazione |
|---|---|---|---|---|---|
| G28-01 | Alta | Corretto | La voce della checklist (il `fieldset`) è disabilitata durante caricamento, «non disponibile» e «non pertinente»; vale anche al passo 5 | `test_ui.py::test_g28_01_checklist_testo_scritto_dopo_il_clic_non_si_perde` | G28-01, G28-blocco |
| G28-02 | Alta | Corretto | Chiave API e risposta del ponte (con il servizio scelto e il pulsante) disabilitate durante il salvataggio o l'importazione; poi svuotate | `…_chiave_scritta_dopo_il_clic_non_si_perde`, `…_risposta_incollata_dopo_il_clic_non_si_perde` | G28-02-chiave, -ponte |
| G28-03 | Alta | Corretto | `aggiornaProposte(consumata)`: se la proposta corrente ha campi modificati, l'arrivo di nuove proposte non la sostituisce (controllo prima e dopo la lettura) e un messaggio lo dice. Approva e Rifiuta disabilitano i campi della proposta durante la richiesta e poi la sostituiscono | `…_nuove_proposte_non_cancellano_le_correzioni` | G28-03 |
| G28-04 | Media | Corretto | N23: «tra il termine delle attività didattiche, compresi gli esami di qualifica e di Stato, e la conclusione dell'anno scolastico (art. 13 c. 1)» | `test_giro28.py::test_g28_04_finestra_del_colloquio_comprende_gli_esami` | G28-04 |

## Trovati dall'autore cercando la stessa forma (§4.2)

Ho controllato ogni scrittura del programma (ogni `api` con POST, PATCH, PUT o DELETE in `app.js`) per vedere se,
dopo la risposta, chiude, sostituisce o svuota qualcosa che l'utente poteva modificare durante l'attesa.

1. **Finestra del compito:** un titolo corretto dopo «Salva» spariva con la finestra. Ora la finestra è disabilitata
   durante il salvataggio. Test `test_g28_compito_testo_scritto_dopo_il_salvataggio_non_si_perde` (rosso su 3b7f5b0),
   prova G28-compito.
2. **Risposta che chiude un punto aperto:** campo e pulsante disabilitati durante la richiesta.
3. **Procedura guidata:** i campi sono disabilitati durante la richiesta, perché la procedura passa al passo
   successivo e un testo scritto nell'attesa andrebbe perso:
   - passo 1 (profilo);
   - passo 2 (importazione dal collega);
   - passo 3 (percorso);
   - passo 4 (cartella).
4. **Già protetti:**
   - moduli ore, giorni e punti: la revisione del giro 27 impedisce ridisegno e svuotamento se l'utente scrive dopo
     il clic;
   - cartella di scambio in Condivisione: si annulla se il valore è cambiato (G25-01);
   - richiesta all'assistente: il testo non viene svuotato.
- Nessun test dedicato per i siti 2 e 3, perché il meccanismo è lo stesso, già sorvegliato da G28-blocco. Lo dichiaro
  come limite.

## Test esistenti modificati

- Nessuno. L'intestazione di `tests/test_ui.py` importa anche `TimeoutError` di Playwright.

## Prove di discriminazione

- Nuove: G28-01, G28-blocco, G28-02-chiave, G28-02-ponte, G28-03, G28-compito, G28-04. Nessuna ritirata o
  riposizionata.
- Totale: 399 prove (392 + 7 nuove).

## Numeri

- Suite: 1170 test verdi su Linux (1164 + 1 in `tests/test_giro28.py` + 5 in `tests/test_ui.py`).
- Prove di discriminazione: 399, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- **Nuovo:** durante un salvataggio i campi interessati sono grigi per un attimo. È un comportamento voluto,
  descritto nella guida.
- **Nuovo:** il testo primario dell'art. 13 del DM non è stato aperto dall'autore (vedi Arbitrato).
- Invariati gli altri.

## Non eseguito

- Test su macOS per questo commit: dipende dai runner della CI. L'esito è in `LAVORI/CI_EVIDENZE.md`.
- Collaudo di livello C (H22 e H23 comprese): da eseguire a cura del committente.
