# Rimediazione del giro 33 di audit

Base congelata: commit `7a9ccfa` (codice di `2876cc6`). I test rossi sono stati eseguiti su `4dacdbe`, che registra
soltanto il pacchetto del giro 33 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto).

Rilievi ricevuti: 3 (Alti 2, Basso 1 oggettivo). Accettati: 3. Scartati: 0. Rimandati: 0.

Decisioni del committente:
- Nessuna nuova decisione necessaria (D-067).
- Invariante «I13» e precondizione di revisione nel server: in attesa della risposta del committente.
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (199 file).
- **E10:** i due Alti sono riprodotti con test rossi sul codice di 2876cc6 (`ROSSO_SU_4dacdbe.txt`, worktree
  separato: 2 falliti). G33-03 è riscontrato sul codice.
- **Responsabilità:** tutti e tre sono difetti miei del giro 32. I test di quel giro verificavano solo che non
  partisse una seconda richiesta. Il rifiuto della seconda operazione la impediva comunque, anche con il registro
  guasto, quindi la prova di discriminazione non poteva vedere il difetto.
- **Rimedio:** ho eliminato il registro in memoria. La chiave sta nell'attributo dell'elemento, e l'elenco dei
  controlli si legge dalla pagina al momento del blocco. Legare un controllo non lo sposta.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 4dacdbe) | Prove di discriminazione |
|---|---|---|---|---|---|
| G33-01 | Alta | Corretto | Attributo `data-chiave-op` e ricerca nella pagina all'avvio dell'operazione. Nessun elemento può essere perso prima di essere montato. Il rifiuto di una seconda operazione è esplicito | `test_ui.py::test_g33_01_salvataggio_della_scelta_blocca_tutti_i_comandi_dell_assistente`: verifica che i quattro comandi siano disabilitati e che un comando accettato non venga ignorato | G33-01 |
| G33-02 | Alta | Corretto | `legaControllo` non sposta il controllo. `legato` restituisce controllo e motivo da inserire insieme. `legaVista` lascia i controlli dove sono e mette il motivo in testa | `…_vista_ridisegnata_durante_il_salvataggio_conserva_i_comandi`: i comandi sono presenti e bloccati durante l'operazione, presenti e attivi dopo | G33-02 |
| G33-03 | Bassa | Corretto | `operazioneInCorso` usata dal controllo di `bloccaDurante` | (verifica statica: ora ha un chiamante) | — |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Tutti gli usi in linea del vecchio `legaControllo`** passano ora da `legato`:
   - selettore dello stato;
   - comandi dell'assistente;
   - risposta e chiusura di un punto;
   - scheda della proposta;
   - voce della checklist.

   Prima, a operazione attiva, spostavano l'elemento in un contenitore. Era corretto solo perché il chiamante
   inseriva il contenitore. Ora nessuna funzione di legame cambia la posizione di un elemento.
2. **Viste legate con `legaVista`:** passo 4, Condivisione, pannello della chiave. Erano colpite da G33-02. Il test
   copre Condivisione; per gli altri due il meccanismo è lo stesso.

## Test esistenti modificati

- Nessuno.

## Prove di discriminazione

- Nuove: G33-01 (riproduce il registro con un solo controllo), G33-02 (riproduce lo spostamento in un contenitore
  non inserito).
- Riposizionate: G32-01, G32-chiavi e, dopo l'esecuzione completa (418/419), G28-02-chiave. Quest'ultima non
  discriminava più perché `legaVista` lega anche il campo della chiave. È stata rieseguita e discrimina.
- Totale: 419 prove (417 + 2 nuove).

## Numeri

- Suite: 1189 test verdi su Linux (1187 + 2 in `tests/test_ui.py`).
- Prove di discriminazione: 419, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- Invariati (vedi giro 32).

## Non eseguito

- Test su macOS per questo commit: dipende dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- Collaudo di livello C (H22–H27): da eseguire a cura del committente.
