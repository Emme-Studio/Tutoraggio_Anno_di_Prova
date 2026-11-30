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
