# Rimediazione del giro 29 di audit

Base congelata: commit `e35bd4a` (codice di `0f07474`). I test rossi sono stati eseguiti su `8d911c3`, che registra
soltanto il pacchetto del giro 29 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto).

Rilievi ricevuti: 6 (Alti 3, Medi 2, Basso 1, difetto oggettivo). Accettati: 6. Scartati: 0. Rimandati: 0.

Decisioni del committente:
- Nessuna nuova decisione necessaria (D-063).
- Invariante «I13»: sottoposta al committente il 01/12, risposta in attesa.
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (184 file).
- **E10:** cinque rilievi su sei sono riprodotti con test rossi sul codice di 0f07474 (`ROSSO_SU_8d911c3.txt`,
  worktree separato: 6 falliti).
  - G29-06 non ha un test rosso a sé: sul codice vecchio il test G29-01 fallisce prima, per G29-01.
  - G29-06 è sorvegliato dalla prova di discriminazione G29-06, che toglie il messaggio e fa diventare rosso il test.
- **Responsabilità:** G29-01, -02, -03 e -06 sono difetti della mia correzione del giro 28. `bloccaDurante` riceveva
  solo la richiesta di scrittura, e i campi si riattivavano prima della rilettura e del ridisegno. G29-04 e G29-05
  c'erano già prima.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 8d911c3) | Prove di discriminazione |
|---|---|---|---|---|---|
| G29-01 | Alta | Corretto | Checklist: il blocco della voce comprende scrittura, rilettura e ridisegno (caricamento, non disponibile, non pertinente) | `test_ui.py::test_g29_01_checklist_bloccata_fino_al_ridisegno` | G29-01, G28-01 (riposizionata) |
| G29-02 | Alta | Corretto | Approva e Rifiuta: il blocco comprende la lettura e la sostituzione della proposta successiva | `…_proposta_bloccata_fino_alla_successiva` | G29-02 |
| G29-03 | Alta | Corretto | Passi 1–4 della procedura guidata: il blocco comprende la rilettura dello stato e il cambio di passo | `…_procedura_bloccata_fino_al_passo_successivo` | G29-03 |
| G29-04 | Media | Corretto | `subagenti.filtra_piano` restituisce l'avviso dello scarto, mostrato dal ponte e aggiunto agli errori del coordinatore | `test_giro29.py::…_ponte_…`, `test_ai.py::test_g29_04_coordinatore_…` | G29-04-ponte, -coordinatore |
| G29-05 | Media | Corretto | Le note del piano mostrano «titolo del compito: nota» (in alternativa «Compito non più presente nel percorso») | `test_ui.py::test_g29_05_note_del_piano_con_il_titolo_del_compito` | G29-05 |
| G29-06 | Bassa (oggettivo) | Corretto | `bloccaDurante` mostra accanto ai controlli bloccati «Salvataggio in corso: i campi si riattivano appena è finito.» (`role=status`) | Asserzioni in `test_g29_01_…` | G29-06 |

## Trovati dall'autore cercando la stessa forma (§4.2)

Ho riguardato ogni chiamata a `bloccaDurante` e ogni scrittura seguita da un'attesa.

1. **Passo 5 della procedura guidata** («Concludi»): durante la rilettura dello stato le voci della checklist erano
   modificabili, poi l'intera schermata veniva sostituita. Ora le voci e il pulsante restano bloccati fino al cambio
   di schermata. Nessun test dedicato: il meccanismo è lo stesso di G29-03.
2. **Passo 2 (importazione dal collega) e passi 1 e 4:** stesso rimedio di G29-03. Nessun test dedicato.
3. **Siti che ridisegnano subito, senza un'attesa dopo la scrittura:** chiave API, chiusura di un punto, finestra del
   compito. `mostraVista` sostituisce subito la vista con «Caricamento…» e la finestra si chiude in modo sincrono,
   quindi non c'è un intervallo in cui scrivere. Nessuna modifica.
4. **Siti protetti dalla revisione del giro 27** (impostazioni, accensione dell'assistente, moduli ore, giorni e
   punti): se l'utente scrive durante l'attesa, la vista non viene ridisegnata. Nessuna modifica.

## Test esistenti modificati

- Nessuno.

## Prove di discriminazione

- Nuove: G29-01, G29-02, G29-03, G29-04-ponte, G29-04-coordinatore, G29-05, G29-06.
- Riposizionata: G28-01, sul blocco che ora comprende scrittura e ridisegno.
- Totale: 406 prove (399 + 7 nuove).

## Numeri

- Suite: 1176 test verdi su Linux (1170 + 1 in `tests/test_giro29.py` + 1 in `tests/test_ai.py` + 4 in `tests/test_ui.py`).
- Prove di discriminazione: 406, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- Invariati, compreso il testo primario dell'art. 13 del DM: G28-04 è riscontrato solo su fonti secondarie.

## Non eseguito

- Test su macOS per questo commit: dipende dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- Collaudo di livello C (H22, H23 e H24 comprese): da eseguire a cura del committente.
