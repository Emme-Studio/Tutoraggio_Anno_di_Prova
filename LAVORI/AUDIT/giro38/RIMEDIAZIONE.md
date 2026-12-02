# Rimediazione del giro 38 di audit

Base congelata: commit `991a428` (codice di `06b2bb3`). I test rossi sono stati eseguiti su `efa51da`, che registra
soltanto il pacchetto del giro 38 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto).

Rilievi ricevuti: 2 (Alto 1, Medio 1). Accettati: 2. Scartati: 0. Rimandati: 0.

Decisioni del committente:
- Nessuna nuova decisione necessaria (D-072). Il revisore indica come scelta funzionale ancora aperta «conservare il
  messaggio del ponte» oppure «annullare l'operazione quando si cambia vista», e raccomanda la prima. L'ho adottata
  perché non perde il risultato di un'operazione conclusa ed è reversibile.
- Invariante «I13» e precondizione di revisione nel server: in attesa della risposta del committente.
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (214 file).
- **E10:** entrambi i rilievi sono riprodotti con test rossi sul codice di 06b2bb3 (`ROSSO_SU_efa51da.txt`, worktree
  separato: 3 falliti, tutti per la ragione attesa).
- **Responsabilità:** G38-02 nasce da un'affermazione mia, non provata, nella rimediazione del giro 37. Il conteggio
  dei blocchi avrebbe chiuso «per costruzione» il caso di «Concludi». Non era vero: c'era una scrittura diretta di
  `disabled`, e la voce ridisegnata non apparteneva alla conclusione. G38-01 è un caso che non avevo esaminato.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su efa51da) | Prove di discriminazione |
|---|---|---|---|---|---|
| G38-01 | Media | Corretto | Il messaggio preparato si conserva per percorso, solo in memoria e finché il programma resta aperto. Va nella zona del ponte presente nella pagina (anche se la vista è stata ridisegnata); la vista del ponte, quando si apre o si ridisegna, mostra l'ultimo messaggio preparato, indicato come tale («con il subagente, l'istruzione e i documenti scelti allora»). Se il ponte di quel percorso non è aperto, un avviso dice dove trovarlo. Spegnere l'assistente cancella i messaggi conservati | `test_ui.py::test_g38_01_messaggio_del_ponte_non_si_perde_col_ridisegno`, `…_resta_nel_suo_percorso` | G38-01-memoria, G38-01-vista, G38-01-avviso, G38-01-percorso, G38-01-spegni |
| G38-02 | Alta | Corretto | La conclusione del primo avvio ha la chiave `avvio:<pid>`, che portano anche «Concludi», «Indietro» e tutte le voci della checklist, comprese quelle ridisegnate durante la conclusione. Un controllo può ora portare più chiavi. Chi decide se un controllo è attivo («Concludi» a checklist completa, «Avanti» dopo la verifica della cartella) passa da `impostaDisabilitato`, che durante un blocco aggiorna lo stato a cui il controllo tornerà invece di riattivarlo | `…_concludi_resta_bloccato_durante_la_conclusione` | G38-02-imposta, G38-02-voce, G38-02-chiave, G38-02-piu-chiavi |

## Proposta del revisore non adottata

Il revisore suggerisce, in più, di impedire «Concludi» mentre una voce si sta salvando. Non l'ho adottata, per tre
ragioni:

1. La completezza della checklist la decide il server al momento della conclusione.
2. I pulsanti di una voce possono solo risolverla (caricato, non disponibile, non pertinente), mai riaprirla:
   l'interfaccia chiede la nota dove `dominio.voce_risolta` la richiede. Un salvataggio in corso quindi non può rendere
   incompleta una checklist che il server ha già giudicato completa.
3. Con la correzione, durante la conclusione tutti i comandi restano bloccati, compresa la voce che finisce di
   salvarsi.

Se il committente preferisce la regola più restrittiva, si aggiunge senza toccare il resto.

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Scritture dirette di `disabled`:** in `app.js` erano 4. Tre riguardavano «Avanti» al passo della cartella, una
   «Concludi». Ora passano tutte da `impostaDisabilitato`. Restano dirette solo quelle dentro `blocca`/`sblocca`.
2. **Risultati che esistono solo nella pagina, scritti dopo un'attesa:**
   - esito della richiesta diretta: diventa un avviso se il riquadro non è più nella pagina (G36-01);
   - esito della verifica della cartella: rieseguibile. La vista ridisegnata riparte da «non verificata», con «Avanti»
     spento;
   - messaggio di uscita: il programma si chiude.

   Nessun'altra modifica.

## Test esistenti modificati

- Nessuno.

## Prove di discriminazione

- Nuove (9):
  - G38-01-memoria, G38-01-vista, G38-01-avviso, G38-01-percorso, G38-01-spegni;
  - G38-02-imposta, G38-02-voce, G38-02-chiave, G38-02-piu-chiavi.
- Riposizionate:
  - C13-ui, G24-04, G26-01 (nuove righe con `impostaDisabilitato` e `legaControllo`);
  - G36-02 (blocco del messaggio spostato in `mostraMessaggioPonte`).
- Totale: 442 prove (433 + 9 nuove).

## Numeri

- Suite: 1203 test verdi su Linux (1200 + 3 in `tests/test_ui.py`).
- Prove di discriminazione: 442, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- Messaggio del ponte: se la vista ridisegnata ha campi in corso di modifica, la rilettura non avviene (G34-01). Il
  messaggio va comunque nella zona del ponte presente nella pagina. Questo ramo non ha un test dedicato.
- Il rifiuto esplicito di una seconda conclusione o richiesta, se i comandi legati venissero aggirati, non ha un test
  dedicato (come al giro 37).

## Non eseguito

- Test su macOS e Windows per questo commit: dipende dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- Collaudo di livello C (H22–H31): da eseguire a cura del committente.
