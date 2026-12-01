# Rimediazione del giro 30 di audit

Base congelata: commit `7af17e1` (codice di `9eb2936`). I test rossi sono stati eseguiti su `d2b4bce`, che registra
soltanto il pacchetto del giro 30 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto).

Rilievi ricevuti: 3 (Alti 2, Medio 1). Accettati: 3. Scartati: 0. Rimandati: 0.

Decisioni del committente:
- Nessuna nuova decisione necessaria (D-064).
- Invariante «I13»: sottoposta al committente il 01/12, risposta in attesa.
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (188 file).
- **E10:**
  - G30-01 e G30-02: riprodotti con test rossi sul codice di 9eb2936 (`ROSSO_SU_d2b4bce.txt`, worktree separato: 3
    falliti, uno dei quali è il test della stessa forma in Condivisione).
  - G30-03 riguarda la sorveglianza dei test, non il codice, che era corretto. Il test nuovo passa anche sul codice
    congelato. La prova di discriminazione G30-03 (regola degli incontri alterata) fa diventare il test rosso.
- **Responsabilità:**
  - G30-01 è un limite della mia correzione del giro 29: bloccavo solo i campi consumati dall'operazione, non i
    comandi incompatibili con essa.
  - G30-02 c'era già prima.
  - G30-03 è una lacuna dei test che c'era già prima.
- **Matrice di G30-03:** riporta i valori del modello. Il revisore li ha riscontrati sul DM 226/2022 (la regola
  originale è corretta). Io non ho aperto il testo primario: la verifica resta del committente.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su d2b4bce) | Prove di discriminazione |
|---|---|---|---|---|---|
| G30-01 | Alta | Corretto | Passo 4: `operazione` unica con turno per «Avanti» e «Salta». Durante l'operazione sono bloccati tutti i comandi del passo, e «Verifica» non riabilita «Avanti» se un'operazione è in corso | `test_ui.py::test_g30_01_passo4_salta_non_si_sovrappone_ad_avanti` | G30-01, G26-01 (riposizionata) |
| G30-02 | Alta | Corretto | `aggiornaProposte`: numero progressivo delle letture; si applica solo la risposta dell'ultima avviata | `…_risposta_vecchia_non_ripresenta_la_proposta_approvata` | G30-02 |
| G30-03 | Media | Corretto | `tests/test_giro30.py`: matrice esatta di ore, regola, fonte e tipo di soglia delle quattro categorie | `test_giro30.py::test_g30_03_regole_e_fonti_delle_ore_formative` (passa anche su d2b4bce: vedi Arbitrato) | G30-03 |

## Trovati dall'autore cercando la stessa forma (§4.2)

Ho cercato le viste che hanno più scritture incompatibili sullo stesso dato.

1. **Condivisione: «Salva la cartella» e «Spegni la condivisione».** Durante il salvataggio, lo spegnimento poteva
   arrivare prima e il salvataggio più vecchio riattivava la condivisione. Ora sono serializzati e bloccano i comandi
   della vista. Test `test_g30_01_condivisione_spegni_non_si_sovrappone_a_salva` (rosso su d2b4bce), prova
   G30-01-condivisione.
2. **Altre letture concorrenti con ridisegno:**
   - le viste usano già la generazione (G24-01);
   - la verifica della cartella usa un numero progressivo (G25-02, G26-01);
   - la sincronizzazione usa `richiesteSync` (G23-02).
   Nessuna modifica.
3. **«Verifica» non è bloccata durante un'altra verifica:** è una lettura, già protetta dallo scarto delle risposte
   superate (G26-01). Bloccarla impedirebbe di correggere la cartella mentre si verifica. Vedi D-064.

## Test esistenti modificati

- Nessuno.

## Prove di discriminazione

- Nuove: G30-01, G30-01-condivisione, G30-02, G30-03.
  - G30-01 e G30-01-condivisione perturbano insieme due difese sovrapposte (comandi bloccati e turno unico); la nota
    è nel JSON.
- Riposizionata: G26-01.
- Il controllo `if (!occupato)` nel gestore di «Verifica» non ha un test né una prova dedicati: lo dichiaro come non
  sorvegliato da solo.
- Totale: 410 prove (406 + 4 nuove).

## Numeri

- Suite: 1180 test verdi su Linux (1176 + 1 in `tests/test_giro30.py` + 3 in `tests/test_ui.py`).
- Prove di discriminazione: 410, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- Invariati. Il testo primario degli artt. 5, 7–10, 13 e 14 del DM non è stato aperto dall'autore.

## Non eseguito

- Test su macOS per questo commit: dipende dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- Collaudo di livello C (H22–H25 comprese): da eseguire a cura del committente.
