# Rimediazione del giro 35 di audit

Base congelata: commit `e92ba9f` (codice di `ca9b2c4`). I test rossi sono stati eseguiti su `e032207`, che registra
soltanto il pacchetto del giro 35 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto).

Rilievi ricevuti: 2 (Alto 1, Medio 1). Accettati: 2. Scartati: 0. Rimandati: 0.

Decisioni del committente:
- Nessuna nuova decisione necessaria (D-069).
- Invariante «I13» e precondizione di revisione nel server: in attesa della risposta del committente.
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (205 file).
- **E10:** entrambi i rilievi sono riprodotti con test rossi sul codice di ca9b2c4 (`ROSSO_SU_e032207.txt`,
  worktree separato: 3 falliti, uno è il test della stessa forma sulla finestra del compito).
- **Responsabilità:**
  - G35-02 è un difetto della mia correzione del giro 34: la rilettura della vista era eseguita nel `finally`.
  - G35-01 c'era già prima.
- **Incidente:** una prima versione dell'asserzione di G35-02 passava anche sul codice congelato. È stata sostituita
  con un controllo esplicito del testo prima di registrare l'esito.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su e032207) | Prove di discriminazione |
|---|---|---|---|---|---|
| G35-01 | Alta | Corretto | Avviso sulla privacy: «Continua» blocca anche «Annulla» per tutto il salvataggio del consenso; Esc è intercettato; se la finestra è stata annullata la prosecuzione non parte | `test_ui.py::test_g35_01_annulla_dopo_continua_non_invia_all_assistente` | G35-01 |
| G35-02 | Media | Corretto | `bloccaDurante` rilegge la vista superata (e annuncia il salvataggio) solo se l'operazione è riuscita | `…_scrittura_rifiutata_non_annuncia_il_salvataggio` | G35-02 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Finestra «Nuovo compito» / «Modifica compito»:** Esc la chiudeva durante il salvataggio, che proseguiva. Ora
   Esc è ignorato mentre si salva. Test `test_g35_01_esc_non_chiude_la_finestra_del_compito_durante_il_salvataggio`
   (rosso su e032207), prova G35-01-dialogo. Le finestre del programma sono due, avviso e compito: entrambe coperte.
2. **Errori scritti in un riquadro non più nella pagina:** riproducendo G35-02, l'errore della voce della checklist
   finiva nel riquadro della voce vecchia, sostituita dal ridisegno, e l'utente non vedeva il rifiuto.
   - Ora `mostraErrore` lo mostra anche come avviso se il riquadro non è più nella pagina.
   - Applicato ai 14 punti che scrivono un errore in un riquadro locale dopo un'attesa, e al ripristino del backup.
   - Asserzione nel test G35-02, prova G35-02-errore.
3. **Altri `finally` con azioni da successo:** ho controllato gli altri `finally` (`bloccaDurante`, operazioni del
   passo 4 e della condivisione, avviso sulla privacy). Ripristinano solo lo stato dei controlli. Nessuna modifica.

## Test esistenti modificati

- Nessuno.

## Prove di discriminazione

- Nuove: G35-01 (tre difese sovrapposte perturbate insieme), G35-01-dialogo, G35-02, G35-02-errore.
- Totale: 425 prove (421 + 4 nuove).

## Numeri

- Suite: 1193 test verdi su Linux (1190 + 3 in `tests/test_ui.py`).
- Prove di discriminazione: 425, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- Invariati.

## Non eseguito

- Test su macOS per questo commit: dipende dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- Collaudo di livello C (H22–H28): da eseguire a cura del committente.
