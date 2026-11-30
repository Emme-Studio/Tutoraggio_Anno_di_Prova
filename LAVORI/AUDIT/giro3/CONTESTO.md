# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 3 |
| Data di questa consegna | 2026-11-30 |
| Commit esaminato | `b5ea5d3` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 1426069 | `f9209d9822155fa8d7362328e06550bc68a3d64bcbaf14db7fdb6b403cba4ead` | artefatto principale: 84 file |
| `CONTESTO.md` | (questo file) | vedi MANIFEST lato autore | contesto |

## 2-bis. Tabella di ancoraggio (estratta programmaticamente dall'archivio)

Unità = file. Prima dell'esame granulare verifica il tuo elenco contro questa tabella su almeno
cinque punti distribuiti (primo, ultimo, e i confini fra le cartelle `docs/`, `tests/`, `tutorprova/`);
se il tuo conteggio diverge, fermati e ricalcola.

| N. | File | Righe | SHA-256 (primi 16) |
|---|---|---|---|
| 1 | `LAVORI/AUDIT/giro1/RIMEDIAZIONE.md` | 40 | dcbb0a8333f23ee9 |
| 2 | `LAVORI/AUDIT/giro1/RISPOSTA_CHATGPT.md` | 2573 | 14dbda3b4923e567 |
| 3 | `LAVORI/AUDIT/giro2/RIMEDIAZIONE.md` | 72 | a85f12fb95ee486d |
| 4 | `LAVORI/AUDIT/giro2/RISPOSTA_CHATGPT_SINTESI.md` | 56 | ce76cb14060f483a |
| 5 | `LAVORI/CI_EVIDENZE.md` | 23 | 743f5e68ac261410 |
| 6 | `LAVORI/DISCRIMINAZIONE.md` | 80 | e3a5eca49ef64913 |
| 7 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 8 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 9 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 10 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 11 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 12 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 13 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 14 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 15 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 16 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 17 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 18 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 19 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 20 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 21 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 22 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 23 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 24 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 25 | `tutorprova/ai/chiavi.py` | 92 | 3873143492f69938 |
| 26 | `tutorprova/ai/coordinatore.py` | 152 | 45cabbc1bc1b8de6 |
| 27 | `tutorprova/ai/ponte.py` | 64 | 51567ce5fd959c97 |
| 28 | `tutorprova/ai/proposte.py` | 248 | 3483c8ad39ebe5d1 |
| 29 | `tutorprova/ai/servizi.py` | 228 | 8696b6e8f0e4d53d |
| 30 | `tutorprova/ai/subagenti.py` | 313 | 73a4dc49caba0b04 |
| 31 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 32 | `tutorprova/config.py` | 100 | 1aaa09fa2f33d950 |
| 33 | `tutorprova/db.py` | 263 | edafa5b4f3ba88d0 |
| 34 | `tutorprova/documenti.py` | 294 | 1ef503b6bf4831d8 |
| 35 | `tutorprova/dominio.py` | 678 | 6f1f048f93b1bfca |
| 36 | `tutorprova/esporta.py` | 227 | f49f926bc19ef2a4 |
| 37 | `tutorprova/modello_nazionale.py` | 122 | 7f272d92e981907a |
| 38 | `tutorprova/rotte.py` | 531 | 93eb83f002d768d8 |
| 39 | `tutorprova/scambio.py` | 479 | c6a757e6399ebcfc |
| 40 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 41 | `tutorprova/static/app.js` | 925 | 2d2745f584bff9a2 |
| 42 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 43 | `tutorprova/static/stile.css` | 64 | 18c38654014dda6e |
| 44 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 45 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 46 | `tests/test_ai.py` | 823 | b8f56044c4083702 |
| 47 | `tests/test_api.py` | 590 | 4f2ddcd9d02744d5 |
| 48 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 49 | `tests/test_documenti.py` | 221 | c385eba221458e09 |
| 50 | `tests/test_dominio.py` | 327 | 6d18620feafc3b7e |
| 51 | `tests/test_esporta.py` | 263 | fefdd93609a2fd04 |
| 52 | `tests/test_modello.py` | 33 | 94746a4283974ef2 |
| 53 | `tests/test_scambio.py` | 558 | 2aab0becb4ae69d9 |
| 54 | `tests/test_ui.py` | 574 | 8c80ffa3820f31af |
| 55 | `docs/COLLAUDO_LIVELLO_C.md` | 85 | cb7cffde30d129f6 |
| 56 | `docs/CONTRATTO_DATI.md` | 163 | 877e0c1ae664f8cd |
| 57 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | 756713c2372d8d0f |
| 58 | `docs/DECISIONI.md` | 39 | e5323112dc115d31 |
| 59 | `docs/GUIDA_UTENTE.md` | 142 | 3785a7268ebba3fa |
| 60 | `docs/STATO.md` | 113 | b75f1a26731d1b38 |
| 61 | `docs/schermate/03_dati_percorso.jpg` | binario | a71af65bce38b967 |
| 62 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | ab2d682f2c69d08f |
| 63 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | 74212d9ec35ae713 |
| 64 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | de69ef70cc48db6c |
| 65 | `docs/schermate/09_assistente_proposta.jpg` | binario | 6879e0989a1bf970 |
| 66 | `docs/schermate/10_avviso_privacy.jpg` | binario | 41a41e0ef12a5d41 |
| 67 | `docs/schermate/12_ore.jpg` | binario | 6e1f7711e83204e9 |
| 68 | `docs/schermate/13_giorni.jpg` | binario | 3554e89bf115de7f |
| 69 | `docs/schermate/16_condivisione.jpg` | binario | be89e05bf8816850 |
| 70 | `docs/schermate/18_impostazioni.jpg` | binario | d90121789946aa08 |
| 71 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 72 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 73 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 74 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 75 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 76 | `strumenti/audit_contesto_modello.md` | 94 | 5cb7106da7ce04be |
| 77 | `strumenti/audit_prompt_modello.md` | 46 | 0d385325acc9e74b |
| 78 | `strumenti/pacchetto_audit.py` | 115 | 2169ed94632fa4e0 |
| 79 | `strumenti/prova_discriminazione.py` | 69 | 6c78ed50ec46f0d0 |
| 80 | `strumenti/prove_discriminazione.json` | 561 | db4c143fc1e10aca |
| 81 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 82 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 83 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 84 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 219 tests collected in 0.72s); la CI GitHub la esegue su Ubuntu, Windows e macOS
(`.github/workflows/ci.yml`) e compila gli eseguibili (`build.yml`).

**Evidenze allegate nell'archivio:** esiti della CI su Ubuntu, Windows e macOS per il commit del codice
(`LAVORI/CI_EVIDENZE.md`), esito integrale delle prove di discriminazione (`LAVORI/DISCRIMINAZIONE.md`),
schermate dell'interfaccia prese da Chromium con Playwright dai test UI (`docs/schermate/*.jpg`, utili per T5),
incarichi ed esiti dei subagenti (`LAVORI/*/`), risposte e rimediazioni dei giri di audit precedenti
(`LAVORI/AUDIT/giro*/`). Esclusi per dimensione: le schermate PNG citate in
`LAVORI/W2_rotte_interfaccia/INCARICO.md` (sostituite dalle schermate aggiornate in `docs/schermate/`).

**Limiti già dichiarati dall'autore (non ripresentarli come rilievi indipendenti; puoi contestarli se
ritieni la dichiarazione insufficiente):** servizi AI reali mai chiamati (solo server finti locali);
portachiavi reale provato solo in CI; nessun collaudo a occhio ancora eseguito
(`docs/COLLAUDO_LIVELLO_C.md`); licenza provvisoria da rivedere con un legale; le date annuali
dell'anno di prova non sono nel programma per scelta (D-015).

## 4. Criteri di accettazione

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I9 in
`docs/CONTRATTO_DATI.md` §2. Vanno verificati uno per uno **sul codice**, non sulla
documentazione. In aggiunta:

| # | Criterio | Come verificarlo |
|---|---|---|
| A1 | Ogni regola presentata come derivante dal DM 226/2022 corrisponde al testo del decreto (articolo e comma) | apri dal vivo il testo del DM 226 del 16/08/2022 e confronta `tutorprova/modello_nazionale.py` |
| A2 | Nessuna data annuale o dato di una scuola specifica inserito nel codice | ricerca testuale |
| A3 | Sicurezza locale: server solo su 127.0.0.1, protezione da richieste di altri siti (Host, Origin, intestazione), chiavi API mai su disco | leggere `server.py`, `avvio.py`, `ai/chiavi.py`, `config.py` |
| A4 | Ogni rifiuto all'utente ha un messaggio leggibile, mai un'azione muta | rotte, `dominio.py`, interfaccia |
| A5 | L'AI non crea mai dati senza approvazione esplicita una per una; le citazioni sono verificate dal codice | `ai/proposte.py`, `ai/coordinatore.py`, `ai/ponte.py` |
| A6 | Test che sorvegliano davvero ciò che dichiarano (un test che non può fallire è un difetto) | per i criteri principali indica una perturbazione del codice che il test NON intercetterebbe |

### 4-bis. Criteri di forma (codice e interfaccia)

| # | Criterio | Come verificarlo |
|---|---|---|
| F1 | Interfaccia interamente in italiano, nessun testo segnaposto o residuo di modello | ricerca testuale in `tutorprova/static/` |
| F2 | Nessuna risorsa esterna (CDN, font, script remoti): il programma lavora offline | ricerca di `http` in HTML/JS/CSS |
| F3 | Controlli disabilitati sempre accompagnati dalla spiegazione visibile | `app.js` |
| F4 | Riferimenti interni validi: ogni file citato dalla documentazione o dagli spec esiste | confronto con l'archivio |
| F5 | Nessun codice morto o duplicato evidente fra moduli | lettura |

Tolleranze: nessuna.

## 5. Regole di calibrazione (vedi PROMPT)

## 6. Tabella di rimediazione

## Tabella di rimediazione del giro 2 (commit esaminato 628a22d → commit corretto: vedi CONTESTO §1)

Arbitrato dell'autore, prima di entrare nel merito:

- **E2, identità dell'esame:** superato. Il revisore ha confrontato tutti gli 80 file del pacchetto (impronte
  e tabella di ancoraggio); i file, le funzioni e le righe che cita esistono e corrispondono.
- **E1:** non applicabile (12 rilievi nuovi, 2 Critici e 3 Alti).
- **E10, verifiche dichiarate:** ricontrollate dove possibile. G2-01, G2-02 e G2-05 **riprodotti
  dall'autore** con test indipendenti scritti prima della correzione (falliscono sulla versione esaminata:
  ogni prova di discriminazione G2-* riporta il codice al comportamento esaminato e osserva il rosso).
  G2-03 e G2-10 confermati per lettura del codice esaminato (`approva` chiamava `verifica_citazione` sulla
  sola `citazione`; `elimina_chiave` aveva `except Exception: pass`). **Non verificati indipendentemente**
  dall'autore: la documentazione di Ollama sui modelli cloud (G2-04) e il testo letterale dei commi del
  DM (G2-08), perché lo strumento di lettura delle pagine web richiede un permesso non concesso in
  questa sessione. Per G2-04 la correzione adottata è la più prudente e resta corretta anche se la
  dichiarazione del revisore fosse sbagliata; per G2-08 vedi la riga.

Ogni rilievo accolto ha almeno un test che fallisce sulla versione esaminata e una prova di
discriminazione in `strumenti/prove_discriminazione.json` (id nella colonna «Test / prova»). Esito delle
prove: `LAVORI/DISCRIMINAZIONE.md`.

### Nuovi rilievi G2-01 … G2-12

| # | Gravità | Correzione | Test / prova | Verifica del revisore |
|---|---|---|---|---|
| G2-01 | Critica | Regola unica `dominio.mese_nell_anno` (formato AAAA-MM, finestra settembre–agosto dell'anno del percorso) usata da inserimento, **riepilogo**, **scambio** (`_applica_gruppo` ignora il mese e lo dice negli avvisi) e **ripristino** (`valida_integrita`). Dopo un cambio d'anno i mesi estranei restano registrati ma **non contano** e l'interfaccia li elenca come esclusi. **Divergenza dichiarata dalla proposta del revisore** (bloccare il cambio d'anno): D-029, scelta contestabile | `test_g2_01_*` (dominio, scambio, UI); prove G2-01-riepilogo, G2-01-regola, G2-01-scambio, G2-01-ui | |
| G2-02 | Alta | (a) vincoli CHECK nello schema: anno `AAAA/AA` consecutivo; «non pertinente» su un obbligatorio richiede la nota; (b) `dominio.valida_integrita` riapplica le regole di dominio a tutto l'archivio (anni, mesi, checklist, avvio concluso con obbligatori irrisolti, definizioni dei compiti, ore) e il ripristino conferma la transazione solo se non trova violazioni; (c) `completa_avvio` usa `voce_risolta`, non più `esito is None`. Schema modificato sul posto: D-027 | `test_g2_02_*` (dominio, esporta); prove G2-02-ripristino, G2-02-vincolo-anno, G2-02-vincolo-checklist | |
| G2-03 | Alta | `verifica_complessiva` unica per creazione e approvazione: una risposta è «trovata» solo se **tutte** le citazioni lo sono; all'approvazione si riverificano tutte; citazioni e nota di verifica non si possono modificare in approvazione | `test_g2_03_riverifica_di_tutte_le_citazioni` (casi A e B del revisore); prove G2-03-tutte, G2-03-approva | |
| G2-04 | Critica | Ollama classificato «in rete»: avviso privacy obbligatorio anche con indirizzo locale, verificato anche dal server; etichetta del servizio e guida spiegano i modelli «cloud». L'indirizzo resta limitato al loopback (D-024). Rilevare la configurazione cloud di Ollama non è stato tentato (D-028) | `test_g2_04_ollama_richiede_l_avviso_privacy`; prova G2-04 | |
| G2-05 | Alta | Limite contato **per anno scolastico** in creazione e nel cambio d'anno; l'importazione di un percorso chiede la motivazione quando serve (campo nell'interfaccia e nell'API); il campo della deroga compare solo per l'anno già pieno; il pulsante «Nuovo percorso» non sparisce più con tre percorsi in totale (stessa forma del difetto, trovata dal test UI nuovo, §4.2) | `test_g2_05_*` (dominio, API, UI); prove G2-05-crea, G2-05-aggiorna, G2-05-importa, G2-05-ui-campo, G2-05-ui-pulsante | |
| G2-06 | Media | Natura «documento» solo se citazione verificata, data invariata, data nel brano **e** casella spuntata dall'utente («Confermo che la data è la scadenza di questo compito ed è scritta nel brano citato»); senza conferma «utente». La conferma non permette di sostituire la citazione | `test_g2_06_senza_conferma_la_data_e_dell_utente`, test UI dell'assistente; prove G2-06, R02 | |
| G2-07 | Media | Documenti senza pagine (Word, testo): nel messaggio all'AI il blocco è «[testo unico — per citarlo usa pagina 1]» e la regola lo spiega; copertura «testo unico»; nell'interfaccia «Citazione trovata nel testo unico» e «testo unico» al posto di «pagina 1». La chiave interna resta 1 (serve alla verifica delle citazioni) | `test_g2_07_testo_unico_senza_pagina`, test UI dell'assistente (`not_to_contain_text("a pagina 1")`); prova G2-07 | |
| G2-08 | Media | N11 → «art. 9 c. 1-2»; N07 → «art. 5 c. 1-2»; contratto «art. 5 c. 1-2: entro il secondo mese»; titolo di N22 riferito alle soglie individuali. **Accolto in forma prudente:** il revisore indica c. 2 per N11 e per il termine; l'autore non ha potuto rileggere il testo del DM in questa sessione e usa «c. 1-2», che comprende il comma indicato senza escludere il primo. Verifica letterale **non eseguita, rimandata** | nessun test automatico (testo); controllo di Livello C | |
| G2-09 | Bassa | Il pacchetto ora include le risposte e le rimediazioni dei giri precedenti (`LAVORI/AUDIT/giro*/RISPOSTA*.md`, `RIMEDIAZIONE.md`), così i riferimenti in STATO si risolvono; nell'incarico W2 una nota datata dice dove sono finite le schermate | questo pacchetto | |
| G2-10 | Media | `elimina_chiave` rilegge dopo la cancellazione: se la chiave è ancora leggibile o il portachiavi dà errore → 503 con istruzioni (Gestione credenziali / Accesso Portachiavi); senza portachiavi la chiave era solo in memoria ed è tolta | `test_g2_10_eliminazione_chiave_verificata`; prova G2-10 | |
| G2-11 | Media | `pacchetto_audit.py`: un'unica lista di file per il controllo git e per l'archivio (compresa `LAVORI`, esclusi i pacchetti generati dei giri); esce con errore se la raccolta di pytest fallisce, invece di riportare un conteggio | eseguito per generare questo pacchetto; nessun test automatico | |
| G2-12 | Bassa | Pulsante e stato del file con testi italiani dell'applicazione («Scegli il file…», «Nessun file scelto»), input accessibile da tastiera; schermate rigenerate con lingua di sistema italiana: il campo data mostra `gg/mm/aaaa` (il formato del campo data lo decide la lingua del sistema operativo, non il programma: su Windows/macOS in italiano è italiano) | `test_g2_12_niente_testi_inglesi_dei_controlli_file`; prova G2-12; schermate in `docs/schermate/` | |

### Rilievi del giro 1 indicati come parziali o in regressione

| # | Esito giro 2 | Chiuso da |
|---|---|---|
| R01 | Parziale | G2-01 |
| R02 | Parziale | G2-06 |
| R04 | Parziale | G2-05 |
| R05 | Parziale | G2-02 (vincolo CHECK, `valida_integrita`, `completa_avvio`) |
| R08 | Parziale | G2-02 |
| R09 | Parziale | G2-04 |
| R13 | Regressione | G2-03 |
| R14 | Parziale | G2-07 |

### Osservazioni non numerate

- **T7 (checklist del programma ≠ prescrizione del DM):** accolto. Nell'interfaccia (passo «Documenti
  della scuola») e nella guida: «Obbligatorio» vuol dire che il programma ne ha bisogno; non è un elenco
  prescritto dal DM 226/2022. Asserzione nel test UI del primo avvio.
- **R11, validazione dei tipi numerici:** accolto. `_intero` (niente 50,7 → 50, niente `True` → 1) per
  percentuale e giorni; `_numero` (niente NaN/infinito/booleani) per le ore. `test_g2_numeri_esatti_*`;
  prove G2-intero, G2-numero-finito.
- **Contratto e criteri:** contratto alla versione 2 (I10 «stesse regole su ogni canale», I11
  «provenienza delle date AI», mesi nell'anno, checklist, pagine NULL, Ollama); C12 e C13 riallineati.
- **D-019:** confermato il rinvio; compatibilità con `2023-06-01` **non certificata** finché non si fa
  una chiamata reale (collaudo di Livello C con chiave del committente).

### Trovati dall'autore durante la rimediazione (non dal revisore)

- Pulsante «Nuovo percorso» nascosto con tre percorsi in totale (G2-05, sopra).
- Interfaccia: messaggio «Scegli prima un file con il pulsante «Scegli file»» non più coerente con il
  pulsante rinominato; doppie parentesi nella copertura dei documenti («(testo estratto per intero
  (documento …))»); etichetta del file attaccata al pulsante; casella di conferma della data separata dal
  suo testo. Corretti; il test che fissava il testo con le doppie parentesi è stato aggiornato.


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
