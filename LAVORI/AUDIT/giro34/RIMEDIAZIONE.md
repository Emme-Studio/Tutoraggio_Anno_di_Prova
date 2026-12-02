# Rimediazione del giro 34 di audit

Base congelata: commit `99d55b0` (codice di `e5615a3`). I test rossi sono stati eseguiti su `2f5a3de`, che registra
soltanto il pacchetto del giro 34 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto).

Rilievi ricevuti: 2 (Alto 1, Medio 1). Accettati: 2. Scartati: 0. Rimandati: 0.

Decisioni del committente:
- Nessuna nuova decisione necessaria (D-068).
- Invariante «I13» e precondizione di revisione nel server: in attesa della risposta del committente.
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (202 file).
- **E10:** G34-01 è riprodotto con un test rosso sul codice di e5615a3 (`ROSSO_SU_2f5a3de.txt`, worktree separato).
  Il test G33-02 rafforzato (G34-02) è rosso anche lì: 2 falliti in tutto.
- **Responsabilità:** G34-01 viene da un'assunzione sbagliata in `aggiornaDopoScrittura`, che c'era già prima e che
  il meccanismo per chiave (giro 32–33) rendeva raggiungibile: la vista ridisegnata, bloccata durante l'operazione,
  tornava operativa con i dati vecchi. G34-02 è una lacuna del mio test G33-02.
- **Incidente:** la prima versione del test G34-01 passava anche sul codice congelato. Attendeva un messaggio già
  presente, quello del primo salvataggio, e il secondo salvataggio non era ancora avvenuto quando il test controllava
  il risultato. L'ho trovata con la verifica del rosso e ora il test attende esplicitamente il secondo salvataggio.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 2f5a3de) | Prove di discriminazione |
|---|---|---|---|---|---|
| G34-01 | Alta | Corretto | `rinfrescaVistaSuperata()`, chiamata da `aggiornaDopoScrittura` (stessa sezione con generazione diversa) e dalla fine di un'operazione con chiave (stesse condizioni). Ricostruisce la vista o, con campi in compilazione, avvisa | `test_ui.py::test_g34_01_vista_ridisegnata_durante_il_salvataggio_non_ripristina_il_valore_vecchio` | G34-01 |
| G34-02 | Media | Corretto | Test G33-02: verifica anche che il campo mostri il valore salvato | `test_ui.py::test_g33_02_…` (rafforzato) | G34-02 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Ogni scrittura che chiama `aggiornaDopoScrittura`** usava la stessa assunzione:
   - moduli di ore, giorni e punti;
   - finestra del compito;
   - documenti;
   - impostazioni;
   - chiave;
   - condivisione.

   Tutte ora rileggono la vista superata della stessa sezione. Il test copre Condivisione; per gli altri il punto di
   correzione è lo stesso.
2. **Operazioni con chiave che non passano da `aggiornaDopoScrittura`** (checklist, proposte, stato dei compiti):
   coperte dal controllo al termine di `bloccaDurante`.

## Test esistenti modificati

- `test_g33_02_vista_ridisegnata_durante_il_salvataggio_conserva_i_comandi`: aggiunta l'asserzione sul valore del
  campo, come richiesto da G34-02. Le asserzioni precedenti sono rimaste invariate.

## Prove di discriminazione

- Nuove: G34-01 e G34-02. Entrambe spengono `rinfrescaVistaSuperata`, che è chiamata nei due punti sovrapposti.
- Totale: 421 prove (419 + 2 nuove).

## Numeri

- Suite: 1190 test verdi su Linux (1189 + 1 in `tests/test_ui.py`).
- Prove di discriminazione: 421, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- Invariati.

## Non eseguito

- Test su macOS per questo commit: dipende dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- Collaudo di livello C (H22–H27): da eseguire a cura del committente.
