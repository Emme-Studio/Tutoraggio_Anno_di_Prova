# Rimediazione del giro 37 di audit

Base congelata: commit `a0260cd` (codice di `d66dbd1`). I test rossi sono stati eseguiti su `d982e61`, che registra
soltanto il pacchetto del giro 37 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto).

Rilievi ricevuti: 3 (Alto 2, Medio 1). Accettati: 3. Scartati: 0. Rimandati: 0.

Decisioni del committente:
- Nessuna nuova decisione necessaria (D-071).
- Invariante «I13» e precondizione di revisione nel server: in attesa della risposta del committente.
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (211 file).
- **E10:** i tre rilievi sono riprodotti con test rossi sul codice di d66dbd1 (`ROSSO_SU_d982e61.txt`, worktree
  separato: 5 falliti, tutti per la ragione attesa).
- **Responsabilità:** i difetti li ho introdotti io al giro 36, con blocchi locali senza chiave. La rimediazione del
  giro 36 conteneva due affermazioni non provate:
  - «nessun test dedicato: il meccanismo è lo stesso di G36-02», detto della richiesta diretta;
  - «nessuna modifica», detto dell'importazione del ponte.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su d982e61) | Prove di discriminazione |
|---|---|---|---|---|---|
| G37-01 | Alta | Corretto | Le richieste all'assistente di un percorso hanno una chiave comune `assistente:<pid>`. La scheda della richiesta diretta è legata alla chiave (`legaVista`): ridisegnata durante una richiesta, nasce bloccata e con il motivo. Una seconda richiesta, se arriva comunque, è rifiutata con un avviso esplicito | `test_ui.py::test_g37_01_richiesta_diretta_bloccata_anche_nella_vista_ridisegnata` | G37-01, G37-01-vista |
| G37-02 | Alta | Corretto | Preparazione e importazione del ponte usano la stessa chiave: si escludono a vicenda, e ciascuna blocca tutti i comandi del ponte. In più, per tutta la classe (§4.2), `bloccaDurante` conta i blocchi su ogni controllo: un controllo torna come era prima del primo blocco solo quando finisce l'ultimo | `…_preparazione_e_importazione_del_ponte_si_escludono[importa]` e `[prepara]`; `…_blocchi_sovrapposti_si_contano` | G37-02-importa, G37-02-prepara, G37-02-conteggio |
| G37-03 | Media | Corretto | Con la chiave, la rilettura della vista superata già prevista in `bloccaDurante` (G34-01) si applica anche all'assistente: finita la richiesta, la sezione ridisegnata viene riletta e mostra la proposta. Un errore della richiesta ora fa fallire l'operazione, quindi non c'è rilettura né «Salvataggio completato» dopo un errore (G35-02) | `…_proposta_creata_compare_nella_vista_ridisegnata` | G37-03 |

## Trovati dall'autore cercando la stessa forma (§4.2)

Ho ripercorso tutte le 23 chiamate a `bloccaDurante` cercando controlli bloccati da due operazioni diverse senza
chiave comune.

1. **«Concludi» nel passo 5 del primo avvio:** blocca le voci della checklist, che hanno anche la chiave della voce.
   Se una voce si sta salvando mentre si preme «Concludi» e la conclusione finisce dopo con un errore, la vecchia
   regola poteva ridare alla voce uno stato intermedio. Il conteggio dei blocchi chiude il caso per costruzione. Non
   c'è un test dedicato all'interfaccia, perché il ridisegno della voce sostituisce l'elemento. Il meccanismo è
   provato da `test_g37_02_blocchi_sovrapposti_si_contano` e dalla prova G37-02-conteggio.
2. **Altre chiamate senza chiave:**
   - modulo del primo avvio (passi 1, 3 e 4): un'operazione per schermata, su tutti i campi;
   - finestra del compito: flag `salvando`;
   - avviso sulla privacy: flag `inCorso`/`annullato`.

   Nessun controllo è condiviso con un'altra operazione. Nessuna modifica.

## Test esistenti modificati

- Nessuno.

## Prove di discriminazione

- Nuove (6):
  - G37-01 e G37-01-vista;
  - G37-02-importa e G37-02-prepara;
  - G37-02-conteggio;
  - G37-03.
- Riposizionate:
  - G28-blocco e G33-01 (ancore della nuova `bloccaDurante`);
  - G36-01 (nuova riga dell'errore);
  - G28-02-ponte (si toglie anche la chiave dell'importazione);
  - G36-02 (si tolgono insieme elenco, chiave e scarto).
- G37-02-importa e G37-02-prepara: con il conteggio, togliere la sola chiave non lascia più comandi bloccati. La prova
  misura allora la mutua esclusione: il test asserisce che la seconda operazione non parte.
- Totale: 433 prove (427 + 6 nuove).

## Numeri

- Suite: 1200 test verdi su Linux (1195 + 5 in `tests/test_ui.py`).
- Prove di discriminazione: 433, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- Il rifiuto esplicito di una seconda richiesta all'assistente («Una richiesta all'assistente è ancora in corso…») non
  ha un test dedicato. Si raggiunge solo se i comandi legati vengono aggirati; nei test i comandi risultano bloccati.

## Non eseguito

- Test su macOS e Windows per questo commit: dipende dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- Collaudo di livello C (H22–H29): da eseguire a cura del committente.
