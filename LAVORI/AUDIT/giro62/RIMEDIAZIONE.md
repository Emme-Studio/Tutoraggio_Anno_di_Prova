# Rimediazione del giro 62 di audit

**Base congelata:** commit `2728a7a`, cioè il codice di `0d68e25` (rev68) più le evidenze CI.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 1 (Alto condizionato, oggettivo). Accettato 1, scartati 0, rimandati 0.

**Decisioni del committente:** nessuna nuova per il codice. Percorso: «vai avanti con i giri fino a domani alle 14».

## Arbitrato

- **E2: superato** (`chiavi.py` riga 194: `_SESSIONE.pop` prima del blocco get/delete/get e dei due 503; `app.js`:
  nessuna rilettura nel ramo d'errore di «Elimina la chiave»).
- **E10:** esito dei test sul commit congelato (`ROSSO_SU_2728a7a.txt`, worktree separato): 6 test, 4 falliti
  per la ragione attesa (dopo il 503 la chiave in uso è la vecchia; l'API non trova più la chiave di sessione;
  l'interfaccia continua a dire «Una chiave è salvata» senza rileggere), 2 protettivi verdi (eliminazione riuscita;
  portachiavi non raggiungibile con l'avviso del giro 60).
- **G62-01 viene dall'ordine delle operazioni che ho scritto al giro 2 (G2-10)** e che le correzioni dei giri 58–61
  non avevano toccato.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 2728a7a) | Prove di discriminazione |
|---|---|---|---|---|---|
| G62-01 | Alta (cond.) | Corretto | `_elimina` toglie la chiave della sessione solo se l'eliminazione dal portachiavi è verificata, oppure con l'avviso del portachiavi non raggiungibile (`_kr()` None o `NoKeyringError`). Nei due 503 la chiave della sessione resta in uso e il messaggio lo dice (`_nota_sessione`). Interfaccia: `rileggiDopoErrore(c)` dopo un errore di «Elimina la chiave» rilegge la sezione se l'utente non sta scrivendo, altrimenti avvisa che lo stato potrebbe essere cambiato (niente «Salvataggio completato») | `test_giro62.py::test_g62_01_eliminazione_fallita_non_cambia_la_chiave_in_uso[eccezione]` e `[ignora]`; `…_rotta_delete_fallita_lascia_la_chiave_di_sessione`; `test_ui.py::test_g62_01_eliminazione_fallita_rilegge_lo_stato`; protettivi `…_eliminazione_riuscita_toglie_tutto`, `…_senza_portachiavi_toglie_la_sessione_con_l_avviso` | G62-01-ordine, G62-01-eccezione, G62-01-nota, G62-01-interfaccia, G62-01-rilettura |

## Cercando la stessa forma (§4.2)

- **Salvataggio:** `imposta_chiave` toglie la chiave della sessione solo dopo un salvataggio verificato (G59-02);
  nessuna modifica prima di un passo che può fallire.
- **Altri gestori dell'interfaccia con un errore dopo una scrittura parziale:** la regola D-069 (b) rilegge solo
  se l'operazione è riuscita; per le scritture nell'archivio una transazione fallita non lascia modifiche (D-092…D-094),
  quindi lì non serve rileggere. Il portachiavi non è transazionale: per questo la rilettura sull'errore riguarda
  solo l'eliminazione della chiave.

## Test esistenti modificati

- `tests/test_ui.py`, fixture `pagina`: nuovo attributo `stati_attesi` (codici HTTP che un test provoca di proposito,
  qui 503), sul modello di `rifiuti_attesi` che ammette solo i 4xx. Nessun test esistente cambia comportamento.

## Alternativa non adottata

- Bloccare ogni chiave dopo un'eliminazione fallita (proposta che il revisore stesso non introduce: richiede uno
  stato nuovo e lascerebbe l'utente senza assistente anche se la chiave di sessione è valida). Se il committente la
  preferisce, è una scelta di comportamento da decidere.

## Prove di discriminazione

- Nuove: 5. Riposizionate: 0. Totale: 631 prove (626 + 5). Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- Portachiavi reali non eseguiti qui (cancellazione negata, ignorata o «cancella e poi non legge» sono simulate).

## Non eseguito

- **Collaudo di livello C**, a cura del committente (voci proposte nei giri 59–62).
