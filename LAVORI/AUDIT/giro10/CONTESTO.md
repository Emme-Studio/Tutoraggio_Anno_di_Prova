# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 10 |
| Data di questa consegna | 2026-12-01 |
| Commit esaminato | `72a0188` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 1661947 | `0ad995bd85bab07178c18ed2977e96dc031801b7768d9f968519841194bdd3a1` | artefatto principale: 105 file |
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
| 5 | `LAVORI/AUDIT/giro3/RIMEDIAZIONE.md` | 60 | 5b8081e6a176d8a2 |
| 6 | `LAVORI/AUDIT/giro3/RISPOSTA_CHATGPT_SINTESI.md` | 51 | a90500e0fa43b87a |
| 7 | `LAVORI/AUDIT/giro4/RIMEDIAZIONE.md` | 54 | 7cc8992c73cf08ea |
| 8 | `LAVORI/AUDIT/giro4/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8ae190b74ecaad5c |
| 9 | `LAVORI/AUDIT/giro5/RIMEDIAZIONE.md` | 68 | 5ff2ea018441b2b0 |
| 10 | `LAVORI/AUDIT/giro5/RISPOSTA_CHATGPT_SINTESI.md` | 51 | 4d78d568dccd5d26 |
| 11 | `LAVORI/AUDIT/giro6/RIMEDIAZIONE.md` | 55 | bc88d9d9776fc376 |
| 12 | `LAVORI/AUDIT/giro6/RISPOSTA_CHATGPT_SINTESI.md` | 55 | dc30db1114802eaf |
| 13 | `LAVORI/AUDIT/giro7/RIMEDIAZIONE.md` | 51 | 0a157593a23c62b1 |
| 14 | `LAVORI/AUDIT/giro7/RISPOSTA_CHATGPT_SINTESI.md` | 47 | 70aed21e69c6e113 |
| 15 | `LAVORI/AUDIT/giro8/RIMEDIAZIONE.md` | 48 | d99c724cf0897531 |
| 16 | `LAVORI/AUDIT/giro8/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8c8d0b95ee521f95 |
| 17 | `LAVORI/AUDIT/giro9/RIMEDIAZIONE.md` | 69 | 5315132a26b6c00a |
| 18 | `LAVORI/AUDIT/giro9/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8f6cc4dadcb90607 |
| 19 | `LAVORI/CI_EVIDENZE.md` | 24 | b1ac46db77b303f4 |
| 20 | `LAVORI/DISCRIMINAZIONE.md` | 217 | 6fef74ce95ef72c5 |
| 21 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 22 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 23 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 24 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 25 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 26 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 27 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 28 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 29 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 30 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 31 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 32 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 33 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 34 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 35 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 36 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 37 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 38 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 39 | `tutorprova/ai/chiavi.py` | 97 | f8d98cedbd3ffb7b |
| 40 | `tutorprova/ai/coordinatore.py` | 154 | 6b065a5029d0b135 |
| 41 | `tutorprova/ai/ponte.py` | 64 | df2681504a393ad9 |
| 42 | `tutorprova/ai/proposte.py` | 278 | 2d0b74920c6b4800 |
| 43 | `tutorprova/ai/servizi.py` | 267 | 782ed00210df4791 |
| 44 | `tutorprova/ai/subagenti.py` | 328 | bb1a49da0732a51c |
| 45 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 46 | `tutorprova/config.py` | 115 | 72ba4cff0075ac26 |
| 47 | `tutorprova/db.py` | 321 | ca70edf6a048be07 |
| 48 | `tutorprova/documenti.py` | 379 | 60f4e56e303d3e89 |
| 49 | `tutorprova/dominio.py` | 1143 | a8e038f7205188b4 |
| 50 | `tutorprova/esporta.py` | 282 | a4f09d75827a6134 |
| 51 | `tutorprova/modello_nazionale.py` | 124 | fcfaffedc09ebf8a |
| 52 | `tutorprova/rotte.py` | 573 | ce479a0dc413cbea |
| 53 | `tutorprova/scambio.py` | 621 | 73028bc1ccb8ee0b |
| 54 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 55 | `tutorprova/static/app.js` | 991 | d5937ae3c9d4f296 |
| 56 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 57 | `tutorprova/static/stile.css` | 63 | 60132b8163dbb057 |
| 58 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 59 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 60 | `tests/test_ai.py` | 869 | 5c87e0fbe468ebbd |
| 61 | `tests/test_api.py` | 711 | e3f133026b7a0762 |
| 62 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 63 | `tests/test_documenti.py` | 243 | 8e13aa4340c7e2b7 |
| 64 | `tests/test_dominio.py` | 342 | 9b29214c8632d633 |
| 65 | `tests/test_esporta.py` | 313 | 23aef0ca6b60063a |
| 66 | `tests/test_giro4.py` | 445 | 67622fdd52c83ed4 |
| 67 | `tests/test_giro5.py` | 345 | 6baf6109f2b3e44f |
| 68 | `tests/test_giro6.py` | 286 | 8768851c8572f115 |
| 69 | `tests/test_giro7.py` | 279 | 4c6c13706b968fcd |
| 70 | `tests/test_giro8.py` | 240 | cbb51ea133b29f76 |
| 71 | `tests/test_giro9.py` | 438 | 67d839fcee34693d |
| 72 | `tests/test_modello.py` | 40 | 6d57152694ef788e |
| 73 | `tests/test_scambio.py` | 725 | baef82b664199158 |
| 74 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 75 | `tests/test_ui.py` | 713 | 1565c143ca659853 |
| 76 | `docs/COLLAUDO_LIVELLO_C.md` | 104 | 15c2e376ba0020e6 |
| 77 | `docs/CONTRATTO_DATI.md` | 241 | fa49dba848522a1e |
| 78 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | 6b0221502d27d87d |
| 79 | `docs/DECISIONI.md` | 51 | c4b3bcb3d932ba60 |
| 80 | `docs/GUIDA_UTENTE.md` | 162 | fea1bb87170d069d |
| 81 | `docs/STATO.md` | 294 | c1814c0a61f0b838 |
| 82 | `docs/schermate/03_dati_percorso.jpg` | binario | f3dbc4b4630b09f4 |
| 83 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | e4594cb7c6e7ed5e |
| 84 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | e69c9889e6434888 |
| 85 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | 9305c96170a9f493 |
| 86 | `docs/schermate/09_assistente_proposta.jpg` | binario | 4997f73f433d92c3 |
| 87 | `docs/schermate/10_avviso_privacy.jpg` | binario | f22c13d4e42506a2 |
| 88 | `docs/schermate/12_ore.jpg` | binario | 2b681df4f18d6cd9 |
| 89 | `docs/schermate/13_giorni.jpg` | binario | 92ff7470fea6a2d2 |
| 90 | `docs/schermate/16_condivisione.jpg` | binario | 404df4c13da9a4c9 |
| 91 | `docs/schermate/18_impostazioni.jpg` | binario | c80c22051732e06d |
| 92 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 93 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 94 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 95 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 96 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 97 | `strumenti/audit_contesto_modello.md` | 94 | 0063d4ab7a93bb6b |
| 98 | `strumenti/audit_prompt_modello.md` | 46 | c4b7b699612732f7 |
| 99 | `strumenti/pacchetto_audit.py` | 120 | 331988dbbb5f3553 |
| 100 | `strumenti/prova_discriminazione.py` | 78 | a0b89baa5e008a13 |
| 101 | `strumenti/prove_discriminazione.json` | 1722 | d24f191080f4d9d8 |
| 102 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 103 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 104 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 105 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 437 tests collected in 0.34s); la CI GitHub la esegue su Ubuntu, Windows e macOS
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

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I12 (contratto dei dati v9) in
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

# Rimediazione del giro 9 di audit

Base congelata: commit `dec1457` (codice di `2c57023`, rev14). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 10 (Critici 0, Alti 3, Medi 5, Bassi oggettivi 2). Accettati: 10. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria (tutte tecniche, D-041).

## Arbitrato

- **E2:** superato (102/102 impronte; funzioni e righe citate presenti nel commit inviato con il contenuto descritto).
- **E10:** ogni rilievo di codice riprodotto dall'autore con un test rosso sul codice di `dec1457`, per la ragione
  attesa: `tests/test_giro9.py` eseguito prima di ogni correzione, 26 falliti e 8 protettivi passati
  (`ROSSO_SU_dec1457.txt`; il commit `55e2169` aggiunge solo il pacchetto di audit, il codice è quello di `dec1457`).
  G9-07 verificato calcolando le scadenze del modello. **G9-10: la fonte «art. 14 c. 6» è quella già registrata nel
  modello nazionale per N24; il testo del decreto non è stato riletto dall'autore in questo giro.**

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su dec1457) | Prove di discriminazione |
|---|---|---|---|---|---|
| G9-01 | Alta | Corretto | `dominio.valida_flag` (0, 1 o booleano JSON; "false", 2, 1.0, liste si rifiutano) in `modifica_compito`, nello scambio (compito, attività, giorni) e nel controllo d'integrità (compito). Stessa forma (§4.2): `codice_modello` e `ordine` dei compiti ricevuti dallo scambio si validano (`valida_codice_modello`, `valida_ordine`: prima una lista dava un errore imprevisto e 1.5 diventava 1) anche nel ripristino | `test_g9_01_modifica_compito_flag_non_valido` (6), matrice API, `test_g9_01_03_05_06_matrice_scambio`, `test_g9_matrice_ripristino`; protettivo `…_flag_validi` | G9-01-dominio, G9-01-regola, G9-01-api, G9-01-scambio-compito, G9-01-scambio-attivita, G9-01-scambio-giorni, G9-01-ripristino, G9-01-codice-ordine-scambio, G9-01-codice-ordine-ripristino |
| G9-02 | Alta | Corretto | `dominio.valida_testo` (testo o assente; tipo, caratteri, spazi ai bordi; eventualmente obbligatorio), regola unica per profilo, percorso (testi e motivazione), compito, attività, punto aperto, checklist. Nel dominio non resta nessun `(x or "").strip()` su un valore ricevuto (lo verifica un test). Matrice API con corpo valido e un solo campo mutato: 400 con messaggio e archivio invariato (confronto canonico): 446 casi da 16 corpi di base su 9 rotte; un test protettivo controlla che ogni corpo di base sia accettato | `test_g9_02_matrice_api_corpo_valido_un_campo_mutato`, `test_g9_02_regole_uniche_dichiarate`; protettivo `test_g9_02_i_corpi_di_base_sono_validi` | G9-02-tipo, G9-02-profilo |
| G9-03 | Media | Corretto | Descrizione delle attività e nota della checklist passano da `valida_testo` (API e scambio); nel ripristino il controllo d'integrità accetta solo testi canonici (`testo_canonico`) per profilo, motivazione della deroga, cartella di scambio, testi dei compiti (anche spazi ai bordi), attività, checklist, nome dei documenti | matrice API, matrice scambio, matrice ripristino | G9-03-controllo, G9-03-attivita-api, G9-03-checklist-api, G9-03-attivita-scambio, G9-03-attivita-ripristino, G9-03-checklist-ripristino, G9-03-profilo-ripristino, G9-03-motivazione-ripristino |
| G9-04 | Alta | Corretto | `dominio.valida_file_interno`: il file è sempre «documenti/<id del documento>_<nome>» (unico per costruzione, quindi senza indice UNIQUE né modifica dello schema: scelta in D-041), controllato nel ripristino; l'eliminazione verifica forma e unicità prima di spostare il file e non sovrascrive mai un file in quarantena. Stessa forma (§4.2): un nome come «verbale..finale.txt» produceva un file interno con «..» e il caricamento falliva sul vincolo dello schema | `test_g9_04_ripristino_rifiuta_file_interno_condiviso`, `…_di_altro_documento` (3), `…_eliminazione_non_tocca_il_file_di_un_altro_documento`, `…_nome_con_punti_consecutivi_si_carica` | G9-04-ripristino, G9-04-regola, G9-04-elimina (le due difese dell'eliminazione si coprono: tolte insieme), G9-04-punti |
| G9-05 | Media | Corretto | `_data`: formato esatto `[0-9]{4}-[0-9]{2}-[0-9]{2}` prima di `date.fromisoformat` | `test_g9_05_data_solo_aaaa_mm_gg` (5), matrici API e scambio; protettivo `…_data_valida_resta_ammessa` | G9-05, G9-05-api |
| G9-06 | Media | Corretto | `RE_CONTROLLO` comprende surrogati isolati, U+FFFE, U+FFFF; messaggio aggiornato («caratteri non ammessi (invisibili o di controllo)», anche nelle esportazioni). I surrogati isolati davano inoltre un **errore imprevisto** (SQLite non li sa codificare: 500 su ogni rotta di testo) e, in un file di scambio alterato, un errore di codifica nel calcolo dell'impronta: l'impronta si calcola con `surrogatepass` (identica per ogni testo valido) e il testo si rifiuta con la regola dei testi. Il nome originale di un documento segue la stessa regola (`nome_file_valido`, una per caricamento e ripristino) | `test_g9_06_non_caratteri_e_surrogati_rifiutati` (4), matrici; protettivi `…_testo_normale_e_emoji_ammessi`, `…_esportazione_dopo_ogni_testo_ammesso` | G9-06, G9-06-hash, G9-06-nome-file |
| G9-07 | Media | Corretto | Collaudo C1: N06 e N07 al 31/10/2026 «stimata», N24 al 31/08/2027 «norma», gli altri 21 senza data (presa di servizio 01/09/2026); H15: per il Word la frase effettiva del ponte («testo unico …; testo letto da corpo, tabelle, …; note e commenti esclusi») | `test_g9_07_collaudo_c1_e_h15` | — |
| G9-08 | Media | Corretto | Etichetta «Google Gemini (piano gratuito disponibile; limiti e costi li decide Google)»; guida utente: il piano gratuito ha limiti e condizioni decisi da Google, oltre si paga al fornitore | `test_g9_08_gemini_senza_promessa_di_gratuita` | G9-08 |
| G9-09 | Bassa (oggettivo) | Corretto | Tolta `INIZI_FORMULA` | `test_g9_09_nessuna_costante_inutilizzata_in_esporta` | — |
| G9-10 | Bassa (oggettivo) | Corretto (vedi arbitrato) | CONTRATTO_DATI e docstring del dominio: «termine previsto dall'art. 14, comma 6, del DM 226/2022; natura «norma»» | `test_g9_10_termine_dell_art_14_non_di_norma` | — |

Indicazione del revisore sul test «per proprietà»: affiancato (non sostituito) dalle tre matrici Entità × Campo ×
Canale × Tipo non valido. Il test del giro 7/8 resta perché copre tutte le rotte con tutti i campi letti (anche quelli
non elencati nelle matrici); le matrici verificano la proprietà (400 e archivio invariato) dove il vecchio test
verificava solo l'assenza del 500.

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Surrogati isolati**: non accettati in silenzio come U+FFFE, ma causa di un errore imprevisto (500) su ogni rotta
   che scrive un testo e nella lettura di un file di scambio alterato.
2. **Codice del modello e ordine dei compiti dallo scambio**: `int(r.get("ordine") or 0)` troncava 1.5 e dava un
   errore imprevisto con "x"; un codice del modello di tipo lista dava un errore imprevisto nel calcolo della
   scadenza.
3. **Nome dei documenti con «..»**: caricamento impossibile (vincolo dello schema).
4. **Spazi ai bordi nei testi persistenti**: il ripristino accettava testi che il programma non scrive mai così
   (titolo « x »); ora li rifiuta come valori non canonici.
5. **Quarantena**: uno spostamento verso un nome già presente avrebbe sovrascritto il file precedente; ora il nome si
   rende unico.

## Test esistenti modificati

- `test_giro8.py` (5 punti) e `test_giro7.py` (1 punto): cambiato solo il testo atteso del messaggio, perché G9-06
  chiedeva di aggiornarlo («caratteri non ammessi» invece di «caratteri di controllo»; «Il campo «domanda» deve essere
  un testo» dalla regola unica). La proprietà verificata è la stessa.
- `strumenti/prove_discriminazione.json`: 8 prove dei giri precedenti riposizionate sulle righe nuove (il codice del
  loro criterio è passato alle regole uniche), ciascuna con una nota; G8-03-dominio e G6-07-nome perturbano ora la
  regola condivisa, perché le difese ora si coprono a vicenda.

## Numeri

- Suite: 437 test verdi su Linux (403 + 34 nuovi). Le tre matrici contano come tre test ma eseguono 446 casi (API),
  115 (scambio) e 35 (ripristino; 32 eseguiti, i 3 con testo vuoto ammesso sono saltati).
- Prove di discriminazione: 206 (177 + 29 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.
- CI e collaudo di livello C: vedi `docs/STATO.md`.

## Non eseguito

- Rilettura personale del testo dell'art. 14 c. 6 e dell'art. 5 del DM 226/2022 (G9-10, G8-08).
- Collaudo di livello C (righe C1 e H15 corrette): a carico del committente.


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
