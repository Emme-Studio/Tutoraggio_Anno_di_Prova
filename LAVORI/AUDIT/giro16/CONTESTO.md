# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 16 |
| Data di questa consegna | 2026-12-01 |
| Commit esaminato | `13a96b9` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 1744277 | `55f96a2026683499d1782ded0cddceae228067f4080c97557b8e50be719aaea7` | artefatto principale: 130 file |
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
| 9 | `LAVORI/AUDIT/giro12/RIMEDIAZIONE.md` | 38 | cdd77bca7025f714 |
| 10 | `LAVORI/AUDIT/giro12/RISPOSTA_CHATGPT_SINTESI.md` | 38 | a553889864593f98 |
| 11 | `LAVORI/AUDIT/giro12/ROSSO_SU_b90d4bf.txt` | 19 | 31fb3867210697d7 |
| 12 | `LAVORI/AUDIT/giro13/RIMEDIAZIONE.md` | 77 | a21d83d9cd660ff2 |
| 13 | `LAVORI/AUDIT/giro13/RISPOSTA_CHATGPT_SINTESI.md` | 37 | 39a3b999aca04b51 |
| 14 | `LAVORI/AUDIT/giro13/ROSSO_SU_b7bf0e7.txt` | 25 | 3af9c02b18aa4b29 |
| 15 | `LAVORI/AUDIT/giro14/RIMEDIAZIONE.md` | 61 | 255bf1c8c0ae52b0 |
| 16 | `LAVORI/AUDIT/giro14/RISPOSTA_CHATGPT_SINTESI.md` | 43 | ef1a6789b373c3f5 |
| 17 | `LAVORI/AUDIT/giro14/ROSSO_SU_be3fa84.txt` | 146 | 1b684bd55048d8d3 |
| 18 | `LAVORI/AUDIT/giro15/RIMEDIAZIONE.md` | 73 | b85cd533a45dea3c |
| 19 | `LAVORI/AUDIT/giro15/RISPOSTA_CHATGPT_SINTESI.md` | 39 | 5dc11e60c1275355 |
| 20 | `LAVORI/AUDIT/giro15/ROSSO_SU_13facb0.txt` | 453 | eef1f2d5c16542e7 |
| 21 | `LAVORI/AUDIT/giro2/RIMEDIAZIONE.md` | 72 | a85f12fb95ee486d |
| 22 | `LAVORI/AUDIT/giro2/RISPOSTA_CHATGPT_SINTESI.md` | 56 | ce76cb14060f483a |
| 23 | `LAVORI/AUDIT/giro3/RIMEDIAZIONE.md` | 60 | 5b8081e6a176d8a2 |
| 24 | `LAVORI/AUDIT/giro3/RISPOSTA_CHATGPT_SINTESI.md` | 51 | a90500e0fa43b87a |
| 25 | `LAVORI/AUDIT/giro4/RIMEDIAZIONE.md` | 54 | 7cc8992c73cf08ea |
| 26 | `LAVORI/AUDIT/giro4/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8ae190b74ecaad5c |
| 27 | `LAVORI/AUDIT/giro5/RIMEDIAZIONE.md` | 68 | 5ff2ea018441b2b0 |
| 28 | `LAVORI/AUDIT/giro5/RISPOSTA_CHATGPT_SINTESI.md` | 51 | 4d78d568dccd5d26 |
| 29 | `LAVORI/AUDIT/giro6/RIMEDIAZIONE.md` | 55 | bc88d9d9776fc376 |
| 30 | `LAVORI/AUDIT/giro6/RISPOSTA_CHATGPT_SINTESI.md` | 55 | dc30db1114802eaf |
| 31 | `LAVORI/AUDIT/giro7/RIMEDIAZIONE.md` | 51 | 0a157593a23c62b1 |
| 32 | `LAVORI/AUDIT/giro7/RISPOSTA_CHATGPT_SINTESI.md` | 47 | 70aed21e69c6e113 |
| 33 | `LAVORI/AUDIT/giro8/RIMEDIAZIONE.md` | 48 | d99c724cf0897531 |
| 34 | `LAVORI/AUDIT/giro8/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8c8d0b95ee521f95 |
| 35 | `LAVORI/AUDIT/giro9/RIMEDIAZIONE.md` | 69 | 5315132a26b6c00a |
| 36 | `LAVORI/AUDIT/giro9/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8f6cc4dadcb90607 |
| 37 | `LAVORI/AUDIT/giro9/ROSSO_SU_dec1457.txt` | 29 | f3bf345b99e33669 |
| 38 | `LAVORI/CI_EVIDENZE.md` | 24 | 9a5e9d43c42ed306 |
| 39 | `LAVORI/DISCRIMINAZIONE.md` | 300 | 986b3df08c62978e |
| 40 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 41 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 42 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 43 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 44 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 45 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 46 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 47 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 48 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 49 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 50 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 51 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 52 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 53 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 54 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 55 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 56 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 57 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 58 | `tutorprova/ai/chiavi.py` | 97 | f8d98cedbd3ffb7b |
| 59 | `tutorprova/ai/coordinatore.py` | 155 | f6e178d609b27f03 |
| 60 | `tutorprova/ai/ponte.py` | 66 | fdacc461d4cc9a59 |
| 61 | `tutorprova/ai/proposte.py` | 405 | f01fd94e22e194ff |
| 62 | `tutorprova/ai/servizi.py` | 289 | cba8456a697295d8 |
| 63 | `tutorprova/ai/subagenti.py` | 331 | fd4cf05789a45879 |
| 64 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 65 | `tutorprova/config.py` | 115 | 6ea6fd56f70967a7 |
| 66 | `tutorprova/db.py` | 321 | ca70edf6a048be07 |
| 67 | `tutorprova/documenti.py` | 379 | 60f4e56e303d3e89 |
| 68 | `tutorprova/dominio.py` | 1340 | 70a5cba0857cb231 |
| 69 | `tutorprova/esporta.py` | 287 | a60f1dee2b26b722 |
| 70 | `tutorprova/modello_nazionale.py` | 124 | fcfaffedc09ebf8a |
| 71 | `tutorprova/rotte.py` | 583 | 30a8c7542363c489 |
| 72 | `tutorprova/scambio.py` | 655 | 2a4a1a13e623cd67 |
| 73 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 74 | `tutorprova/static/app.js` | 995 | 707102eea7cdccf3 |
| 75 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 76 | `tutorprova/static/stile.css` | 63 | 60132b8163dbb057 |
| 77 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 78 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 79 | `tests/test_ai.py` | 877 | b1f2d9858bd8f698 |
| 80 | `tests/test_api.py` | 711 | e3f133026b7a0762 |
| 81 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 82 | `tests/test_documenti.py` | 243 | 8e13aa4340c7e2b7 |
| 83 | `tests/test_dominio.py` | 342 | 9b29214c8632d633 |
| 84 | `tests/test_esporta.py` | 313 | fc037c49b5512cf7 |
| 85 | `tests/test_giro10.py` | 474 | c92404b1f60c2f35 |
| 86 | `tests/test_giro11.py` | 287 | ff45e02706b9e56b |
| 87 | `tests/test_giro12.py` | 130 | 2287f37dfdbe850f |
| 88 | `tests/test_giro13.py` | 213 | 6938baa7141755da |
| 89 | `tests/test_giro14.py` | 253 | f202c443a0c2f096 |
| 90 | `tests/test_giro15.py` | 167 | dccac53a3268b0d9 |
| 91 | `tests/test_giro4.py` | 446 | b38153b4f41af7da |
| 92 | `tests/test_giro5.py` | 345 | 6baf6109f2b3e44f |
| 93 | `tests/test_giro6.py` | 286 | 8768851c8572f115 |
| 94 | `tests/test_giro7.py` | 280 | 692da13a93817bce |
| 95 | `tests/test_giro8.py` | 240 | cbb51ea133b29f76 |
| 96 | `tests/test_giro9.py` | 439 | 8e046d87f9ac8bce |
| 97 | `tests/test_modello.py` | 40 | 6d57152694ef788e |
| 98 | `tests/test_scambio.py` | 725 | baef82b664199158 |
| 99 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 100 | `tests/test_ui.py` | 727 | ecb3bbcf2dc001b9 |
| 101 | `docs/COLLAUDO_LIVELLO_C.md` | 104 | 15c2e376ba0020e6 |
| 102 | `docs/CONTRATTO_DATI.md` | 293 | 29303bf7e6100834 |
| 103 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | 6b0221502d27d87d |
| 104 | `docs/DECISIONI.md` | 57 | 59ed867aed855729 |
| 105 | `docs/GUIDA_UTENTE.md` | 166 | 9253d2f9050153f7 |
| 106 | `docs/STATO.md` | 412 | e3135a881467af11 |
| 107 | `docs/schermate/03_dati_percorso.jpg` | binario | f3dbc4b4630b09f4 |
| 108 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | e4594cb7c6e7ed5e |
| 109 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | e69c9889e6434888 |
| 110 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | 9305c96170a9f493 |
| 111 | `docs/schermate/09_assistente_proposta.jpg` | binario | fc0515136997b228 |
| 112 | `docs/schermate/10_avviso_privacy.jpg` | binario | 6b33fcb603d1dbbe |
| 113 | `docs/schermate/12_ore.jpg` | binario | a070c795e3479986 |
| 114 | `docs/schermate/13_giorni.jpg` | binario | 6920a9fbf3700f15 |
| 115 | `docs/schermate/16_condivisione.jpg` | binario | 6bc92748b34871a1 |
| 116 | `docs/schermate/18_impostazioni.jpg` | binario | 5c3c67a1fcf3d517 |
| 117 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 118 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 119 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 120 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 121 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 122 | `strumenti/audit_contesto_modello.md` | 94 | f96caeedae4d345a |
| 123 | `strumenti/audit_prompt_modello.md` | 46 | d5440bc59eb1e93d |
| 124 | `strumenti/pacchetto_audit.py` | 122 | ca7f5313ac844ecd |
| 125 | `strumenti/prova_discriminazione.py` | 78 | a0b89baa5e008a13 |
| 126 | `strumenti/prove_discriminazione.json` | 2424 | 031a19abba8c990b |
| 127 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 128 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 129 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 130 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 802 tests collected in 0.49s); la CI GitHub la esegue su Ubuntu, Windows e macOS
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

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I12 (contratto dei dati v15) in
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

# Rimediazione del giro 15 di audit

Base congelata: commit `602f027` (codice di `3068759`, rev20). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 2 (Critici 1, Alti 1). Accettati: 2. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria per la correzione (tecniche, D-047, che sostituisce l'elenco di
D-046 (a)). Restano aperte, del committente: Gemini e firma degli eseguibili.

## Arbitrato

- **E2:** superato (126/126 nomi e impronte, SHA-256 e dimensione).
- **E10:** entrambi i rilievi riprodotti con test rossi sul codice di 3068759 (`ROSSO_SU_13facb0.txt`: 85 falliti e
  47 passati, più 3 falliti nell'aggiunta §4.2), G15-01 fino al compito approvato, G15-02 con due archivi reali e un
  collegamento simbolico.
- **Indicazione del revisore accolta nel principio, non nella lettera (G15-01):** il revisore proponeva di aggiungere
  alle espressioni regolari le barre ASCII e Unicode, e insieme indicava come problema strutturale proprio
  l'enumerazione delle eccezioni. Ho seguito la seconda indicazione: la regola ora distingue i caratteri neutri
  (elenco breve e chiuso: spazi, parentesi, virgolette, punteggiatura di frase) da tutti gli altri, che legano.
  Verificato con una matrice di 14 connettori × 4 spaziature × 2 posizioni, più la punteggiatura senza spazi, su
  `_contiene` e su `data_nella_citazione` (120 casi), e con 8 casi protettivi di separatori di frase legittimi.
- **G15-02:** accolta la correzione proposta (nome nominale, rifiuto dei collegamenti simbolici), con un controllo in
  più sugli elementi che non sono file. Il rifiuto è una scelta (D-047): sostituire il collegamento in silenzio
  preserverebbe l'identità ma agirebbe su un elemento creato da altri senza dirlo.
- **Responsabilità:** G15-01 è il secondo residuo della stessa scelta di metodo dell'autore (correggere i
  controesempi invece dell'invariante): G13-01 → G14-01 → G15-01. G15-02 è un difetto originario del giro 3/4:
  il confinamento (G3-05, G4-06) era stato preso per identità.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 13facb0) | Prove di discriminazione |
|---|---|---|---|---|---|
| G15-01 | Critica | Corretto | `_attaccato` (carattere adiacente: ogni non neutro lega) e `_numero_legato` (connettore fra cifre con o senza spazi; punteggiatura solo senza spazi) in `_occorrenza_intera`, usata da `_contiene` e `data_nella_citazione` | `test_g15_01_numero_legato_prima` (60, di cui 41 rossi), `…_dopo` (60, 41 rossi), `…_approvazione_non_attribuisce_al_documento_una_data_falsa`; protettivo `…_separatori_di_frase_restano_trovati` (8) | G15-01-connettore, -connettore-dopo, -punteggiatura, -spazi, -attaccato, -approvazione; G14-01-prima e -dopo riposizionate |
| G15-02 | Alta | Corretto | `_destinazione` per la scrittura (nome nominale, 409 su collegamento simbolico o non-file); temporaneo con O_EXCL/O_NOFOLLOW, eliminato solo se creato qui | `test_g15_02_proprio_file_collegato_a_quello_del_collega`, `…_temporaneo_collegato_a_quello_del_collega`; protettivo `…_pubblicazione_ordinaria_invariata` | G15-02, G15-02-identita, G15-02-temporaneo |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altri connettori** oltre alle barre: «×», «÷», «~», «|», «*», «^», «\», «+» e «−» con spazi, «:» e «;» senza
   spazi. Coperti dalla regola e dalla matrice.
2. **Simboli attaccati a un numero** con lettere o cifre dall'altra parte: «12%», «12°», «€12» lasciavano «12» come
   unità intera. Test `test_g15_01_simboli_attaccati_al_numero` (3, rossi su 13facb0).
3. **File temporaneo dello scambio** aperto con `open(…, "wb")`, che segue un collegamento simbolico già presente:
   il contenuto finiva nel file del collega. Corretto con O_EXCL.
4. **Altre scritture del programma:** impostazioni, registro, file della porta, copie dei documenti, esportazioni
   sono nella cartella dati privata dell'installazione, non in una cartella condivisa: fuori dalla forma del
   rilievo (nessun altro attore scrive lì).

## Riserve del revisore non classificate come rilievi

- **Ollama in cloud e `format: "json"`:** non riprodotta né dal revisore né dall'autore (nessuna chiamata reale ai
  servizi, limite già dichiarato in CONTESTO §3). Resta fra le verifiche del collaudo di livello C.
- **`test_fonti` accetta un articolo inesistente:** il criterio C02 chiede la presenza della fonte; la corrispondenza
  articolo per articolo è stata verificata dai revisori sul testo del DM (24/24 in questo giro). Non modificato.

## Test esistenti modificati

Nessuno.

## Prove di discriminazione ritirate o riposizionate

- Riposizionate (stessa perturbazione, stesso test): **G14-01-prima**, **G14-01-dopo**.
- Nessuna ritirata.

## Numeri

- Suite: 802 test verdi su Linux (667 + 135 in `tests/test_giro15.py`).
- Prove di discriminazione: 287 (278 + 9 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Non eseguito

- Collaudo di livello C: a carico del committente.
- Comportamento con collegamenti simbolici su un Windows senza privilegi di creazione dei collegamenti: lì i test
  G15-02 si saltano. Nella CI (rev21, dca7818) nessun test saltato su nessun sistema: «802 passed» anche su
  windows-latest, dove i collegamenti si sono potuti creare.


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
