# Incarico W2 — Rotte HTTP e interfaccia utente

Leggi prima `LAVORI/REGOLE_COMUNI.md`, poi `docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`
(in particolare C05, C06, C09, C13, C30, C31, C32), e il codice di: `tutorprova/dominio.py`,
`tutorprova/documenti.py`, `tutorprova/esporta.py`, `tutorprova/scambio.py`, `tutorprova/ai/*`,
`tutorprova/server.py`, `tutorprova/avvio.py`. Usa le loro funzioni: **non** reimplementare regole
di dominio nelle rotte o in JavaScript (la proprietà per ruolo la decide `dominio`, l'interfaccia
mostra i flag `puo_cambiare_stato`/`motivo_stato`, `puo_modificare`/`motivo_modifica`).

## File tuoi (esclusivi)
- `tutorprova/rotte.py` (funzione `registra(app)`, già richiamata da `server.create_app`)
- `tutorprova/static/index.html`, `tutorprova/static/app.js`, `tutorprova/static/stile.css`
  (puoi aggiungere altri file sotto `tutorprova/static/`)
- `tests/test_api.py`, `tests/test_ui.py`
- `LAVORI/W2_rotte_interfaccia/`

## Rotte (JSON; ruolo dalla tabella profilo, mai dal client)
Le richieste che modificano dati richiedono l'intestazione `X-TutorProva: 1` (già imposta da
`server.py`): il JavaScript la invia sempre.

| Metodo e percorso | Funzione |
|---|---|
| GET `/api/stato` | profilo, percorsi, impostazioni pubbliche (ai_attiva, ai_servizio, ai_modello), versione, `APP_NAME` |
| POST `/api/profilo` | `dominio.imposta_profilo` |
| POST `/api/percorsi`; GET/PATCH `/api/percorsi/<pid>` | crea/leggi/aggiorna percorso |
| GET/POST `/api/percorsi/<pid>/compiti`; PATCH `/api/compiti/<cid>`; POST `/api/compiti/<cid>/stato` | compiti |
| GET/POST `/api/percorsi/<pid>/ore`; DELETE `/api/ore/<aid>` | attività orarie + contatore |
| GET `/api/percorsi/<pid>/giorni`; PUT `/api/percorsi/<pid>/giorni/<mese>` | giorni di servizio |
| GET/POST `/api/percorsi/<pid>/punti`; PATCH `/api/punti/<id>` | punti aperti |
| GET/POST `/api/percorsi/<pid>/checklist`; POST `/api/percorsi/<pid>/avvio-completato` | checklist di avvio (C13) |
| GET/POST(multipart: `tipo`, `file`) `/api/percorsi/<pid>/documenti`; DELETE `/api/documenti/<id>`; GET `/api/documenti/<id>/file` (scarica la copia interna) | documenti |
| POST `/api/verifica-cartella` `{cartella}` | esiste, è una cartella, è scrivibile (prova con file temporaneo poi rimosso) |
| POST `/api/percorsi/<pid>/sincronizza`; POST `/api/scambio/importa` `{cartella}` (cerca file `*.tpx.json` dell'altro ruolo e importa il percorso) | condivisione |
| GET `/api/percorsi/<pid>/esporta/xlsx`, `/esporta/ics`; GET `/api/backup`; POST `/api/ripristina` (multipart) | esportazioni (download con `Content-Disposition`) |
| GET/POST `/api/impostazioni`; GET `/api/chiavi` (solo presenza, mai il valore); POST/DELETE `/api/chiavi/<servizio>` | impostazioni AI |
| POST `/api/percorsi/<pid>/ai/esegui`; POST `/api/percorsi/<pid>/ai/ponte/prepara`; POST `/api/percorsi/<pid>/ai/ponte/importa`; GET `/api/percorsi/<pid>/ai/proposte`; POST `/api/proposte/<id>/approva` `{modifiche}`; POST `/api/proposte/<id>/rifiuta` | assistente |
| POST `/api/esci` | chiama `app.config["ARRESTO"]` se presente, altrimenti 501 con messaggio |

Errori: `ErroreDominio` → JSON `{errore}` con il codice dell'errore (già gestito da `server.py`);
eccezioni impreviste → 500 con messaggio generico in italiano e dettaglio nel registro, mai lo
stack nel browser.

## Interfaccia (italiano, HTML/CSS/JS senza librerie esterne né CDN: il programma lavora offline)
- **Primo avvio guidato** (C32): 1) ruolo e nome; 2) "Nuovo percorso" oppure "Ho ricevuto un
  percorso dal collega" (importa da cartella di scambio); 3) dati del percorso (anno, scuola, nomi,
  tipo di posto, classe di concorso, data di presa di servizio, percentuale orario); 4) cartella di
  scambio (campo testo con istruzioni su come copiare il percorso della cartella Drive/OneDrive da
  Esplora file o Finder, pulsante "Verifica"; si può saltare dichiarando che la condivisione resta
  spenta); 5) **documenti della scuola**: per ogni voce della checklist, carica il file oppure
  "Non disponibile — da richiedere a …" (campo obbligatorio) oppure "Non pertinente"; il pulsante
  "Concludi" resta disabilitato con l'elenco visibile di ciò che manca (C13, §4.5).
- **Scadenzario**: tabella con colonne come lo scadenzario del committente (N., Fase, Attività,
  Chi, Scadenza, Natura, Giorni mancanti, Stato, Modulo, Consegna a, Fonte, Note); colore della
  cella "Chi" per proprietario (tutor verde, neoassunto azzurro, entrambi arancione, scuola
  grigio) con legenda; filtri "Solo i miei", "Da fare", per fase; scadenze passate e entro 7 giorni
  evidenziate; "Natura" mostrata come etichetta (es. "stimata" in corsivo con spiegazione al
  passaggio del mouse); selettore di stato **attivo solo se** `puo_cambiare_stato`, altrimenti
  disabilitato con il `motivo_stato` visibile accanto (non solo tooltip) (C31); modifica e nuovo
  compito in una finestra con validazione mostrata in chiaro.
- **Ore**: contatore per categoria (barre con soglia e regola, es. "di norma 6"), elenco attività,
  aggiunta solo delle categorie del proprio ruolo (le altre visibili ma non selezionabili, con
  spiegazione).
- **Giorni**: tabella mensile modificabile solo dal neoassunto; riepilogo con soglie ridotte.
- **Documenti**: elenco con copertura del testo estratto (es. "testo estratto da 41 pagine su 43")
  e avvisi; caricamento e checklist.
- **Punti aperti**: elenco, nuovo, chiudi con risposta.
- **Condivisione**: stato (ultima scrittura e ultima lettura, esito dell'ultima sincronizzazione,
  avvisi), pulsante "Sincronizza ora"; sincronizzazione automatica all'apertura e ogni 5 minuti
  se la cartella è impostata (con indicazione visibile se fallisce).
- **Assistente AI**: se spento, spiegazione e interruttore; scelta del servizio (Ponte
  copia-incolla, OpenAI, Anthropic, Gemini gratuito, Ollama locale) e modello; inserimento della
  chiave (campo password, mai rimostrata); **avviso privacy** prima del primo uso con un servizio
  in rete ("il testo dei documenti scelti viene inviato a <servizio>"); richiesta libera + scelta
  dei documenti; per il ponte: "Prepara messaggio" (testo da copiare con pulsante Copia) e "Incolla
  la risposta"; elenco **proposte** con citazione e esito della verifica ("citazione trovata a
  pagina N" / "NON trovata nel documento"), pulsanti Approva (con possibilità di modificare i
  campi prima) e Rifiuta, una per volta.
- **Impostazioni**: esporta Excel, calendario .ics, backup, ripristino; pulsante "Chiudi il
  programma" (`/api/esci`); informazioni (nome, versione, editore, licenza).
- Accessibilità di base: etichette sui campi, contrasto sufficiente, navigazione da tastiera.
- Ogni azione che non può riuscire spiega perché (mai pulsanti muti: disciplina §4.5).

## Test
- `tests/test_api.py` (client di test Flask): C05, C06, C09, C13 a livello HTTP; C30 (Host estraneo
  → 403; Origin estraneo → 403; POST senza `X-TutorProva` → 403); upload multipart di un documento;
  download xlsx/ics/backup con intestazioni corrette; `/api/chiavi` non restituisce mai il valore.
- `tests/test_ui.py` (Playwright, Chromium headless): avvia il server con waitress su porta libera
  in un thread e cartella dati temporanea; C32 primo avvio completo dall'interfaccia (incluso un
  caricamento di file e una voce "non disponibile"); C31: cambio stato di un proprio compito dal
  selettore reale → visibile nella tabella; su compito altrui il selettore è `disabled` e la
  spiegazione è visibile; il pulsante "Concludi" disabilitato finché la checklist non è risolta;
  nessun errore nella console del browser durante i test (raccogli `page.on("console")`).
- Nota per i test UI: devono partire **dal controllo che l'utente usa** (disciplina §4.1), non
  chiamando direttamente l'API.

## Criterio di completamento
- File esistenti; suite completa verde dalla radice (`python3 -m pytest -q`).
- Prove di discriminazione per C05, C06, C09, C13, C30, C31 riportate in ESITO.md.
- Schermate PNG delle sezioni principali salvate in `LAVORI/W2_rotte_interfaccia/schermate/`
  *(nota del PM, 30/11/2026, dopo l'audit giro 2 G2-09: le schermate consegnate sono poi state
  convertite e spostate in `docs/schermate/`; questa cartella non esiste più)*
  (prese da Playwright) per il controllo visivo del PM.
- `LAVORI/W2_rotte_interfaccia/` contiene `INCARICO.md`, `ESITO.md`, la cartella `schermate/` e,
  solo se servito, `BLOCCHI.md`.
