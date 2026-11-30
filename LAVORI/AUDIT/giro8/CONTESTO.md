# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 8 |
| Data di questa consegna | 2026-11-30 |
| Commit esaminato | `9a46942` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 1730503 | `f6106ca0a333ce251f71a795ed2ccb1f989e44dafc471de9902da85e42d87752` | artefatto principale: 99 file |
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
| 15 | `LAVORI/CI_EVIDENZE.md` | 24 | 622c54d17dfc0511 |
| 16 | `LAVORI/DISCRIMINAZIONE.md` | 175 | ffdfdf1e791a6a7b |
| 17 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 18 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 19 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 20 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 21 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 22 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 23 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 24 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 25 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 26 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 27 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 28 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 29 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 30 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 31 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 32 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 33 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 34 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 35 | `tutorprova/ai/chiavi.py` | 97 | f8d98cedbd3ffb7b |
| 36 | `tutorprova/ai/coordinatore.py` | 154 | 6b065a5029d0b135 |
| 37 | `tutorprova/ai/ponte.py` | 64 | df2681504a393ad9 |
| 38 | `tutorprova/ai/proposte.py` | 268 | a95d7db430020c8b |
| 39 | `tutorprova/ai/servizi.py` | 254 | 05bf026e458eb07d |
| 40 | `tutorprova/ai/subagenti.py` | 322 | c26ca5fc9352f58c |
| 41 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 42 | `tutorprova/config.py` | 115 | 72ba4cff0075ac26 |
| 43 | `tutorprova/db.py` | 321 | ca70edf6a048be07 |
| 44 | `tutorprova/documenti.py` | 361 | 9e0ceb5f896db4ae |
| 45 | `tutorprova/dominio.py` | 1040 | 97d3b6f287badc48 |
| 46 | `tutorprova/esporta.py` | 275 | 6ab4cc3f2a10f7b3 |
| 47 | `tutorprova/modello_nazionale.py` | 124 | fcfaffedc09ebf8a |
| 48 | `tutorprova/rotte.py` | 573 | 20f6403bb9f3e09e |
| 49 | `tutorprova/scambio.py` | 621 | dd458c64766d5783 |
| 50 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 51 | `tutorprova/static/app.js` | 987 | 4251207dcf852752 |
| 52 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 53 | `tutorprova/static/stile.css` | 64 | 18c38654014dda6e |
| 54 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 55 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 56 | `tests/test_ai.py` | 869 | 5c87e0fbe468ebbd |
| 57 | `tests/test_api.py` | 691 | 4d17b22930e3434d |
| 58 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 59 | `tests/test_documenti.py` | 243 | 8e13aa4340c7e2b7 |
| 60 | `tests/test_dominio.py` | 342 | 9b29214c8632d633 |
| 61 | `tests/test_esporta.py` | 313 | 23aef0ca6b60063a |
| 62 | `tests/test_giro4.py` | 445 | 67622fdd52c83ed4 |
| 63 | `tests/test_giro5.py` | 345 | 6baf6109f2b3e44f |
| 64 | `tests/test_giro6.py` | 286 | 8768851c8572f115 |
| 65 | `tests/test_giro7.py` | 276 | 33bc658c98fb9584 |
| 66 | `tests/test_modello.py` | 40 | 6d57152694ef788e |
| 67 | `tests/test_scambio.py` | 725 | baef82b664199158 |
| 68 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 69 | `tests/test_ui.py` | 686 | 6c46911d1d1f908e |
| 70 | `docs/COLLAUDO_LIVELLO_C.md` | 101 | fbbc34e1a9727b94 |
| 71 | `docs/CONTRATTO_DATI.md` | 224 | eee1cf02f4ad7661 |
| 72 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | 6b0221502d27d87d |
| 73 | `docs/DECISIONI.md` | 49 | 89814b8ae5e96ddd |
| 74 | `docs/GUIDA_UTENTE.md` | 161 | 5a516cd87983d92c |
| 75 | `docs/STATO.md` | 243 | b11d5deb53485e55 |
| 76 | `docs/schermate/03_dati_percorso.jpg` | binario | 765835eaca354ab4 |
| 77 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | 0a74e56e1ed266d8 |
| 78 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | cbc0e0de1c210f6c |
| 79 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | 54740c20fdbd5e7e |
| 80 | `docs/schermate/09_assistente_proposta.jpg` | binario | 057e4c8c5d082882 |
| 81 | `docs/schermate/10_avviso_privacy.jpg` | binario | 07dad008871f9ddf |
| 82 | `docs/schermate/12_ore.jpg` | binario | ff813acceecf99d4 |
| 83 | `docs/schermate/13_giorni.jpg` | binario | 979dff5b8e8bf130 |
| 84 | `docs/schermate/16_condivisione.jpg` | binario | cf08b3a9a9f40edb |
| 85 | `docs/schermate/18_impostazioni.jpg` | binario | fa5266615c78f441 |
| 86 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 87 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 88 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 89 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 90 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 91 | `strumenti/audit_contesto_modello.md` | 94 | 9e7301de72dbb93f |
| 92 | `strumenti/audit_prompt_modello.md` | 46 | 22462d9d9ad48f89 |
| 93 | `strumenti/pacchetto_audit.py` | 120 | 331988dbbb5f3553 |
| 94 | `strumenti/prova_discriminazione.py` | 69 | 6c78ed50ec46f0d0 |
| 95 | `strumenti/prove_discriminazione.json` | 1362 | 76243f6ee2ae6cc2 |
| 96 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 97 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 98 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 99 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 363 tests collected in 0.38s); la CI GitHub la esegue su Ubuntu, Windows e macOS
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

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I12 (contratto dei dati v7) in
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

# Rimediazione del giro 7 di audit

Base congelata: commit `beec6d5` (codice di `5e2ef0b`, rev12). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 5 (Critici 2, Alti 1, Medi 2). Accettati: 5. Scartati: 0. Rimandati: 0.
Osservazione non contata dal revisore (fonti del modello non fissate da un test): accolta.
Decisioni del committente: nessuna necessaria (tutte tecniche, D-039).

## Arbitrato

- **E2:** superato (96/96 impronte; funzioni citate presenti nel commit inviato).
- **E10:** ogni rilievo riprodotto dall'autore con un test rosso sul codice di `beec6d5` per la ragione attesa
  (`tests/test_giro7.py`, più test dell'API e dell'interfaccia). G7-03, la cui propagazione al registro era dichiarata
  da lettura del codice, è riprodotto fino al registro (`test_api.py::test_g7_03_chiave_mai_nel_registro…`).

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su beec6d5) | Prove di discriminazione |
|---|---|---|---|---|---|
| G7-01 | Critica | Corretto | `_probante`: almeno 10 caratteri di cui 5 lettere o cifre, controllato sia sulla citazione normalizzata sia su quella senza trattini | `test_g7_01_citazione_vuota_dopo_normalizzazione` (4), `…_senza_lettere_ne_cifre`, `…_lunghezza_controllata_anche_senza_trattini`, `…_fino_al_compito_approvato`; protettivo `…_citazioni_vere_restano_trovate` | G7-01, G7-01-compito, G7-01-lettere, G7-01-dopo |
| G7-02 | Critica | Corretto | `subagenti._testo_documento` usa `dominio.limite_pagine_testo`; solo pagine con testo sono «incluse»; `pagine_senza_testo` e `testo_disponibile`; `dichiarazione_copertura` dice «nessun testo disponibile … NON è stato fornito»; «troncato» solo per il limite di caratteri; la copertura restituita porta la frase (`dichiarazione`) che l'interfaccia mostra. Stessa forma: la copertura dei documenti diceva «formato senza estrazione» per un PDF illeggibile | `test_g7_02_pdf_illeggibile_non_dichiarato_incluso`, `…_documenti_senza_testo` (Word vuoto, PDF scansionato, immagine), `…_pagina_senza_testo_non_contata_come_inclusa`, `test_api.py::test_copertura_testo_pdf_e_word`, `test_ui.py::test_assistente_ponte_fino_all_approvazione`; protettivo `…_word_intero_resta_dichiarato_intero` | G7-02-assente, G7-02-senza-testo, G7-02-incluse, G7-02-ui, G7-02-file-illeggibile |
| G7-03 | Alta | Corretto | `servizi.chiave_ammessa` (ASCII stampabile, senza spazi) al salvataggio (`chiavi.imposta_chiave`) e prima dell'invio; `ValueError`/`UnicodeError` della libreria HTTP → messaggio senza valori; gestore degli errori imprevisti: nel registro e nel log tipo, rotta e punti del codice (file, riga, funzione), mai il testo dell'eccezione né le righe di codice | `test_g7_03_chiave_con_caratteri_non_ammessi_rifiutata` (5), `…_chiave_gia_salvata_non_passa_nell_errore`, `…_intestazione_non_valida_dalla_libreria`, `test_api.py::test_g7_03_chiave_mai_nel_registro_ne_nella_risposta` | G7-03-chiave, G7-03-salvata, G7-03-libreria, G7-03-registro |
| G7-04 | Media | Corretto | `_controlla_cella`: un testo oltre 32 767 caratteri ferma l'esportazione con foglio, riga e colonna (Scadenzario e Punti aperti), prima di scrivere il file | `test_g7_04_testo_oltre_il_limite_di_excel` (titolo, note, punto); protettivo `…_testo_al_limite_esportato_intero` | G7-04, G7-04-punti |
| G7-05 | Media | Corretto | Controllo del tipo del nome del subagente in `valida_piano`, `ponte._sub`, `valida_uscita`. Stessa forma, trovata provando **tutti** gli ingressi dell'API con tipi inattesi: tipo della checklist, testi, fase e tipo di documento del compito, anno scolastico, cartella di scambio, campi dei punti aperti (regola unica `valida_punto` usata anche da scambio e ripristino) | `test_g7_05_tipo_subagente_non_valido_nel_piano` (6), `…_nel_ponte` (4), `…_testi_del_compito_devono_essere_testo` (20), `…_tipo_di_documento_non_hashable` (3), `…_punto_dallo_scambio_con_tipi_inattesi`, `test_api.py::test_g7_05_tipi_json_inattesi_mai_errore_imprevisto` | G7-05-piano, G7-05-ponte, G7-05-testi, G7-05-checklist, G7-05-punto, G7-05-api |
| (oss.) | — | Accolta | Le 24 fonti del modello fissate in una tabella del test, scritta fuori dal modello | `test_fonti_del_modello_fissate` | G7-fonti |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Tipi JSON inattesi in tutta l'API.** Un test nuovo invia a ogni rotta che riceve dati, per ognuno dei campi che il
   programma legge (75), liste, oggetti, null, booleani e numeri: sul commit `beec6d5` sette ingressi davano un errore
   imprevisto (500) oltre a quello del rilievo. Ora nessuno.
2. **Punti aperti dallo scambio con tipi inattesi**: una domanda `true` era inserita come intero senza che la barriera
   se ne accorgesse. Regola unica `valida_punto` per interfaccia, scambio e ripristino.
3. **Copertura «formato senza estrazione» per un PDF illeggibile** (stessa famiglia di G7-02): ora «nessun testo
   estratto (file illeggibile, protetto o senza testo)».
4. **Un test che fissava un comportamento ora vietato**: `test_errore_imprevisto_senza_stack` esigeva il testo
   dell'eccezione nel registro. Aggiornato con la decisione D-039 (c), dichiarata come scelta consapevole.
5. **Righe di codice nel registro**: anche la riga sorgente di un frame può contenere un valore letterale; il registro
   ora riporta solo file, riga e funzione.
6. **Codice morto**: tolta la funzione `pagineSu` di `app.js`, non più usata.
7. **Due difese che si coprono**: le prime prove G7-01 non discriminavano (la regola «lettere o cifre» copriva quella
   «dopo i trattini» e viceversa); aggiunto un test che separa le due e una prova che toglie l'intera regola.

## Numeri

- Suite: 363 test verdi su Linux (molti parametrizzati). Prove di discriminazione: 164 (142 + 22), esito in
  `LAVORI/DISCRIMINAZIONE.md`. Schermate rigenerate.

## Non eseguito

- Collaudo di livello C (righe nuove H15–H17): a carico del committente.


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
