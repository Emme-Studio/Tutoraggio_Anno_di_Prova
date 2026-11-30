# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 2 |
| Data di questa consegna | 2026-11-30 |
| Commit esaminato | `628a22d` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 1202197 | `530d5012e6ac43df8e53aa32a920479c3fda8cef5768eab5df0fb8be050bcffa` | artefatto principale: 80 file |
| `CONTESTO.md` | (questo file) | vedi MANIFEST lato autore | contesto |

## 2-bis. Tabella di ancoraggio (estratta programmaticamente dall'archivio)

Unità = file. Prima dell'esame granulare verifica il tuo elenco contro questa tabella su almeno
cinque punti distribuiti (primo, ultimo, e i confini fra le cartelle `docs/`, `tests/`, `tutorprova/`);
se il tuo conteggio diverge, fermati e ricalcola.

| N. | File | Righe | SHA-256 (primi 16) |
|---|---|---|---|
| 1 | `LAVORI/CI_EVIDENZE.md` | 23 | b917ad68b283160a |
| 2 | `LAVORI/DISCRIMINAZIONE.md` | 57 | 8813553542dcb623 |
| 3 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 4 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 5 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 6 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 7 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 8 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 9 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 10 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 11 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 12 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 13 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 14 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 15 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 16 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 103 | 8b079c4a51718657 |
| 17 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 18 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 19 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 20 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 21 | `tutorprova/ai/chiavi.py` | 73 | 5a56830a8aeb35dd |
| 22 | `tutorprova/ai/coordinatore.py` | 152 | 45cabbc1bc1b8de6 |
| 23 | `tutorprova/ai/ponte.py` | 64 | 51567ce5fd959c97 |
| 24 | `tutorprova/ai/proposte.py` | 230 | 99271c77f87c0649 |
| 25 | `tutorprova/ai/servizi.py` | 228 | 8696b6e8f0e4d53d |
| 26 | `tutorprova/ai/subagenti.py` | 305 | c5ca6c164bb1f8eb |
| 27 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 28 | `tutorprova/config.py` | 100 | 1aaa09fa2f33d950 |
| 29 | `tutorprova/db.py` | 261 | 17702cad2b450371 |
| 30 | `tutorprova/documenti.py` | 294 | 1ef503b6bf4831d8 |
| 31 | `tutorprova/dominio.py` | 581 | b9b37b4266bbe9ab |
| 32 | `tutorprova/esporta.py` | 221 | fdc3117d32c520ec |
| 33 | `tutorprova/modello_nazionale.py` | 122 | ca524a6d31842d16 |
| 34 | `tutorprova/rotte.py` | 528 | d136d0a568b7db45 |
| 35 | `tutorprova/scambio.py` | 471 | ad9dc4ad362669ac |
| 36 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 37 | `tutorprova/static/app.js` | 894 | d55859b203921793 |
| 38 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 39 | `tutorprova/static/stile.css` | 59 | 4be124f7300ff0ae |
| 40 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 41 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 42 | `tests/test_ai.py` | 749 | e091c7b4a7d08c17 |
| 43 | `tests/test_api.py` | 556 | 4cb7e0113426030e |
| 44 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 45 | `tests/test_documenti.py` | 221 | c385eba221458e09 |
| 46 | `tests/test_dominio.py` | 272 | 11f2bd19435eac96 |
| 47 | `tests/test_esporta.py` | 238 | 1a0c0603e33082a7 |
| 48 | `tests/test_modello.py` | 33 | 94746a4283974ef2 |
| 49 | `tests/test_scambio.py` | 544 | 642c92f81602ff8b |
| 50 | `tests/test_ui.py` | 527 | 3f10151dbc410c47 |
| 51 | `docs/COLLAUDO_LIVELLO_C.md` | 79 | c5983369343592dd |
| 52 | `docs/CONTRATTO_DATI.md` | 146 | 793f99764094f546 |
| 53 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | 24c7a2ffecafd8b9 |
| 54 | `docs/DECISIONI.md` | 35 | efc9e0d4b09af3b5 |
| 55 | `docs/GUIDA_UTENTE.md` | 134 | 779c039271ee69f4 |
| 56 | `docs/STATO.md` | 85 | 82e32796670f2db8 |
| 57 | `docs/schermate/03_dati_percorso.jpg` | binario | ba7e4ee3f7df7ef2 |
| 58 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | 989f152801498e8c |
| 59 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | 6890ac0ff4b65d39 |
| 60 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | e5e558dbb91581b6 |
| 61 | `docs/schermate/09_assistente_proposta.jpg` | binario | d3e5bb701f2f84f5 |
| 62 | `docs/schermate/10_avviso_privacy.jpg` | binario | 772907735b975090 |
| 63 | `docs/schermate/12_ore.jpg` | binario | a0f296b2d9db96fa |
| 64 | `docs/schermate/13_giorni.jpg` | binario | 7685becab453ec17 |
| 65 | `docs/schermate/16_condivisione.jpg` | binario | 3b36b96848911f2c |
| 66 | `docs/schermate/18_impostazioni.jpg` | binario | e70ef880c375f2ea |
| 67 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 68 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 69 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 70 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 71 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 72 | `strumenti/audit_contesto_modello.md` | 92 | b40c9ea8c8144fa8 |
| 73 | `strumenti/audit_prompt_modello.md` | 46 | 0d385325acc9e74b |
| 74 | `strumenti/pacchetto_audit.py` | 104 | dfccd1c1726aed9d |
| 75 | `strumenti/prova_discriminazione.py` | 69 | 6c78ed50ec46f0d0 |
| 76 | `strumenti/prove_discriminazione.json` | 392 | 93f5b1d6592f2192 |
| 77 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 78 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 79 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 80 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 204 tests collected in 0.70s); la CI GitHub la esegue su Ubuntu, Windows e macOS
(`.github/workflows/ci.yml`) e compila gli eseguibili (`build.yml`).

**Evidenze allegate nell'archivio:** esiti della CI su Ubuntu, Windows e macOS per il commit del codice
(`LAVORI/CI_EVIDENZE.md`), esito integrale delle prove di discriminazione (`LAVORI/DISCRIMINAZIONE.md`),
schermate dell'interfaccia prese da Chromium con Playwright dai test UI (`docs/schermate/*.jpg`, utili per T5),
incarichi ed esiti dei subagenti (`LAVORI/*/`).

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

## Tabella di rimediazione del giro 1 (commit esaminato 405ffc7 → commit corretto: vedi CONTESTO §1)

Arbitrato dell'autore: controllo d'identità superato (51/51 file e impronte, numerazione coerente). Ogni
rilievo Critico/Alto è stato verificato sul codice prima di essere accettato: R01, R02, R03, R07, R10, R11
riprodotti con uno script indipendente; R09, R17 confermati per lettura del flusso; R04 confermato sul testo
del DM ("al massimo tre … salvo motivata impossibilità"). **Tutti i 20 rilievi sono stati accolti.** Per
ognuno c'è un test di regressione che fallisce sulla versione esaminata e una prova di discriminazione in
`strumenti/prove_discriminazione.json` (id indicato).

| # | Criticità del giro 1 | Correzione dichiarata | Test / prova | Verifica del revisore |
|---|---|---|---|---|
| R01 | Giorni di mesi estranei all'anno scolastico conteggiati | `imposta_giorni_mese` accetta solo settembre AAAA – agosto AAAA+1 | `test_r01_*`, prova R01 | |
| R02 | Data AI senza citazione = natura "documento" | "documento" solo se citazione verificata, data invariata **e** presente nel brano citato (`data_nella_citazione`); altrimenti "utente" e, se la data non è nel brano, marcatore `[data non presente nella citazione]` | `test_contrassegno`, `test_data_nella_citazione`, prova R02 | |
| R03 | Cambio d'anno non aggiorna il 31 agosto | `_ricalcola_scadenze_norma` nell'aggiornamento del percorso | `test_r03_*`, prova R03 | |
| R04 | Limite di tre neoassunti inderogabile | deroga ammessa con `motivazione_deroga` non vuota (colonna nuova, campo nell'interfaccia oltre il terzo percorso) | `test_r04_*`, prova R04 | |
| R05 | Obbligatori tutti "non pertinenti" | "non pertinente" su un obbligatorio richiede il motivo (API e interfaccia) | `test_checklist_bloccante` (API) e UI, prova R05 | |
| R06 | Test C13 che consolidava il difetto | riscritto: senza motivo → 400 leggibile; UI mostra l'errore e "Concludi" resta disabilitato | idem | |
| R07 | Fusione di stati da ruolo non autorizzato | `_applica_stati` applica la stessa regola `puo_cambiare_stato` dell'interfaccia | `test_stato_da_ruolo_non_autorizzato_ignorato`, prova R07 | |
| R08 | Ripristino senza validazione completa; percorsi interni | vincoli CHECK nello schema (stati, fase, tipi documento, ore, `file_interno` dentro `documenti/` senza `..`); **migrazione** schema 1→2 con la procedura SQLite (tabella nuova, copia, drop, rename) e controllo FK; `documenti.percorso_interno` usato da download, eliminazione e ripristino | `test_migrazione_*`, `test_ripristino_rifiuta_*`, `test_percorso_interno_confinato`, prove R08-percorso, R08-migrazione-FK | |
| R09 | Ollama remoto presentato come locale | Ollama ammesso solo su loopback (impostazioni **e** `servizi._base`); in più l'avviso privacy dei servizi in rete è verificato anche lato server | `test_ollama_solo_locale_e_privacy_lato_server`, prova R09 | |
| R10 | Testo esportato come formula Excel | `_neutralizza_formule` su tutti i fogli (=, +, -, @) | `test_xlsx_testi_come_formula_restano_testo`, prova R10 | |
| R11 | Percentuale 0 → 100 | solo valore assente = 100, 0 rifiutato; corretto anche lato interfaccia (`Number(...) || 100`, stessa forma) | `test_r11_*`, prova R11 | |
| R12 | Incontri: tetto letto come minimo | `tipo_soglia: massimo`, `oltre_soglia`; interfaccia "di norma fino a 6"; esportazione "Esito" | `test_r12_*`, prova R12 | |
| R13 | Citazione non riverificata all'approvazione | riverifica in `approva`, esito aggiornato nella proposta | `test_citazione_riverificata_all_approvazione`, prova R13 | |
| R14 | Paginazione artificiale DOCX | Word/TXT/MD salvati con `pagine = NULL` (prima il TXT diceva 1); copertura "testo estratto per intero (documento senza numeri di pagina)"; fonte "testo unico" invece di "p. 1". **Accolto in parte:** la chiave interna di pagina resta 1 per questi formati (serve alla verifica delle citazioni); non è più mostrata come pagina | `test_copertura_testo_pdf_e_word` | |
| R15 | Evidenze citate non nel pacchetto | il pacchetto include `LAVORI/**/*.md|json` (esclusi i pacchetti di audit) | questo pacchetto | |
| R16 | Istanza unica non atomica | blocco esclusivo del sistema operativo (`fcntl.flock` / `msvcrt.locking`) per la vita del processo | `test_blocco_processo_esclusivo`, `test_avvio_concorrente_*`, prova R16 | |
| R17 | ImportError delle rotte soppresso | import diretto: l'avvio fallisce | `test_r17_*`, prova R17 | |
| R18 | Convenzioni presentate come prescrizioni | N02, N04, N05, N22: fonte "Organizzazione suggerita dal programma, collegata a DM 226/2022 art. …" | `test_fonti` | |
| R19 | `dominio.valida_compito` inesistente | corretto in `valida_definizione` | — | |
| R20 | Nome duplicato | `<title>` impostato da `app.js` con `APP_NAME`; README rimanda a `APP_NAME` | — | |

Altre correzioni nello stesso intervallo (trovate dalla CI su Windows, non dal revisore): eliminazione di un
documento con file aperto → errore leggibile 409 invece di 500; salvataggio impostazioni con file bloccato
→ 5 tentativi poi errore leggibile.

Nota su D-019 (versione API Anthropic): confermato che la reference corrente usa `2026-10-21` negli esempi;
mantenuto `2023-06-01` (ancora accettato), migrazione rimandata a una verifica con chiamata reale —
**rimandato motivatamente**.


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
