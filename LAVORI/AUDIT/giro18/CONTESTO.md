# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 18 |
| Data di questa consegna | 2026-12-01 |
| Commit esaminato | `eebc209` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 1768728 | `7de3378efbd8362f1d0fd1f5b83edcf6a00734c24d7147282911322d03ab6158` | artefatto principale: 138 file |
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
| 21 | `LAVORI/AUDIT/giro16/RIMEDIAZIONE.md` | 63 | a69bd765ac949842 |
| 22 | `LAVORI/AUDIT/giro16/RISPOSTA_CHATGPT_SINTESI.md` | 34 | fb7189e71a324d27 |
| 23 | `LAVORI/AUDIT/giro16/ROSSO_SU_2ace224.txt` | 481 | feab7d584f4caf4a |
| 24 | `LAVORI/AUDIT/giro17/RIMEDIAZIONE.md` | 68 | 8c0933241eddbfda |
| 25 | `LAVORI/AUDIT/giro17/RISPOSTA_CHATGPT_SINTESI.md` | 33 | 5fca525527f1cd9d |
| 26 | `LAVORI/AUDIT/giro17/ROSSO_SU_a4310a6.txt` | 133 | 4e7d806ee1eba2d3 |
| 27 | `LAVORI/AUDIT/giro2/RIMEDIAZIONE.md` | 72 | a85f12fb95ee486d |
| 28 | `LAVORI/AUDIT/giro2/RISPOSTA_CHATGPT_SINTESI.md` | 56 | ce76cb14060f483a |
| 29 | `LAVORI/AUDIT/giro3/RIMEDIAZIONE.md` | 60 | 5b8081e6a176d8a2 |
| 30 | `LAVORI/AUDIT/giro3/RISPOSTA_CHATGPT_SINTESI.md` | 51 | a90500e0fa43b87a |
| 31 | `LAVORI/AUDIT/giro4/RIMEDIAZIONE.md` | 54 | 7cc8992c73cf08ea |
| 32 | `LAVORI/AUDIT/giro4/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8ae190b74ecaad5c |
| 33 | `LAVORI/AUDIT/giro5/RIMEDIAZIONE.md` | 68 | 5ff2ea018441b2b0 |
| 34 | `LAVORI/AUDIT/giro5/RISPOSTA_CHATGPT_SINTESI.md` | 51 | 4d78d568dccd5d26 |
| 35 | `LAVORI/AUDIT/giro6/RIMEDIAZIONE.md` | 55 | bc88d9d9776fc376 |
| 36 | `LAVORI/AUDIT/giro6/RISPOSTA_CHATGPT_SINTESI.md` | 55 | dc30db1114802eaf |
| 37 | `LAVORI/AUDIT/giro7/RIMEDIAZIONE.md` | 51 | 0a157593a23c62b1 |
| 38 | `LAVORI/AUDIT/giro7/RISPOSTA_CHATGPT_SINTESI.md` | 47 | 70aed21e69c6e113 |
| 39 | `LAVORI/AUDIT/giro8/RIMEDIAZIONE.md` | 48 | d99c724cf0897531 |
| 40 | `LAVORI/AUDIT/giro8/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8c8d0b95ee521f95 |
| 41 | `LAVORI/AUDIT/giro9/RIMEDIAZIONE.md` | 69 | 5315132a26b6c00a |
| 42 | `LAVORI/AUDIT/giro9/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8f6cc4dadcb90607 |
| 43 | `LAVORI/AUDIT/giro9/ROSSO_SU_dec1457.txt` | 29 | f3bf345b99e33669 |
| 44 | `LAVORI/CI_EVIDENZE.md` | 24 | 2c0d22330748223c |
| 45 | `LAVORI/DISCRIMINAZIONE.md` | 319 | 2d139c80c5c38ee0 |
| 46 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 47 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 48 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 49 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 50 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 51 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 52 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 53 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 54 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 55 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 56 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 57 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 58 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 59 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 60 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 61 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 62 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 63 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 64 | `tutorprova/ai/chiavi.py` | 97 | f8d98cedbd3ffb7b |
| 65 | `tutorprova/ai/coordinatore.py` | 155 | f6e178d609b27f03 |
| 66 | `tutorprova/ai/ponte.py` | 66 | fdacc461d4cc9a59 |
| 67 | `tutorprova/ai/proposte.py` | 412 | 3de1882dd13b8c07 |
| 68 | `tutorprova/ai/servizi.py` | 289 | cba8456a697295d8 |
| 69 | `tutorprova/ai/subagenti.py` | 331 | fd4cf05789a45879 |
| 70 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 71 | `tutorprova/config.py` | 115 | 6ea6fd56f70967a7 |
| 72 | `tutorprova/db.py` | 321 | ca70edf6a048be07 |
| 73 | `tutorprova/documenti.py` | 489 | c76cf5c2cf60af77 |
| 74 | `tutorprova/dominio.py` | 1340 | 70a5cba0857cb231 |
| 75 | `tutorprova/esporta.py` | 287 | a60f1dee2b26b722 |
| 76 | `tutorprova/modello_nazionale.py` | 124 | fcfaffedc09ebf8a |
| 77 | `tutorprova/rotte.py` | 583 | 30a8c7542363c489 |
| 78 | `tutorprova/scambio.py` | 655 | 2a4a1a13e623cd67 |
| 79 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 80 | `tutorprova/static/app.js` | 995 | 707102eea7cdccf3 |
| 81 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 82 | `tutorprova/static/stile.css` | 63 | 60132b8163dbb057 |
| 83 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 84 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 85 | `tests/test_ai.py` | 877 | b1f2d9858bd8f698 |
| 86 | `tests/test_api.py` | 711 | e3f133026b7a0762 |
| 87 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 88 | `tests/test_documenti.py` | 243 | 8e13aa4340c7e2b7 |
| 89 | `tests/test_dominio.py` | 342 | 9b29214c8632d633 |
| 90 | `tests/test_esporta.py` | 313 | fc037c49b5512cf7 |
| 91 | `tests/test_giro10.py` | 474 | c92404b1f60c2f35 |
| 92 | `tests/test_giro11.py` | 287 | ff45e02706b9e56b |
| 93 | `tests/test_giro12.py` | 130 | 2287f37dfdbe850f |
| 94 | `tests/test_giro13.py` | 213 | 6938baa7141755da |
| 95 | `tests/test_giro14.py` | 253 | f202c443a0c2f096 |
| 96 | `tests/test_giro15.py` | 167 | dccac53a3268b0d9 |
| 97 | `tests/test_giro16.py` | 193 | 72669340a50cbb40 |
| 98 | `tests/test_giro17.py` | 258 | cf6ab81ab090de83 |
| 99 | `tests/test_giro4.py` | 446 | b38153b4f41af7da |
| 100 | `tests/test_giro5.py` | 345 | 6baf6109f2b3e44f |
| 101 | `tests/test_giro6.py` | 286 | 8768851c8572f115 |
| 102 | `tests/test_giro7.py` | 280 | 692da13a93817bce |
| 103 | `tests/test_giro8.py` | 240 | cbb51ea133b29f76 |
| 104 | `tests/test_giro9.py` | 439 | 8e046d87f9ac8bce |
| 105 | `tests/test_modello.py` | 40 | 6d57152694ef788e |
| 106 | `tests/test_scambio.py` | 725 | baef82b664199158 |
| 107 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 108 | `tests/test_ui.py` | 727 | ecb3bbcf2dc001b9 |
| 109 | `docs/COLLAUDO_LIVELLO_C.md` | 104 | 15c2e376ba0020e6 |
| 110 | `docs/CONTRATTO_DATI.md` | 307 | 5a4a25a7459a5420 |
| 111 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | 6b0221502d27d87d |
| 112 | `docs/DECISIONI.md` | 60 | 6073aa83f8210caa |
| 113 | `docs/GUIDA_UTENTE.md` | 166 | 9253d2f9050153f7 |
| 114 | `docs/STATO.md` | 456 | 8f390c2267fb438d |
| 115 | `docs/schermate/03_dati_percorso.jpg` | binario | f3dbc4b4630b09f4 |
| 116 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | e4594cb7c6e7ed5e |
| 117 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | e69c9889e6434888 |
| 118 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | 9305c96170a9f493 |
| 119 | `docs/schermate/09_assistente_proposta.jpg` | binario | fc0515136997b228 |
| 120 | `docs/schermate/10_avviso_privacy.jpg` | binario | 6b33fcb603d1dbbe |
| 121 | `docs/schermate/12_ore.jpg` | binario | a070c795e3479986 |
| 122 | `docs/schermate/13_giorni.jpg` | binario | 6920a9fbf3700f15 |
| 123 | `docs/schermate/16_condivisione.jpg` | binario | 6bc92748b34871a1 |
| 124 | `docs/schermate/18_impostazioni.jpg` | binario | 5c3c67a1fcf3d517 |
| 125 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 126 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 127 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 128 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 129 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 130 | `strumenti/audit_contesto_modello.md` | 99 | f0489f16f2574feb |
| 131 | `strumenti/audit_prompt_modello.md` | 46 | b97ef8d21764e67d |
| 132 | `strumenti/pacchetto_audit.py` | 122 | ca7f5313ac844ecd |
| 133 | `strumenti/prova_discriminazione.py` | 78 | a0b89baa5e008a13 |
| 134 | `strumenti/prove_discriminazione.json` | 2584 | 087ae77d3a9b459f |
| 135 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 136 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 137 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 138 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 1003 tests collected in 0.47s); la CI GitHub la esegue su Ubuntu, Windows e macOS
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
dell'anno di prova non sono nel programma per scelta (D-015). La verifica delle citazioni confronta il testo
**estratto**: per i Word è letto per intero dentro ogni paragrafo, con esclusioni dichiarate e un controllo di
completezza nei due sensi, con un segnaposto per ciò che non si sa rendere come testo (D-048, D-049); delle
intestazioni e dei piè di pagina si leggono le varianti attive, ma il programma non calcola l'impaginazione (una
variante attiva potrebbe non comparire su nessuna pagina); per i PDF dipende da pypdf, senza una verità con cui confrontarlo (un PDF che disegna i
caratteri in un ordine diverso da quello di lettura può dare un testo diverso da quello visibile).

## 4. Criteri di accettazione

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I12 (contratto dei dati v17) in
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

# Rimediazione del giro 17 di audit

Base congelata: commit `3dceff1` (codice di `51ace55`, rev22). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 3 (Critici 3). Accettati: 3. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria per la correzione (tecniche, D-049). **Quesito aperto per il
committente:** l'alternativa di contratto proposta dal revisore (vedi sotto). Restano aperte anche Gemini e la firma
degli eseguibili.

## Arbitrato

- **E2:** superato (134/134 nomi, ordine, impronte e righe; SHA-256 e dimensione).
- **E10:** i tre rilievi riprodotti con test rossi sul codice di 51ace55 (`ROSSO_SU_a4310a6.txt`: 16 falliti e 5
  passati, più 2 falliti nelle aggiunte), tutti fino al compito approvato con natura «documento».
- **Indicazione strutturale accolta:** il revisore chiedeva di non correggere i tre controesempi uno per uno ma di
  sorvegliare tre proprietà distinte. Così è stato fatto: (1) esclusioni con una funzione sola per caselle e
  controllo, e la stessa costante per i paragrafi; (2) nessuna omissione: ogni elemento di un paragrafo è testo,
  marcatore dichiarato senza contenuto, contenitore, oppure segnaposto U+FFFC; (3) controllo nei due sensi; e la
  pertinenza delle intestazioni (solo varianti attive).
- **Correzione proposta per G17-02 non adottata nella lettera:** il revisore suggeriva di togliere tutto il testo
  di un Word che contiene un simbolo non decodificato. Avrebbe tolto il testo a quasi ogni circolare con note a piè
  di pagina (`w:footnoteReference` è della stessa classe). Il segnaposto dà la stessa garanzia (la frase con
  l'elemento ignoto non risulta mai verificata) e conserva il resto. Scelta registrata in D-049, contestabile.
- **Alternativa di contratto proposta dal revisore (non adottata, quesito al committente):** usare il testo estratto
  solo come supporto e non far mai derivare da esso, da solo, la natura «documento» delle scadenze. Chiuderebbe la
  classe di rilievi dei giri 13–17 alla radice, ma cambia l'invariante I11 e il comportamento visibile: è una
  decisione di contratto, non dell'esecutore (§5.2).
- **Responsabilità:** G17-01 è un'incoerenza introdotta dall'autore al giro 16 (esclusioni dichiarate per i
  paragrafi ma non applicate alle caselle; controllo in un solo senso). G17-02 è un residuo della stessa correzione
  (il controllo guardava solo `w:t`). G17-03 è un difetto originario del giro 6.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su a4310a6) | Prove di discriminazione |
|---|---|---|---|---|---|
| G17-01 | Critica | Corretto | `_escluso` (regola unica per caselle e controllo; `_ESCLUSI` anche per i paragrafi); `_testo_non_letto` nei due sensi | `test_g17_01_casella_esclusa_non_entra` (`w:del`, `w:moveFrom`), `…_controllo_nei_due_sensi`, `…_fino_al_compito_approvato`; protettivo `…_casella_corrente_letta_una_volta` (3) | G17-01, -controllo, -approvazione; G16-01-esclusioni, G6-04-riserva riposizionate |
| G17-02 | Critica | Corretto | `_testo_paragrafo`: testo / `_SENZA_CONTENUTO` / `_CONTENITORI` / segnaposto U+FFFC per tutto il resto; avviso al caricamento; `_contiene` rifiuta una citazione con il segnaposto | `test_g17_02_oggetto_non_reso_lascia_un_segnaposto` (9), `…_citazione_con_segnaposto_non_verificata`, `…_fino_al_compito_approvato`; protettivo `…_marcatori_senza_contenuto_non_separano` | G17-02, -approvazione, -avviso, -citazione, -marcatori; G16-01, G16-01-approvazione riposizionate |
| G17-03 | Critica | Corretto | `_estrai_docx`: varianti attive (normale; prima pagina con `titlePg`; pari con `evenAndOddHeaders`), definizione propria o ereditata, una volta | `test_g17_03_intestazione_prima_pagina_inattiva`, `…_pari_inattiva`, `…_fino_al_compito_approvato`; protettivo `…_varianti_attive_lette_una_volta` | G17-03, -pari, -approvazione, -una-volta; G6-04-intestazioni riposizionata |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **`w:moveFrom`** (testo spostato altrove): stessa forma di G17-01.
2. **Elementi senza `w:t` oltre a `w:sym`:** campi data (`w:dayShort`, `w:monthLong`, `w:yearLong`), `w:pgNum`,
   rimandi alle note (`w:footnoteReference`), formule (`m:oMath`, il cui testo è in un altro spazio dei nomi),
   disegni, elementi sconosciuti: tutti rossi su a4310a6, tutti con segnaposto ora.
3. **Pagine pari inattive:** stessa forma di G17-03.
4. **Citazione copiata con il segnaposto:** sarebbe risultata «trovata» (identica al testo estratto); ora no.

## Test esistenti modificati

Nessuno.

## Prove di discriminazione ritirate o riposizionate

- Riposizionate sulla struttura nuova (stessa proprietà, perturbazione equivalente): G6-04-annidate, -caselle,
  -intestazioni, -riserva; G13-01, G13-01-approvazione; G16-01, G16-01-approvazione, G16-01-esclusioni.
- Nessuna ritirata.

## Numeri

- Suite: 1003 test verdi su Linux (980 + 23 in `tests/test_giro17.py`).
- Prove di discriminazione: 306 (294 + 12 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Non eseguito

- Collaudo di livello C: a carico del committente.
- Impaginazione: una variante attiva di intestazione potrebbe non comparire su nessuna pagina; limite dichiarato in
  CONTESTO §3.


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
