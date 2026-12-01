# Rimediazione del giro 24 di audit

Base congelata: commit `9e2cdb5` (codice di `9760116`, rev29). Revisore: ChatGPT (sforzo Alto; primo invio bloccato
dalla piattaforma, secondo invio identico). Giro di verifica.
Rilievi ricevuti: 5 (Critici 1, Alti 2, Medi 1, Bassi 1). Accettati: 5. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna nuova necessaria (correzioni tecniche, D-057). Restano aperte, del committente:
Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (162/162 file; SHA-256, dimensione e CRC dell'archivio).
- **E10:** tutti e cinque riprodotti nel browser con test rossi sul codice di 9760116 (`ROSSO_SU_6e29949.txt`, in un
  worktree separato di 6e29949 con la versione finale dei test nuovi: 7 falliti, 2 passati protettivi).
- **Precisazione su G24-01 (vista):** la risposta tardiva sostituisce la vista solo quando si cambia vista dal menu
  (stesso contenitore); cambiando percorso il programma ridisegna la pagina e la vista vecchia resta staccata. Il
  danno visibile cambiando percorso veniva dalla raccolta globale `S.compiti`, sovrascritta dalla risposta tardiva e
  usata dai filtri della vista nuova. Entrambe le forme sono coperte da un test.
- **Indicazione strutturale accolta:** operazioni asincrone legate al percorso e alla vista che le hanno avviate;
  passi del primo avvio decisi dalle proprietà salvate del percorso (`puo_modificare_dati`, cartella salvata).
- **Responsabilità:** G24-03 è una regressione introdotta dall'autore con la correzione G23-01 (campo della deroga
  nascosto per ogni percorso già creato); G24-01, G24-02, G24-04 sono difetti originari dell'interfaccia; G24-05
  originario della vista dei giorni.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 6e29949) | Prove di discriminazione |
|---|---|---|---|---|---|
| G24-01 | Critica | Corretto | `mostraVista`: numero di generazione, percorso e vista catturati; si mostra solo la risposta ancora attuale. `vistaScadenzario`: compiti e percorso in variabili proprie (`S.compiti` tolto); `rigaCompito` ricarica i compiti della propria vista | `test_ui.py::test_g24_01_risposta_tardiva_di_un_altro_percorso`, `…_di_un_altra_vista` | G24-01, -compiti |
| G24-02 | Alta | Corretto | `spegniCondivisione(pid)`: PATCH della cartella vuota, invalidazione della sincronizzazione in corso, esito tolto; «Salta» la usa se una cartella è salvata; il passo 4 mostra la cartella salvata | `test_ui.py::test_g24_02_salta_spegne_davvero_la_condivisione` | G24-02, -cartella |
| G24-03 | Alta | Corretto | Interfaccia: campo della motivazione visibile anche correggendo il percorso, se l'anno cambia e nel nuovo anno ce ne sono già tre (senza contare questo), inviato con la PATCH. Dominio: `aggiorna_percorso` usa (e salva) la motivazione inviata con il cambio d'anno | `test_ui.py::test_g24_03_motivazione_della_deroga_cambiando_anno`, `test_giro24.py::test_g24_03_cambio_anno_con_la_motivazione`; protettivi `…_senza_motivazione_nessuna_modifica`, `…_motivazione_senza_cambio_d_anno_ignorata` | G24-03, -campo, -invio |
| G24-04 | Media | Corretto | «Indietro» nei passi 4 e 5 solo se `percorso().puo_modificare_dati` (dal server) | `test_ui.py::test_g24_04_percorso_ricevuto_dopo_un_riavvio` | G24-04 |
| G24-05 | Bassa | Corretto | Mesi della vista dei giorni con l'anno a quattro cifre | `test_ui.py::test_g24_05_mesi_di_un_anno_sotto_il_1000` (registra anche il mese) | G24-05 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Spegnimento dalla sezione Condivisione:** dopo l'`await` usava `S.pid` corrente per togliere l'esito; ora usa
   la stessa `spegniCondivisione(pid)` con il percorso del clic, e invalida una sincronizzazione in corso.
2. **Altri gestori con `S.pid` dopo un `await`** (lettura di `app.js`, 34 occorrenze di `S.pid` dopo la correzione): gli altri leggono
   `S.pid` al clic, prima dell'attesa, o richiamano `mostraVista`, che ora scarta da sé le risposte non più attuali.
   Non ho applicato la cattura del percorso a ogni gestore (motivo in D-057).

## Test esistenti modificati

- Nessuno. (I test nuovi del giro sono in `tests/test_giro24.py` e in coda a `tests/test_ui.py`.)

## Prove di discriminazione ritirate o riposizionate

- Nessuna ritirata.
- Riposizionate (la riga perturbata è cambiata con G24-03): G2-05-aggiorna, G2-05-ui-campo.

## Numeri

- Suite: 1141 test verdi su Linux (1132 + 3 in `tests/test_giro24.py` + 6 in `tests/test_ui.py`).
- Prove di discriminazione: 371 (362 + 9 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- Invariati rispetto al giro 23.

## Non eseguito

- Collaudo di livello C: a carico del committente.
