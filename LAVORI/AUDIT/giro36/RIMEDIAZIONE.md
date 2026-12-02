# Rimediazione del giro 36 di audit

Base congelata: commit `8bbf6e5` (codice di `0894693`). I test rossi sono stati eseguiti su `bff08fa`, che registra
soltanto il pacchetto del giro 36 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto).

Rilievi ricevuti: 2 (Alto 1, Medio 1). Accettati: 2. Scartati: 0. Rimandati: 0.

Decisioni del committente:
- Nessuna nuova decisione necessaria (D-070).
- Invariante «I13» e precondizione di revisione nel server: in attesa della risposta del committente.
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (208 file).
- **E10:** entrambi i rilievi sono riprodotti con test rossi sul codice di 0894693 (`ROSSO_SU_bff08fa.txt`, worktree
  separato: 2 falliti).
- **Responsabilità:** i difetti c'erano già prima. Sono la stessa forma di G30-02 e G35-02, che la mia ricerca dei
  giri precedenti non aveva esteso all'assistente: avevo cercato lo schema testuale `errore.textContent`, non tutti
  i punti in cui un'attesa finisce scrivendo nella pagina.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su bff08fa) | Prove di discriminazione |
|---|---|---|---|---|---|
| G36-01 | Media | Corretto | Richiesta diretta: errore mostrato con `mostraErrore`, quindi visibile come avviso se la sezione è cambiata. L'esito e gli errori parziali (`r.errori`) diventano avvisi nello stesso caso | `test_ui.py::test_g36_01_errore_dell_assistente_visibile_dopo_cambio_di_sezione` | G36-01 |
| G36-02 | Alta | Corretto | «Prepara messaggio»: servizio, istruzione, documenti e pulsante bloccati durante la preparazione; numero progressivo delle preparazioni, si mostra solo l'ultima | `…_preparazione_vecchia_non_sostituisce_la_recente` | G36-02 |

## Trovati dall'autore cercando la stessa forma (§4.2)

Ho ripercorso ogni `await` dell'interfaccia seguito da una scrittura nella pagina, invece di cercare uno schema
testuale.

1. **Richiesta diretta all'assistente:** due richieste potevano essere in corso insieme e il riquadro mostrava quella
   arrivata per ultima. Ora c'è una richiesta per volta, con i comandi bloccati e il motivo visibile. Nessun test
   dedicato: il meccanismo è lo stesso di G36-02.
2. **Importazione del ponte:** campo e pulsante erano già bloccati (G28-02), gli avvisi sono globali. Nessuna
   modifica.
3. **Copia del messaggio del ponte:** è un'operazione locale, senza attese verso il server. Nessuna modifica.
4. **Altri `await` seguiti da scritture nella pagina** sono coperti dalle discipline dei giri 27–35:
   - generazione della vista;
   - letture ordinate;
   - operazioni con chiave;
   - `mostraErrore`.

## Test esistenti modificati

- Nessuno.

## Prove di discriminazione

- Nuove: G36-01, G36-02. G36-02 perturba insieme le due difese sovrapposte (blocco e scarto della preparazione
  superata).
- Totale: 427 prove (425 + 2 nuove).

## Numeri

- Suite: 1195 test verdi su Linux (1193 + 2 in `tests/test_ui.py`).
- Prove di discriminazione: 427, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- Invariati.

## Non eseguito

- Test su macOS per questo commit: dipende dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- Collaudo di livello C (H22–H28): da eseguire a cura del committente.
