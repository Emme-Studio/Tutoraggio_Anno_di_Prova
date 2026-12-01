# Criteri di accettazione — v1

> Tipo di documento: **decisione presa**. Scritti **prima** dell'implementazione (§6.2). Per ogni
> criterio: il test che lo sorveglia e la **prova di discriminazione** già progettata (la
> perturbazione del codice di produzione che deve farlo diventare rosso). Livelli: A automatico
> ovunque, B automatico su Windows/macOS in CI, C occhio umano (lista in `COLLAUDO_LIVELLO_C.md`).

| ID | Criterio | Liv. | Test | Perturbazione che deve dare rosso |
|---|---|---|---|---|
| C01 | Il modello nazionale contiene le 4 categorie orarie con i valori del DM: incontri 6 (di norma), laboratori 12, peer to peer ≥12, online 20; totale 50 | A | `test_modello.py::test_ore_nazionali` | cambiare 20→15 in `modello_nazionale.py` |
| C02 | Ogni compito del modello nazionale ha fonte non vuota con riferimento all'articolo del DM | A | `test_modello.py::test_fonti` | svuotare la fonte di un compito |
| C03 | I1: nessuna scadenza senza natura; nessuna natura senza scadenza | A | `test_dominio.py::test_i1_*` | rimuovere la validazione in `dominio.valida_definizione` |
| C04 | Scadenza stimata del bilancio iniziale = presa di servizio + 2 mesi − 1 giorno (D-016), natura `stimata`; si ricalcola se cambia la presa di servizio, ma non tocca scadenze di natura `documento`/`utente` | A | `test_dominio.py::test_scadenza_bilancio` | usare +1 mese |
| C05 | I3: ogni cambio di stato non consentito è rifiutato con messaggio esplicito, a livello API HTTP | A | `test_api.py::test_stato_non_consentito` | togliere il controllo di proprietà in `dominio.cambia_stato` |
| C06 | I4: modifica della definizione da parte del ruolo non creatore rifiutata con messaggio | A | `test_api.py::test_definizione_altrui` | togliere il controllo in `dominio.modifica_compito` |
| C07 | Stato complessivo di un compito `entrambi` secondo la tabella del contratto §1.3 | A | `test_dominio.py::test_stato_complessivo` | restituire `fatto` se uno dei due è `fatto` |
| C08 | Contatore ore: somma per categoria e totale; avvisi distinti per le soglie minime (laboratori, peer to peer, online), per il monte ore complessivo di 50 e per il superamento del tetto ordinario di 6 ore degli incontri (non un minimo) — riscritto dopo l'audit giro 3 | A | `test_dominio.py::test_contatore_ore` | contare due volte la categoria peer |
| C09 | I5: attività oraria di categoria altrui rifiutata | A | `test_api.py::test_ore_altrui` | togliere il controllo |
| C10 | Giorni di servizio: soglie 180/120 ridotte con percentuale orario, arrotondate per eccesso | A | `test_dominio.py::test_soglie_giorni` | arrotondare per difetto |
| C11 | I7: il caricamento di un documento non modifica l'originale; la copia ha lo stesso sha256 | A | `test_documenti.py::test_originale_intatto` | scrivere nel file sorgente |
| C12 | Estrazione testo da PDF e DOCX con copertura dichiarata: pagine per i PDF; per Word/testo "testo unico" senza pagine (v2) | A | `test_documenti.py::test_estrazione_*` | dichiarare sempre copertura completa |
| C13 | Checklist di avvio: ogni tipo obbligatorio deve essere caricato, **o** "non disponibile" con a chi chiederlo, **o** "non pertinente" con il motivo (v2); il primo avvio non si chiude con voci non risolte, da qualunque canale vengano i dati | A | `test_api.py::test_checklist_bloccante` | far passare la checklist con voci vuote |
| C14 | I8: file di scambio con hash alterato rifiutato e nessun dato applicato | A | `test_scambio.py::test_hash_alterato` | saltare la verifica dell'hash |
| C15 | I9: fusione idempotente (due applicazioni = una) | A | `test_scambio.py::test_idempotenza` | incrementare una revisione in fusione |
| C16 | I9: commutatività: tutor→neo→tutor e neo→tutor→neo convergono allo stesso stato | A | `test_scambio.py::test_convergenza` | far vincere sempre il file letto per ultimo |
| C17 | Lo scambio non sovrascrive mai i dati del proprio ruolo | A | `test_scambio.py::test_dati_propri_protetti` | applicare anche i gruppi propri |
| C18 | Scrittura atomica del file di scambio (nessun file troncato visibile) | A | `test_scambio.py::test_scrittura_atomica` | scrivere direttamente sul nome finale |
| C19 | Esportazione xlsx: una riga per compito, colonne previste, colore per proprietario | A | `test_esporta.py::test_xlsx` | omettere la colonna fonte |
| C20 | Esportazione .ics: un evento per compito con scadenza, nessuno per scadenze nulle | A | `test_esporta.py::test_ics` | includere i compiti senza data |
| C21 | Backup e ripristino JSON: il ripristino riproduce lo stesso archivio (confronto canonico) | A | `test_esporta.py::test_backup_roundtrip` | omettere i punti aperti dal backup |
| C22 | I6: nessuna proposta AI diventa compito senza approvazione; approvazione una per una | A | `test_ai.py::test_nessun_effetto_senza_approvazione` | creare il compito alla ricezione |
| C23 | Verifica citazione: testo citato cercato nel testo estratto della pagina indicata (normalizzando spazi); esito `trovata`/`non_trovata` (D-058: `trovata` vuol dire «presente nel testo letto», mai mostrato come verifica) | A | `test_ai.py::test_verifica_citazione` | restituire sempre `trovata` |
| C24 | I6: approvazione di proposta non verificata → fonte con `[citazione non verificata]` | A | `test_ai.py::test_contrassegno` | omettere il contrassegno |
| C25 | Coordinatore: un piano che nomina un subagente inesistente è rifiutato con messaggio | A | `test_ai.py::test_piano_subagente_ignoto` | eseguire il piano senza validarlo |
| C26 | Ogni provider (OpenAI, Anthropic, Gemini, Ollama) costruisce la richiesta corretta ed estrae il testo dalla risposta: provato contro un **server finto locale** (non contro i servizi reali — dichiarato) | A | `test_ai.py::test_provider_*` | sbagliare il campo della risposta |
| C27 | Ponte copia-incolla: il messaggio generato contiene istruzioni, schema JSON e la copertura dei documenti; la risposta incollata non valida produce errore leggibile | A | `test_ai.py::test_ponte_*` | accettare JSON non valido |
| C28 | Assistente spento di default; con assistente spento nessuna chiamata di rete è possibile | A | `test_ai.py::test_spento_default` | abilitarlo di default |
| C29 | Chiave API mai scritta su disco in chiaro; senza portachiavi vale solo per la sessione con avviso | A | `test_ai.py::test_chiave_non_su_disco` | scrivere la chiave nel file di configurazione |
| C30 | Server in ascolto solo su 127.0.0.1; richieste con Host/Origin estranei rifiutate (protezione da siti web malevoli che chiamano l'API locale) | A | `test_api.py::test_host_origin` | accettare qualsiasi Origin |
| C31 | Interfaccia: dal pulsante reale, cambio stato di un proprio compito si vede nella tabella; su un compito altrui il controllo è disabilitato **con spiegazione visibile** | A | `test_ui.py::test_*` (Playwright) | rimuovere `disabled`/spiegazione |
| C32 | Primo avvio guidato completo dall'interfaccia: ruolo, percorso, documenti, cartella di scambio | A | `test_ui.py::test_primo_avvio` | — (flusso end-to-end) |
| C33 | La suite automatica gira su Windows e macOS reali | B | workflow `ci.yml` | — (esito allegato) |
| C34 | L'eseguibile impacchettato si avvia e risponde a `/api/salute` (`--autotest`) su Windows e macOS | B | workflow `build.yml` | — |
| C35 | Installazione e uso reale secondo lista chiusa, prima Windows poi macOS | C | `COLLAUDO_LIVELLO_C.md` | — |

Soglie decise prima: nessuna soglia statistica nella v1. Copertura di codice: **non** usata come
criterio (misura ciò che è eseguito, non ciò che è verificato).
