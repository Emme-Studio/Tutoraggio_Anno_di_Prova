# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 12 |
| Data di questa consegna | 2026-12-01 |
| Commit esaminato | `278b060` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 1696336 | `81f7d5992a85d1a3ba52e27ef9a06f3af1c4bd42ea70bda82d6ff2715306c1fb` | artefatto principale: 114 file |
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
| 6 | `LAVORI/AUDIT/giro11/RIMEDIAZIONE.md` | 56 | a6efd9dab387cfd1 |
| 7 | `LAVORI/AUDIT/giro11/RISPOSTA_CHATGPT_SINTESI.md` | 42 | cda632ad2974fef7 |
| 8 | `LAVORI/AUDIT/giro11/ROSSO_SU_2d5fbbd.txt` | 17 | 10e0b42fdf93a035 |
| 9 | `LAVORI/AUDIT/giro2/RIMEDIAZIONE.md` | 72 | a85f12fb95ee486d |
| 10 | `LAVORI/AUDIT/giro2/RISPOSTA_CHATGPT_SINTESI.md` | 56 | ce76cb14060f483a |
| 11 | `LAVORI/AUDIT/giro3/RIMEDIAZIONE.md` | 60 | 5b8081e6a176d8a2 |
| 12 | `LAVORI/AUDIT/giro3/RISPOSTA_CHATGPT_SINTESI.md` | 51 | a90500e0fa43b87a |
| 13 | `LAVORI/AUDIT/giro4/RIMEDIAZIONE.md` | 54 | 7cc8992c73cf08ea |
| 14 | `LAVORI/AUDIT/giro4/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8ae190b74ecaad5c |
| 15 | `LAVORI/AUDIT/giro5/RIMEDIAZIONE.md` | 68 | 5ff2ea018441b2b0 |
| 16 | `LAVORI/AUDIT/giro5/RISPOSTA_CHATGPT_SINTESI.md` | 51 | 4d78d568dccd5d26 |
| 17 | `LAVORI/AUDIT/giro6/RIMEDIAZIONE.md` | 55 | bc88d9d9776fc376 |
| 18 | `LAVORI/AUDIT/giro6/RISPOSTA_CHATGPT_SINTESI.md` | 55 | dc30db1114802eaf |
| 19 | `LAVORI/AUDIT/giro7/RIMEDIAZIONE.md` | 51 | 0a157593a23c62b1 |
| 20 | `LAVORI/AUDIT/giro7/RISPOSTA_CHATGPT_SINTESI.md` | 47 | 70aed21e69c6e113 |
| 21 | `LAVORI/AUDIT/giro8/RIMEDIAZIONE.md` | 48 | d99c724cf0897531 |
| 22 | `LAVORI/AUDIT/giro8/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8c8d0b95ee521f95 |
| 23 | `LAVORI/AUDIT/giro9/RIMEDIAZIONE.md` | 69 | 5315132a26b6c00a |
| 24 | `LAVORI/AUDIT/giro9/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8f6cc4dadcb90607 |
| 25 | `LAVORI/AUDIT/giro9/ROSSO_SU_dec1457.txt` | 29 | f3bf345b99e33669 |
| 26 | `LAVORI/CI_EVIDENZE.md` | 23 | 91d770d11c59651f |
| 27 | `LAVORI/DISCRIMINAZIONE.md` | 251 | e3020b4131803fc7 |
| 28 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 29 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 30 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 31 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 32 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 33 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 34 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 35 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 36 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 37 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 38 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 39 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 40 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 41 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 42 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 43 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 44 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 45 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 46 | `tutorprova/ai/chiavi.py` | 97 | f8d98cedbd3ffb7b |
| 47 | `tutorprova/ai/coordinatore.py` | 155 | f6e178d609b27f03 |
| 48 | `tutorprova/ai/ponte.py` | 66 | fdacc461d4cc9a59 |
| 49 | `tutorprova/ai/proposte.py` | 303 | e5f968aa8d6b46f2 |
| 50 | `tutorprova/ai/servizi.py` | 289 | cba8456a697295d8 |
| 51 | `tutorprova/ai/subagenti.py` | 331 | fd4cf05789a45879 |
| 52 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 53 | `tutorprova/config.py` | 115 | 6ea6fd56f70967a7 |
| 54 | `tutorprova/db.py` | 321 | ca70edf6a048be07 |
| 55 | `tutorprova/documenti.py` | 379 | 60f4e56e303d3e89 |
| 56 | `tutorprova/dominio.py` | 1274 | 48656342d3dae8d6 |
| 57 | `tutorprova/esporta.py` | 287 | a60f1dee2b26b722 |
| 58 | `tutorprova/modello_nazionale.py` | 124 | fcfaffedc09ebf8a |
| 59 | `tutorprova/rotte.py` | 583 | 30a8c7542363c489 |
| 60 | `tutorprova/scambio.py` | 621 | 73028bc1ccb8ee0b |
| 61 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 62 | `tutorprova/static/app.js` | 991 | d5937ae3c9d4f296 |
| 63 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 64 | `tutorprova/static/stile.css` | 63 | 60132b8163dbb057 |
| 65 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 66 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 67 | `tests/test_ai.py` | 877 | b1f2d9858bd8f698 |
| 68 | `tests/test_api.py` | 711 | e3f133026b7a0762 |
| 69 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 70 | `tests/test_documenti.py` | 243 | 8e13aa4340c7e2b7 |
| 71 | `tests/test_dominio.py` | 342 | 9b29214c8632d633 |
| 72 | `tests/test_esporta.py` | 313 | fc037c49b5512cf7 |
| 73 | `tests/test_giro10.py` | 474 | c92404b1f60c2f35 |
| 74 | `tests/test_giro11.py` | 287 | ff45e02706b9e56b |
| 75 | `tests/test_giro4.py` | 445 | 67622fdd52c83ed4 |
| 76 | `tests/test_giro5.py` | 345 | 6baf6109f2b3e44f |
| 77 | `tests/test_giro6.py` | 286 | 8768851c8572f115 |
| 78 | `tests/test_giro7.py` | 279 | 4c6c13706b968fcd |
| 79 | `tests/test_giro8.py` | 240 | cbb51ea133b29f76 |
| 80 | `tests/test_giro9.py` | 439 | 8e046d87f9ac8bce |
| 81 | `tests/test_modello.py` | 40 | 6d57152694ef788e |
| 82 | `tests/test_scambio.py` | 725 | baef82b664199158 |
| 83 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 84 | `tests/test_ui.py` | 713 | 1565c143ca659853 |
| 85 | `docs/COLLAUDO_LIVELLO_C.md` | 104 | 15c2e376ba0020e6 |
| 86 | `docs/CONTRATTO_DATI.md` | 260 | f9617b347a2db0b1 |
| 87 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | 6b0221502d27d87d |
| 88 | `docs/DECISIONI.md` | 53 | 6f1accadb766164f |
| 89 | `docs/GUIDA_UTENTE.md` | 166 | 9253d2f9050153f7 |
| 90 | `docs/STATO.md` | 339 | 5cdf98d5f9b138b7 |
| 91 | `docs/schermate/03_dati_percorso.jpg` | binario | abec44d99310ada1 |
| 92 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | e4594cb7c6e7ed5e |
| 93 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | e69c9889e6434888 |
| 94 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | 9305c96170a9f493 |
| 95 | `docs/schermate/09_assistente_proposta.jpg` | binario | fc0515136997b228 |
| 96 | `docs/schermate/10_avviso_privacy.jpg` | binario | 6b33fcb603d1dbbe |
| 97 | `docs/schermate/12_ore.jpg` | binario | ae137fb73f854497 |
| 98 | `docs/schermate/13_giorni.jpg` | binario | fe6ad3962103ea7c |
| 99 | `docs/schermate/16_condivisione.jpg` | binario | b1cc208ef694a91a |
| 100 | `docs/schermate/18_impostazioni.jpg` | binario | 8eb2cb3d2fd343d6 |
| 101 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 102 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 103 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 104 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 105 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 106 | `strumenti/audit_contesto_modello.md` | 94 | 9288dfddc756856f |
| 107 | `strumenti/audit_prompt_modello.md` | 46 | 419c696ff8570059 |
| 108 | `strumenti/pacchetto_audit.py` | 122 | ca7f5313ac844ecd |
| 109 | `strumenti/prova_discriminazione.py` | 78 | a0b89baa5e008a13 |
| 110 | `strumenti/prove_discriminazione.json` | 2023 | 944f8cdb5d7006be |
| 111 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 112 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 113 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 114 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 555 tests collected in 0.35s); la CI GitHub la esegue su Ubuntu, Windows e macOS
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

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I12 (contratto dei dati v11) in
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

# Rimediazione del giro 11 di audit

Base congelata: commit `e83585a` (codice di `c683050`, rev16). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 5 (Critici 0, Alti 2, Medi 2, Bassi oggettivi 1). Accettati: 5. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria per la correzione (tecniche, D-043). Resta da sottoporre al committente
la scelta su Gemini (giro 10).

## Arbitrato

- **E2:** superato (110/110 nomi e impronte, SHA-256 e CRC).
- **E10:** ogni rilievo riprodotto dall'autore con un test rosso sul codice del commit esaminato:
  `tests/test_giro11.py` eseguito prima di ogni correzione (10 falliti, 4 passati: il test di composizione e i
  protettivi), in `ROSSO_SU_2d5fbbd.txt`. Due test aggiunti dopo, cercando la stessa forma, visti rossi rimettendo il
  solo file di produzione di c683050 (`esporta.py`, `proposte.py`) e poi ripristinandolo con verifica sha256.
  G11-02: l'errore dell'interfaccia è dedotto dal codice (`x.nota` su un elemento null), non osservato nel browser.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 2d5fbbd) | Prove di discriminazione |
|---|---|---|---|---|---|
| G11-01 | Alta | Corretto | `proposte.MODIFICABILI` (campi dell'editor per tipo): ogni altro campo delle modifiche si rifiuta; il contenuto unito si valida per tipo prima di creare il compito o il punto, nella stessa transazione | `test_g11_01_approvazione_con_campi_non_modificabili` (6 forme, archivio invariato e chiusura); composizione `test_g11_01_chiusura_dopo_ogni_operazione_ammessa` (importazioni dai tre subagenti, approvazioni con e senza modifiche, rifiuto, coordinatore: valida e ripristinabile identica dopo ogni fase) | G11-01 (la regola per tipo copre i campi estranei: la prova discrimina sul campo «risposta», ammesso nel tipo ma non modificabile) |
| G11-02 | Alta | Corretto | `valida_struttura_proposta(contenuto, citazione, tipo, esito)`: campi ammessi per tipo (`CAMPI_PROPOSTA`), testi o vuoti, piano di `{compito_id (UUID4), nota (testo)}`, «trovata» con citazione; usata da `crea` (una sola chiamata con il tipo, prima della verifica della citazione), da `approva` e dal ripristino | `test_g11_02_ripristino_rifiuta_proposte_che_l_interfaccia_non_sa_mostrare` (17 forme), `…_crea_rifiuta_campi_non_previsti`; protettivo `…_backup_delle_proposte_valido_si_ripristina` | G11-02-tipo, G11-02-piano, G11-02-trovata, G11-02-testi, G11-02-ripristino, G11-02-crea |
| G11-03 | Media | Corretto | ICS: date con `isoformat()` (otto cifre sempre); per `date.max` nessun DTEND (RFC 5545 §3.6.1, verificata dal revisore; l'autore non ha riaperto la RFC) | `test_g11_03_calendario_con_scadenza_al_31_12_9999`, `…_anni_sotto_il_mille_a_otto_cifre`; protettivo `…_eventi_ordinari_con_dtend` | G11-03, G11-03-cifre |
| G11-04 | Media | Corretto | Elementi del piano proiettati su `compito_id` e `nota` | `test_g11_04_campi_estranei_del_piano_non_salvati`, `…_risposta_documentale_senza_campi_estranei` (protettivo: già corretto al giro 10) | G11-04 |
| G11-05 | Bassa (oggettivo) | Corretto | `presente` calcolato da `leggi_chiave` | `test_g11_05_chiave_per_servizio_senza_chiave_non_dichiarata_presente` | G11-05 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Anni sotto il 1000 nel calendario**: `strftime('%Y')` su Linux non completa a quattro cifre («0001-01-01» →
   «10101»), data ICS non valida.
2. **`crea` salvava contenuti con campi non previsti**: otto test esistenti di `tests/test_ai.py` passavano a `crea`
   l'elemento grezzo della risposta del modello (con la citazione dentro il contenuto), forma che il programma non
   scrive mai (`proposte_da_uscita` la separa): i test consolidavano una forma non producibile. Aggiunto
   `_contenuto_ai` e corrette le chiamate.

## Non adottato

- Test generativi con Hypothesis (proposta del revisore): richiederebbero una dipendenza nuova; le matrici esplicite
  e il test di composizione coprono le forme note. Possibile evoluzione, da decidere.
- Una prova di discriminazione propria per la validazione per tipo dentro `approva`: ogni campo modificabile è già
  validato dalla creazione del compito o del punto, quindi togliere quella sola chiamata non cambia l'esito di
  nessun caso; resta come difesa in profondità.

## Numeri

- Suite: 555 test verdi su Linux (539 + 16 casi in `tests/test_giro11.py`).
- Prove di discriminazione: 240 (229 + 11), esito in `LAVORI/DISCRIMINAZIONE.md`. Quattro prove dei giri 8 e 10
  riposizionate perché le difese nuove le coprivano (G8-03 ora toglie insieme la regola per tipo dell'approvazione e
  quella della data; G10-03-campi accetta come rosso anche il rifiuto per tipo; G10-02-crea e G10-02-ripristino sulle
  righe nuove), ciascuna con una nota.

## Non eseguito

- Osservazione nel browser dell'errore G11-02 sul codice vecchio (dedotto dal codice).
- Collaudo di livello C: a carico del committente.


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
