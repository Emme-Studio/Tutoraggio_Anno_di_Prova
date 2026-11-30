# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 6 |
| Data di questa consegna | 2026-11-30 |
| Commit esaminato | `96190be` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 1491058 | `d9665de5ee2a86fd707c09564dfff0f7325ea84dd744efb31885a5e894332c72` | artefatto principale: 93 file |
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
| 11 | `LAVORI/CI_EVIDENZE.md` | 22 | dc16f4685944d80c |
| 12 | `LAVORI/DISCRIMINAZIONE.md` | 137 | 568b0686ce1f6c19 |
| 13 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 14 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 15 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 16 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 17 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 18 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 19 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 20 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 21 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 22 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 23 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 24 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 25 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 26 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 27 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 28 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 29 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 30 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 31 | `tutorprova/ai/chiavi.py` | 92 | 3873143492f69938 |
| 32 | `tutorprova/ai/coordinatore.py` | 152 | 45cabbc1bc1b8de6 |
| 33 | `tutorprova/ai/ponte.py` | 64 | 51567ce5fd959c97 |
| 34 | `tutorprova/ai/proposte.py` | 257 | e6602f8876097263 |
| 35 | `tutorprova/ai/servizi.py` | 239 | 4684eaa2c303ed5e |
| 36 | `tutorprova/ai/subagenti.py` | 313 | 73a4dc49caba0b04 |
| 37 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 38 | `tutorprova/config.py` | 100 | e1d48fc260792617 |
| 39 | `tutorprova/db.py` | 312 | d1878145b3907f09 |
| 40 | `tutorprova/documenti.py` | 322 | 557da7050058b76a |
| 41 | `tutorprova/dominio.py` | 978 | f4b81963eb88cd1a |
| 42 | `tutorprova/esporta.py` | 257 | 8c5e2cfa87599ca8 |
| 43 | `tutorprova/modello_nazionale.py` | 124 | fcfaffedc09ebf8a |
| 44 | `tutorprova/rotte.py` | 558 | b56376623f8679e6 |
| 45 | `tutorprova/scambio.py` | 611 | f258d48765562e04 |
| 46 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 47 | `tutorprova/static/app.js` | 980 | c0cf653e06ecb7a6 |
| 48 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 49 | `tutorprova/static/stile.css` | 64 | 18c38654014dda6e |
| 50 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 51 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 52 | `tests/test_ai.py` | 860 | aea562f6779adff5 |
| 53 | `tests/test_api.py` | 619 | dd6482156f0a39c5 |
| 54 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 55 | `tests/test_documenti.py` | 243 | 60725d53ba4e2825 |
| 56 | `tests/test_dominio.py` | 342 | 9b29214c8632d633 |
| 57 | `tests/test_esporta.py` | 312 | e5a771975e8fbbc8 |
| 58 | `tests/test_giro4.py` | 445 | 67622fdd52c83ed4 |
| 59 | `tests/test_giro5.py` | 345 | 6baf6109f2b3e44f |
| 60 | `tests/test_modello.py` | 40 | 6d57152694ef788e |
| 61 | `tests/test_scambio.py` | 725 | baef82b664199158 |
| 62 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 63 | `tests/test_ui.py` | 663 | 9dc3f2a3df5a4300 |
| 64 | `docs/COLLAUDO_LIVELLO_C.md` | 95 | de6a8a0f685af952 |
| 65 | `docs/CONTRATTO_DATI.md` | 210 | 5e5e4760a4e19046 |
| 66 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | 6b0221502d27d87d |
| 67 | `docs/DECISIONI.md` | 47 | 3d71ac4100740505 |
| 68 | `docs/GUIDA_UTENTE.md` | 156 | 210287abfd9f0a49 |
| 69 | `docs/STATO.md` | 192 | c14771245f4a12cc |
| 70 | `docs/schermate/03_dati_percorso.jpg` | binario | 232cd4285203f480 |
| 71 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | ab2d682f2c69d08f |
| 72 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | 3cf17adb3e32bee3 |
| 73 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | 65e14ad96748d7de |
| 74 | `docs/schermate/09_assistente_proposta.jpg` | binario | daa873efd1eabeb6 |
| 75 | `docs/schermate/10_avviso_privacy.jpg` | binario | 05dc9a6dcec10313 |
| 76 | `docs/schermate/12_ore.jpg` | binario | 224fb58d5586f3d6 |
| 77 | `docs/schermate/13_giorni.jpg` | binario | 7d362ba257964f16 |
| 78 | `docs/schermate/16_condivisione.jpg` | binario | 336152f166cdaacd |
| 79 | `docs/schermate/18_impostazioni.jpg` | binario | 11769518f1416df1 |
| 80 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 81 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 82 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 83 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 84 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 85 | `strumenti/audit_contesto_modello.md` | 94 | 41b0d255f57a2f2e |
| 86 | `strumenti/audit_prompt_modello.md` | 46 | 09b469ed2e42c987 |
| 87 | `strumenti/pacchetto_audit.py` | 120 | 331988dbbb5f3553 |
| 88 | `strumenti/prova_discriminazione.py` | 69 | 6c78ed50ec46f0d0 |
| 89 | `strumenti/prove_discriminazione.json` | 1039 | 9ab3e79da0b63ca4 |
| 90 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 91 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 92 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 93 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 278 tests collected in 0.41s); la CI GitHub la esegue su Ubuntu, Windows e macOS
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

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I12 (contratto dei dati v5) in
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

# Rimediazione del giro 5 di audit

Base congelata: commit `a45a825` (codice di `04460e1`, rev10). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 7 (Critici 2, Alti 3, Medi 2, Bassi 0). Accettati: 7. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria (tutte tecniche, D-037).

## Arbitrato

- **E2:** superato. Il revisore ha confrontato tutti i 90 file con le impronte del §2; funzioni e righe citate
  esistono e corrispondono al commit inviato.
- **E10:** ogni rilievo «riprodotto» è stato riprodotto dall'autore prima di accettarlo, sul codice di `a45a825`, con
  un test scritto prima della correzione (`tests/test_giro5.py`, 19 test rossi su 21 prima della correzione, tutti
  per la ragione attesa; i 2 verdi sono protettivi, dichiarati come tali). Riproduzione separata con uno script fuori
  dal progetto per G5-01 (anno 2027/28 con N24 al 31/08/2027, `valida_integrita` fallita, esito `applicato`) e G5-03
  (documento con pagine = 0, backup rifiutato al ripristino).
- G5-01 nella variante dell'autore dà esito `applicato` anziché `parziale` (la vecchia N24 ha la stessa revisione di
  quella locale ed è ignorata, non sospesa): stesso difetto, conseguenza più grave.
- **G5-05** era dichiarato da analisi statica: riprodotto dall'autore in modo deterministico (thread fermato dopo
  `crea_percorso`; una modifica concorrente del percorso riusciva, e la cancellazione compensativa dopo l'errore la
  cancellava).

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su a45a825) | Prove di discriminazione |
|---|---|---|---|---|---|
| G5-01 | Critica | Corretto | `scambio.esporta` in una transazione (`@dominio.atomica`): istantanea coerente. Barriera `dominio.transazione_verificata` in `_applica_atomico`: se il file introduce violazioni nuove di `valida_integrita`, non si applica nulla; le violazioni preesistenti non bloccano | `test_g5_01_esportazione_istantanea`, `test_g5_01_fusione_non_lascia_scadenze_invalide`, `test_g5_01_barriera_non_blocca_per_errori_preesistenti` | G5-01-esporta, G5-01-barriera, G5-01-preesistenti |
| G5-02 | Alta | Corretto | `_id()` valida l'UUID4 di ogni record ricevuto (compiti, stati, attività, giorni, punti); `_leggi_documento` valida l'id dell'installazione mittente | `test_g5_02_uuid_tutor_nello_scambio` (4 gruppi), `test_g5_02_uuid_giorni_nello_scambio`, `test_g5_02_installazione_mittente` | G5-02-id, G5-02-giorni, G5-02-installazione |
| G5-03 | Critica | Corretto | `carica_documento` rifiuta il PDF senza pagine e rimuove la copia appena fatta | `test_g5_03_pdf_senza_pagine` | G5-03 |
| G5-04 | Media | Corretto | `_estrai_docx` salta la cella ripetuta per identità dell'elemento XML (`_tc`), non per testo uguale | `test_g5_04_docx_celle_distinte_identiche`; protettivo `test_g5_04_docx_celle_unite` (verde anche prima) | G5-04 |
| G5-05 | Alta | Corretto | `importa_percorso` in una sola transazione (`@dominio.atomica`; `crea_percorso` diventa un SAVEPOINT); tolta la cancellazione compensativa | `test_g5_05_importazione_atomica` | G5-05 |
| G5-06 | Alta | Corretto | `dominio.valida_storia_proprietario`, regola unica usata da `scambio._storia` e da `valida_integrita` (quindi dal ripristino). Stessa forma (§4.2): uno stato con revisione 0 deve essere `da_fare` con `rifdef` 0 | `test_g5_06_storia_senza_revisione_uno`, `test_g5_06_storia_incoerente_in_altri_modi` (2; «proprietario_finale» protettivo), `test_g5_06_stato_mai_impostato_canonico` (2), `test_g5_06_storia_scambio_e_ripristino_stessa_regola` | G5-06-regola, G5-06-integrita, G5-06-scambio, G5-06-stato0 |
| G5-07 | Media | Corretto | Giorni di un mese fuori dall'anno locale e stati di un compito non ancora arrivato contano come `sospesi` (esito `parziale`); messaggio transitorio di «Sincronizza ora» e dell'importazione distingue `parziale` | `test_g5_07_giorni_in_sospeso`, `test_g5_07_stato_di_compito_non_ancora_arrivato_e_in_sospeso`, `test_ui.py::test_g5_07_messaggio_sincronizzazione_parziale` | G5-07-giorni, G5-07-stati, G5-07-ui |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Nessun test sorvegliava il controllo della storia nello scambio.** Togliendo `_storia` la suite restava verde
   (prova G5-06-scambio: «non discrimina» al primo tentativo). Aggiunto
   `test_g5_06_scambio_rifiuta_storia_senza_revisione_uno` (protettivo: verde anche su a45a825).
2. **La barriera maschera i controlli puntuali.** Le prime prove G5-02-id e G5-02-giorni «non discriminavano»: senza
   il controllo dell'UUID il file veniva comunque rifiutato, dalla barriera (seconda difesa, che funziona). I test ora
   esigono il messaggio del controllo dello scambio, così sorvegliano la prima difesa; la barriera ha i suoi test.
   Lo stesso effetto su sei prove dei giri precedenti (R07, G2-01-scambio, G3-02, G3-03-giorni, G4-03,
   G4-03-sequenze), al primo giro completo delle 124 prove (118/124): togliendo il controllo puntuale il test resta
   rosso, ma perché il file intero è rifiutato dalla barriera, non più applicato con il record ignorato o sospeso.
   Per cinque la ragione attesa è stata aggiornata con una nota nel file delle prove (il rosso è la conseguenza
   osservabile della rimozione); per G3-03-giorni il test restava **verde** (esigeva solo un rifiuto qualsiasi): ora
   esige che il rifiuto venga dal controllo dello scambio, non dalla barriera.
3. **Due casi di test che non isolavano la causa** in `test_esporta.py` («giorni» 2019-05 e «febbraio 30» con id
   `g1`/`g2` e istante `x`): il ripristino li rifiutava per tre motivi insieme, quindi il test sarebbe rimasto verde
   anche senza il controllo sul mese. Ora id e istante sono validi e il test esige il mese nel messaggio.
4. **Due test con dati di prova non validi** in `test_scambio.py` (id `falso-punto-0001`, `gx`): con G5-02 sarebbero
   stati rifiutati per l'id, non per l'autore o il mese che volevano sorvegliare. Id resi validi.
5. Messaggio dell'importazione: anche «Percorso importato dal collega» diceva riuscita piena con aggiornamenti in
   sospeso; ora dice quanti sono.

## Numeri

- Suite: 278 test verdi su Linux (255 + 23 nuovi). Sequenze multiple con 80 semi: verdi (la barriera non rifiuta
  nessuna sequenza ammessa).
- Prove di discriminazione: 124 (108 + 16), esito nella sezione di STATO.
- Costo della barriera: `valida_integrita` 3,2 ms (4 percorsi, 96 compiti, 240 attività, 120 punti), due chiamate per
  sincronizzazione.

## Non eseguito

- Collaudo di livello C (H10, H11 nuove righe): a carico del committente.
- CI su Windows e macOS del nuovo commit: dopo il push (sezione di STATO).


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
