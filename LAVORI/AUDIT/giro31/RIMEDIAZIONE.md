# Rimediazione del giro 31 di audit

Base congelata: commit `278a0f5` (codice di `331d029`). I test rossi sono stati eseguiti su `e8038d2`, che registra
soltanto il pacchetto del giro 31 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto).

Rilievi ricevuti: 2 (Alti 2). Accettati: 2. Scartati: 0. Rimandati: 0.

Decisioni del committente:
- Nessuna nuova decisione necessaria (D-065).
- Invariante «I13»: sottoposta al committente il 01/12, risposta in attesa.
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (192 file).
- **E10:** entrambi i rilievi sono riprodotti con test rossi sul codice di 331d029 (`ROSSO_SU_e8038d2.txt`, worktree
  separato: 4 falliti, uno dei quali è il test della stessa forma nello scadenzario).
- **Responsabilità:** i due difetti c'erano già prima. Al giro 30 la mia ricerca della stessa forma non li aveva
  trovati:
  - per G31-01 avevo controllato solo condivisione e passo 4;
  - per G31-02 avevo escluso le letture che non ridisegnano una vista.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su e8038d2) | Prove di discriminazione |
|---|---|---|---|---|---|
| G31-01 | Alta | Corretto | `chiavi.py`: `RLock` comune a salvataggio, lettura ed eliminazione. Interfaccia: salvataggio ed eliminazione bloccano insieme campo e pulsanti della chiave | `test_giro31.py::test_g31_01_eliminazione_non_annullata_…`, `test_ui.py::test_g31_01_elimina_chiave_…` | G31-01-portachiavi, G31-01-interfaccia, G28-02-chiave (riposizionata) |
| G31-02 | Alta | Corretto | `ricarica()`: numero progressivo e promessa dell'ultima richiesta; la risposta di una richiesta superata non si applica | `test_ui.py::test_g31_02_rilettura_vecchia_non_sovrascrive_lo_stato` | G31-02 |

## Trovati dall'autore cercando la stessa forma (§4.2)

Questa volta ho controllato ogni lettura che assegna dati usati poi per disegnare, e ogni coppia di scritture
incompatibili.

1. **Scadenzario, rilettura dei compiti** dopo un cambio di stato: una rilettura vecchia arrivata dopo ridisegnava
   la tabella con lo stato vecchio di un altro compito. Ora è ordinata.
   - Test `test_g31_02_rilettura_vecchia_dei_compiti_non_ridisegna` (rosso su e8038d2), prova G31-02-compiti.
   - G24-01-compiti è stata riposizionata.
2. **Scadenzario, selettore dello stato:** due cambi ravvicinati dello stesso compito potevano arrivare al server in
   ordine inverso. Ora il selettore resta bloccato, con il motivo visibile, finché il cambio non è salvato e
   riletto. Nessun test dedicato: il meccanismo è lo stesso di G28 e G29.
3. **Letture già ordinate:**
   - viste: generazione;
   - verifica della cartella: numero progressivo;
   - sincronizzazione: `richiesteSync`;
   - proposte: `ultimaLettura`;
   - checklist: ridisegno solo della voce salvata e blocco della voce.
4. **Scritture incompatibili già serializzate:**
   - passo 4;
   - condivisione;
   - approva e rifiuta;
   - chiave.

   Accensione e spegnimento dell'assistente e «Salva la scelta» scrivono campi diversi delle impostazioni, e la
   rilettura ora è ordinata. Nessuna modifica.

## Test esistenti modificati

- Nessuno.

## Prove di discriminazione

- Nuove: G31-01-portachiavi, G31-01-interfaccia, G31-02, G31-02-compiti.
- Riposizionate: G28-02-chiave, G24-01-compiti.
- Totale: 414 prove (410 + 4 nuove).

## Numeri

- Suite: 1184 test verdi su Linux (1180 + 1 in `tests/test_giro31.py` + 3 in `tests/test_ui.py`).
- Prove di discriminazione: 414, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Incidente di processo

Durante l'esecuzione della suite ho modificato `app.js` per la correzione dello scadenzario. Ho fermato la suite
prima che partissero le prove di discriminazione, quindi nessuna perturbazione è rimasta nel codice. Ho poi
riposizionato l'ancora G24-01-compiti e rieseguito tutto da capo.

## Limiti dichiarati

- Invariati.

## Non eseguito

- Test su macOS per questo commit: dipende dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- Collaudo di livello C (H22–H26 comprese): da eseguire a cura del committente.
