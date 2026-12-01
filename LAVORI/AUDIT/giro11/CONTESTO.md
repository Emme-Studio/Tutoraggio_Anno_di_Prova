# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 11 |
| Data di questa consegna | 2026-12-01 |
| Commit esaminato | `e83585a` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 1682723 | `5baeac11c80590a98fea07f273f49e7538eaa78b330e094671ebf47adaf6a99e` | artefatto principale: 110 file |
| `CONTESTO.md` | (questo file) | vedi MANIFEST lato autore | contesto |

## 2-bis. Tabella di ancoraggio (estratta programmaticamente dall'archivio)

Unità = file. Prima dell'esame granulare verifica il tuo elenco contro questa tabella su almeno
cinque punti distribuiti (primo, ultimo, e i confini fra le cartelle `docs/`, `tests/`, `tutorprova/`);
se il tuo conteggio diverge, fermati e ricalcola.

| N. | File | Righe | SHA-256 (primi 16) |
|---|---|---|---|
| 1 | `LAVORI/AUDIT/giro1/RIMEDIAZIONE.md` | 40 | dcbb0a8333f23ee9 |
| 2 | `LAVORI/AUDIT/giro1/RISPOSTA_CHATGPT.md` | 2573 | 14dbda3b4923e567 |
| 3 | `LAVORI/AUDIT/giro10/RIMEDIAZIONE.md` | 62 | e4dffde7f83c855a |
| 4 | `LAVORI/AUDIT/giro10/RISPOSTA_CHATGPT_SINTESI.md` | 48 | ae15c2a49c69730f |
| 5 | `LAVORI/AUDIT/giro10/ROSSO_SU_72a0188.txt` | 58 | 0b8dd37282abf6f3 |
| 6 | `LAVORI/AUDIT/giro2/RIMEDIAZIONE.md` | 72 | a85f12fb95ee486d |
| 7 | `LAVORI/AUDIT/giro2/RISPOSTA_CHATGPT_SINTESI.md` | 56 | ce76cb14060f483a |
| 8 | `LAVORI/AUDIT/giro3/RIMEDIAZIONE.md` | 60 | 5b8081e6a176d8a2 |
| 9 | `LAVORI/AUDIT/giro3/RISPOSTA_CHATGPT_SINTESI.md` | 51 | a90500e0fa43b87a |
| 10 | `LAVORI/AUDIT/giro4/RIMEDIAZIONE.md` | 54 | 7cc8992c73cf08ea |
| 11 | `LAVORI/AUDIT/giro4/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8ae190b74ecaad5c |
| 12 | `LAVORI/AUDIT/giro5/RIMEDIAZIONE.md` | 68 | 5ff2ea018441b2b0 |
| 13 | `LAVORI/AUDIT/giro5/RISPOSTA_CHATGPT_SINTESI.md` | 51 | 4d78d568dccd5d26 |
| 14 | `LAVORI/AUDIT/giro6/RIMEDIAZIONE.md` | 55 | bc88d9d9776fc376 |
| 15 | `LAVORI/AUDIT/giro6/RISPOSTA_CHATGPT_SINTESI.md` | 55 | dc30db1114802eaf |
| 16 | `LAVORI/AUDIT/giro7/RIMEDIAZIONE.md` | 51 | 0a157593a23c62b1 |
| 17 | `LAVORI/AUDIT/giro7/RISPOSTA_CHATGPT_SINTESI.md` | 47 | 70aed21e69c6e113 |
| 18 | `LAVORI/AUDIT/giro8/RIMEDIAZIONE.md` | 48 | d99c724cf0897531 |
| 19 | `LAVORI/AUDIT/giro8/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8c8d0b95ee521f95 |
| 20 | `LAVORI/AUDIT/giro9/RIMEDIAZIONE.md` | 69 | 5315132a26b6c00a |
| 21 | `LAVORI/AUDIT/giro9/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8f6cc4dadcb90607 |
| 22 | `LAVORI/AUDIT/giro9/ROSSO_SU_dec1457.txt` | 29 | f3bf345b99e33669 |
| 23 | `LAVORI/CI_EVIDENZE.md` | 23 | a870c54262722751 |
| 24 | `LAVORI/DISCRIMINAZIONE.md` | 240 | 24be1dc7d4523525 |
| 25 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 26 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 27 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 28 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 29 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 30 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 31 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 32 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 33 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 34 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 35 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 36 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 37 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 38 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 39 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 40 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 41 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 42 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 43 | `tutorprova/ai/chiavi.py` | 97 | f8d98cedbd3ffb7b |
| 44 | `tutorprova/ai/coordinatore.py` | 155 | f6e178d609b27f03 |
| 45 | `tutorprova/ai/ponte.py` | 66 | fdacc461d4cc9a59 |
| 46 | `tutorprova/ai/proposte.py` | 288 | ca35bd21c07a12a1 |
| 47 | `tutorprova/ai/servizi.py` | 289 | cba8456a697295d8 |
| 48 | `tutorprova/ai/subagenti.py` | 331 | fd4cf05789a45879 |
| 49 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 50 | `tutorprova/config.py` | 115 | 6ea6fd56f70967a7 |
| 51 | `tutorprova/db.py` | 321 | ca70edf6a048be07 |
| 52 | `tutorprova/documenti.py` | 379 | 60f4e56e303d3e89 |
| 53 | `tutorprova/dominio.py` | 1238 | 5805986458bf8e17 |
| 54 | `tutorprova/esporta.py` | 282 | a4f09d75827a6134 |
| 55 | `tutorprova/modello_nazionale.py` | 124 | fcfaffedc09ebf8a |
| 56 | `tutorprova/rotte.py` | 581 | 867980684280ed6f |
| 57 | `tutorprova/scambio.py` | 621 | 73028bc1ccb8ee0b |
| 58 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 59 | `tutorprova/static/app.js` | 991 | d5937ae3c9d4f296 |
| 60 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 61 | `tutorprova/static/stile.css` | 63 | 60132b8163dbb057 |
| 62 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 63 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 64 | `tests/test_ai.py` | 869 | 5c87e0fbe468ebbd |
| 65 | `tests/test_api.py` | 711 | e3f133026b7a0762 |
| 66 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 67 | `tests/test_documenti.py` | 243 | 8e13aa4340c7e2b7 |
| 68 | `tests/test_dominio.py` | 342 | 9b29214c8632d633 |
| 69 | `tests/test_esporta.py` | 313 | fc037c49b5512cf7 |
| 70 | `tests/test_giro10.py` | 474 | c92404b1f60c2f35 |
| 71 | `tests/test_giro4.py` | 445 | 67622fdd52c83ed4 |
| 72 | `tests/test_giro5.py` | 345 | 6baf6109f2b3e44f |
| 73 | `tests/test_giro6.py` | 286 | 8768851c8572f115 |
| 74 | `tests/test_giro7.py` | 279 | 4c6c13706b968fcd |
| 75 | `tests/test_giro8.py` | 240 | cbb51ea133b29f76 |
| 76 | `tests/test_giro9.py` | 439 | 8e046d87f9ac8bce |
| 77 | `tests/test_modello.py` | 40 | 6d57152694ef788e |
| 78 | `tests/test_scambio.py` | 725 | baef82b664199158 |
| 79 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 80 | `tests/test_ui.py` | 713 | 1565c143ca659853 |
| 81 | `docs/COLLAUDO_LIVELLO_C.md` | 104 | 15c2e376ba0020e6 |
| 82 | `docs/CONTRATTO_DATI.md` | 251 | ad7ee1449d8e6e5f |
| 83 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | 6b0221502d27d87d |
| 84 | `docs/DECISIONI.md` | 52 | ee64a5e411d86a62 |
| 85 | `docs/GUIDA_UTENTE.md` | 166 | 9253d2f9050153f7 |
| 86 | `docs/STATO.md` | 319 | e3c2d6bb35df8d0b |
| 87 | `docs/schermate/03_dati_percorso.jpg` | binario | abec44d99310ada1 |
| 88 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | e4594cb7c6e7ed5e |
| 89 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | e69c9889e6434888 |
| 90 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | 9305c96170a9f493 |
| 91 | `docs/schermate/09_assistente_proposta.jpg` | binario | fc0515136997b228 |
| 92 | `docs/schermate/10_avviso_privacy.jpg` | binario | 6b33fcb603d1dbbe |
| 93 | `docs/schermate/12_ore.jpg` | binario | b4ba293cb8527b7c |
| 94 | `docs/schermate/13_giorni.jpg` | binario | b73834ddc65f58b9 |
| 95 | `docs/schermate/16_condivisione.jpg` | binario | 2d3b527686036bad |
| 96 | `docs/schermate/18_impostazioni.jpg` | binario | 1d9310d4f30f2e16 |
| 97 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 98 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 99 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 100 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 101 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 102 | `strumenti/audit_contesto_modello.md` | 94 | 9a6ecbbc736888ee |
| 103 | `strumenti/audit_prompt_modello.md` | 46 | f06d6a4df0f27317 |
| 104 | `strumenti/pacchetto_audit.py` | 122 | ca7f5313ac844ecd |
| 105 | `strumenti/prova_discriminazione.py` | 78 | a0b89baa5e008a13 |
| 106 | `strumenti/prove_discriminazione.json` | 1918 | f903972de77549bc |
| 107 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 108 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 109 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 110 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 539 tests collected in 0.43s); la CI GitHub la esegue su Ubuntu, Windows e macOS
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

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I12 (contratto dei dati v10) in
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

# Rimediazione del giro 10 di audit

Base congelata: commit `72a0188` (codice di `c5fe807`, rev15). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 8 (Critici 0, Alti 5, Medi 2, Bassi oggettivi 1). Accettati: 8. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria per la correzione (tecniche, D-042). **Da sottoporre al committente:**
la lettura giuridica dei termini di Gemini API per questo programma (vedi G10-06) e l'eventuale scelta di togliere
Gemini dai servizi proposti.

## Arbitrato

- **E2:** superato (105/105 impronte, SHA-256 e CRC; funzioni e righe citate presenti nel commit inviato).
- **E10:** ogni rilievo di codice riprodotto dall'autore con un test rosso sul codice di `72a0188`:
  `tests/test_giro10.py` eseguito prima di ogni correzione, 45 falliti e 50 passati (protettivi, e parametri già
  respinti dal vecchio codice), in `ROSSO_SU_72a0188.txt`; il test delle cartelle, aggiunto dopo cercando la stessa
  forma, è stato visto rosso rimettendo `rotte.py` di `c5fe807` (7 falliti) e poi ripristinando il file con verifica
  sha256. **G10-06** verificato sulle pagine dei termini aggiuntivi di Gemini API (versioni del 2025 archiviate su
  ai.google.dev, stessa clausola); la versione del 23/03/2026 citata dal revisore non è stata aperta dall'autore.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 72a0188) | Prove di discriminazione |
|---|---|---|---|---|---|
| G10-01 | Alta | Corretto | `dominio.valida_revisione` (intero, non booleano, ≥ minimo) per `rev` del percorso (≥ 1), `rev_definizione` (≥ 1), `rev_stato_*` e `rifdef_stato_*` (≥ 0) nel controllo d'integrità; `_istante` accetta solo data e ora ISO con fuso (il formato di `adesso()`), quindi anche per tutti gli istanti già controllati (giorni, attività, punti, documenti, proposte); controllato ora anche `aggiornato_il` di percorso e compito | `test_g10_01_ripristino_rifiuta_revisioni_e_istanti_non_validi` (26 casi, archivio di destinazione vuoto), `…_istante_solo_nel_formato_del_programma`; protettivo `…_backup_non_alterato_si_ripristina` | G10-01-istante, G10-01-istante-ripristino, G10-01-compito, G10-01-percorso, G10-01-stati |
| G10-02 | Alta | Corretto | `dominio.valida_struttura_proposta` (contenuto oggetto, testi ammessi a ogni livello con `valida_testi_annidati`, citazione e citazioni con `valida_citazione`: id testo non vuoto, pagina intera ≥ 1, testo testo), usata da `proposte.crea` e dal ripristino. Validità strutturale distinta dalla verifica documentale (un id inesistente resta «non trovata») | `test_g10_02_ripristino_rifiuta_proposte_inutilizzabili` (19 casi), `…_crea_usa_la_stessa_regola`; composizione `…_proposta_ripristinata_si_legge` | G10-02-ripristino, G10-02-crea, G10-02-pagina, G10-02-annidati |
| G10-03 | Alta | Corretto | `proposte_da_uscita` con `@dominio.atomica` (tutte le proposte o nessuna, anche nel coordinatore per ogni passo); `subagenti._controlla` applica la regola dei testi a ogni stringa della risposta (errore con il punto esatto); di ogni elemento si salvano solo i campi dello schema (punti aperti e citazioni) | `test_g10_03_risposta_con_testo_non_ammesso_rifiutata_senza_scritture` (3), `…_importazione_atomica_con_errore_alla_seconda_scrittura` (indipendente dalla validazione), `…_campi_estranei_del_modello_non_salvati`; protettivo `…_risposta_valida_resta_importabile` | G10-03-atomica, G10-03-controllo (il test esige il rifiuto dal controllo della risposta: la regola di creazione lo coprirebbe), G10-03-campi |
| G10-04 | Alta | Corretto | `valida_testo` per istruzione (ponte), richiesta (coordinatore, prima di ogni chiamata al servizio), testo incollato (`estrai_json`), nome del modello nelle impostazioni; `dominio.valida_elenco_documenti` per i documenti scelti; `servizi.url_locale` rifiuta valori non testuali o con caratteri non ammessi. Matrice API dell'assistente con corpo valido e un solo campo mutato: 400, archivio e impostazioni invariati | `test_g10_04_prepara_*`, `…_importa_testo_non_valido`, `…_coordinatore_ingressi_non_validi` (nessuna chiamata al servizio), `…_matrice_api_assistente` (51 casi); protettivo `…_modifiche_in_approvazione` (21) | G10-04-ponte, G10-04-elenco, G10-04-coordinatore, G10-04-modello |
| G10-05 | Media | Corretto | `_valida_anno`: anno di inizio fra 1 e 9998; `normalizza_percorso`: la presa di servizio deve permettere il calcolo del secondo mese (vale per creazione, modifica, scambio e ripristino) | `test_g10_05_percorso_con_date_non_calcolabili` (4), `…_modifica_e_scambio_stessa_regola`; protettivo `…_date_ordinarie_ammesse` | G10-05-anno, G10-05-presa |
| G10-06 | Alta | Corretto (informazione) | Etichetta «Google Gemini (nel SEE i termini Google chiedono i servizi a pagamento: vedi la guida)»; guida: solo servizi a pagamento per applicazioni messe a disposizione di utenti nel SEE, in Svizzera, nel Regno Unito (progetto con fatturazione attiva), la quota gratuita non va considerata utilizzabile, verificare i termini in vigore; commento di `config.py` corretto (D-018 diceva «free tier»). Il test del giro 9 sull'etichetta aggiornato | `test_g10_06_gemini_condizioni_nel_see_dichiarate`; `test_giro9.py::test_g9_08_…` adeguato | G10-06, G9-08 (riposizionata) |
| G10-07 | Media | Corretto | `servizi._unisci_testi`: l'elenco dei blocchi deve essere un elenco e ogni testo scelto un testo; Anthropic controlla che la risposta sia un oggetto; Gemini legge `promptFeedback.blockReason` solo da un oggetto | `test_g10_07_risposte_anomale_dei_servizi` (10 forme); protettivo `…_risposte_normali` (2) | G10-07-testi, G10-07-feedback |
| G10-08 | Bassa (oggettivo) | Corretto | `pacchetto_audit.file_inclusi` include anche i `.txt` di LAVORI (i registri dei test rossi); un test verifica che ogni file di LAVORI citato da STATO e dalle rimediazioni sia nel pacchetto | `test_g10_08_evidenze_dei_test_rossi_nel_pacchetto` | G10-08 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Cartelle, file e motivazione della condivisione**: `/api/verifica-cartella` e `/api/scambio/importa` facevano
   `str(valore)`: una lista diventava il percorso «[]» o la motivazione «['…']». Ora testo o 400
   (`test_g10_04_cartelle_e_file_solo_testo`, 7 casi; prova G10-04-cartella).
2. **Indirizzo di Ollama**: `url_locale` convertiva in testo qualunque valore; ora solo testo senza caratteri non
   ammessi.
3. **Campi estranei nelle risposte del modello**: un punto aperto proposto conservava ogni campo inviato dal modello,
   anche annidato; ora solo quelli dello schema.
4. **Fixture con un istante non canonico**: `tests/test_esporta.py` inseriva a mano una proposta con
   «2026-10-01T10:00:00» (senza fuso), valore che il programma non scrive mai; il test lo consolidava. Corretta la
   fixture («+00:00»).

## Test esistenti modificati

- `tests/test_esporta.py`: istante della fixture (vedi sopra).
- `tests/test_giro9.py::test_g9_08_gemini_senza_promessa_di_gratuita`: l'etichetta non contiene più «disponibile»
  (G10-06); il test verifica ora che non prometta un «piano gratuito».

## Numeri

- Suite: 539 test verdi su Linux (437 + 102 casi nuovi in `tests/test_giro10.py`, 24 funzioni).
- Prove di discriminazione: 229 (206 + 23 nuove; G9-08 riposizionata), esito in `LAVORI/DISCRIMINAZIONE.md`.
- CI e collaudo di livello C: vedi `docs/STATO.md`.

## Non eseguito

- Apertura personale della versione del 23/03/2026 dei termini aggiuntivi di Gemini API (verificate le versioni
  archiviate del 2025 con la stessa clausola).
- Collaudo di livello C: a carico del committente.


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
