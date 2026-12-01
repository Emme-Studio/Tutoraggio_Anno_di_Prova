# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 22 |
| Data di questa consegna | 2026-12-01 |
| Commit esaminato | `85da033` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 1812244 | `2ac16d839484cc85331f1fb08e95be63bdf02dd7485503ee01337d0940c6e01c` | artefatto principale: 154 file |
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
| 27 | `LAVORI/AUDIT/giro18/RIMEDIAZIONE.md` | 55 | 7d72d846b315e553 |
| 28 | `LAVORI/AUDIT/giro18/RISPOSTA_CHATGPT_SINTESI.md` | 31 | f31aba6678b3ade5 |
| 29 | `LAVORI/AUDIT/giro18/ROSSO_SU_2db1e16.txt` | 84 | 5bb646a96b97496c |
| 30 | `LAVORI/AUDIT/giro19/RIMEDIAZIONE.md` | 57 | e10f9bc68c8a596b |
| 31 | `LAVORI/AUDIT/giro19/RISPOSTA_CHATGPT_SINTESI.md` | 35 | dd3fc7c2a1660550 |
| 32 | `LAVORI/AUDIT/giro19/ROSSO_SU_19f1298.txt` | 118 | f112d716bf67c973 |
| 33 | `LAVORI/AUDIT/giro2/RIMEDIAZIONE.md` | 72 | a85f12fb95ee486d |
| 34 | `LAVORI/AUDIT/giro2/RISPOSTA_CHATGPT_SINTESI.md` | 56 | ce76cb14060f483a |
| 35 | `LAVORI/AUDIT/giro20/RIMEDIAZIONE.md` | 57 | b29b59cb49d5a5fb |
| 36 | `LAVORI/AUDIT/giro20/RISPOSTA_CHATGPT_SINTESI.md` | 30 | eeec2f94793026bd |
| 37 | `LAVORI/AUDIT/giro20/ROSSO_SU_223b627.txt` | 88 | b5d992c62d8ffff6 |
| 38 | `LAVORI/AUDIT/giro21/RIMEDIAZIONE.md` | 75 | 22c5c67f06b70f92 |
| 39 | `LAVORI/AUDIT/giro21/RISPOSTA_CHATGPT_SINTESI.md` | 38 | 7fd67462c7dc0b08 |
| 40 | `LAVORI/AUDIT/giro21/ROSSO_SU_a3d11e8.txt` | 117 | 8b064ec65cabea16 |
| 41 | `LAVORI/AUDIT/giro3/RIMEDIAZIONE.md` | 60 | 5b8081e6a176d8a2 |
| 42 | `LAVORI/AUDIT/giro3/RISPOSTA_CHATGPT_SINTESI.md` | 51 | a90500e0fa43b87a |
| 43 | `LAVORI/AUDIT/giro4/RIMEDIAZIONE.md` | 54 | 7cc8992c73cf08ea |
| 44 | `LAVORI/AUDIT/giro4/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8ae190b74ecaad5c |
| 45 | `LAVORI/AUDIT/giro5/RIMEDIAZIONE.md` | 68 | 5ff2ea018441b2b0 |
| 46 | `LAVORI/AUDIT/giro5/RISPOSTA_CHATGPT_SINTESI.md` | 51 | 4d78d568dccd5d26 |
| 47 | `LAVORI/AUDIT/giro6/RIMEDIAZIONE.md` | 55 | bc88d9d9776fc376 |
| 48 | `LAVORI/AUDIT/giro6/RISPOSTA_CHATGPT_SINTESI.md` | 55 | dc30db1114802eaf |
| 49 | `LAVORI/AUDIT/giro7/RIMEDIAZIONE.md` | 51 | 0a157593a23c62b1 |
| 50 | `LAVORI/AUDIT/giro7/RISPOSTA_CHATGPT_SINTESI.md` | 47 | 70aed21e69c6e113 |
| 51 | `LAVORI/AUDIT/giro8/RIMEDIAZIONE.md` | 48 | d99c724cf0897531 |
| 52 | `LAVORI/AUDIT/giro8/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8c8d0b95ee521f95 |
| 53 | `LAVORI/AUDIT/giro9/RIMEDIAZIONE.md` | 69 | 5315132a26b6c00a |
| 54 | `LAVORI/AUDIT/giro9/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8f6cc4dadcb90607 |
| 55 | `LAVORI/AUDIT/giro9/ROSSO_SU_dec1457.txt` | 29 | f3bf345b99e33669 |
| 56 | `LAVORI/CI_EVIDENZE.md` | 23 | 0808d9fa8606e15e |
| 57 | `LAVORI/DISCRIMINAZIONE.md` | 354 | c857ef95c1dbac3d |
| 58 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 59 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 60 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 61 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 62 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 63 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 64 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 65 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 66 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 67 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 68 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 69 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 70 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 71 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 72 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 73 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 74 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 75 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 76 | `tutorprova/ai/chiavi.py` | 97 | f8d98cedbd3ffb7b |
| 77 | `tutorprova/ai/coordinatore.py` | 155 | f6e178d609b27f03 |
| 78 | `tutorprova/ai/ponte.py` | 66 | fdacc461d4cc9a59 |
| 79 | `tutorprova/ai/proposte.py` | 424 | 8295b610e67f0340 |
| 80 | `tutorprova/ai/servizi.py` | 291 | e49c53c8ad679cee |
| 81 | `tutorprova/ai/subagenti.py` | 332 | b1f5a27bdd28176d |
| 82 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 83 | `tutorprova/config.py` | 115 | 6ea6fd56f70967a7 |
| 84 | `tutorprova/db.py` | 335 | f6f31897b4995d94 |
| 85 | `tutorprova/documenti.py` | 648 | 35d2ba81511c8c81 |
| 86 | `tutorprova/dominio.py` | 1372 | 6d3d4c235d8280dc |
| 87 | `tutorprova/esporta.py` | 289 | 4b34fb30f1f212a0 |
| 88 | `tutorprova/modello_nazionale.py` | 124 | fcfaffedc09ebf8a |
| 89 | `tutorprova/rotte.py` | 583 | 30a8c7542363c489 |
| 90 | `tutorprova/scambio.py` | 655 | 2a4a1a13e623cd67 |
| 91 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 92 | `tutorprova/static/app.js` | 993 | 9c281ac935a9bdf4 |
| 93 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 94 | `tutorprova/static/stile.css` | 63 | 60132b8163dbb057 |
| 95 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 96 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 97 | `tests/test_ai.py` | 879 | 568b46b19772a6dc |
| 98 | `tests/test_api.py` | 711 | e3f133026b7a0762 |
| 99 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 100 | `tests/test_documenti.py` | 243 | 8e13aa4340c7e2b7 |
| 101 | `tests/test_dominio.py` | 344 | 223bc77b8f4b185d |
| 102 | `tests/test_esporta.py` | 313 | fc037c49b5512cf7 |
| 103 | `tests/test_giro10.py` | 474 | c92404b1f60c2f35 |
| 104 | `tests/test_giro11.py` | 287 | ff45e02706b9e56b |
| 105 | `tests/test_giro12.py` | 130 | 2287f37dfdbe850f |
| 106 | `tests/test_giro13.py` | 213 | 6938baa7141755da |
| 107 | `tests/test_giro14.py` | 253 | f202c443a0c2f096 |
| 108 | `tests/test_giro15.py` | 167 | dccac53a3268b0d9 |
| 109 | `tests/test_giro16.py` | 193 | 72669340a50cbb40 |
| 110 | `tests/test_giro17.py` | 258 | 723c71671d3ad540 |
| 111 | `tests/test_giro18.py` | 185 | cf257e974730471d |
| 112 | `tests/test_giro19.py` | 214 | 6cea29a71c7564bb |
| 113 | `tests/test_giro20.py` | 126 | 2c8d5c355c859b2d |
| 114 | `tests/test_giro21.py` | 205 | b514483448231453 |
| 115 | `tests/test_giro4.py` | 446 | b38153b4f41af7da |
| 116 | `tests/test_giro5.py` | 345 | 6baf6109f2b3e44f |
| 117 | `tests/test_giro6.py` | 286 | 8768851c8572f115 |
| 118 | `tests/test_giro7.py` | 280 | 692da13a93817bce |
| 119 | `tests/test_giro8.py` | 240 | cbb51ea133b29f76 |
| 120 | `tests/test_giro9.py` | 439 | 8e046d87f9ac8bce |
| 121 | `tests/test_modello.py` | 40 | 6d57152694ef788e |
| 122 | `tests/test_scambio.py` | 725 | baef82b664199158 |
| 123 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 124 | `tests/test_ui.py` | 727 | b293bbf838e9b6da |
| 125 | `docs/COLLAUDO_LIVELLO_C.md` | 104 | 15c2e376ba0020e6 |
| 126 | `docs/CONTRATTO_DATI.md` | 335 | f28cd8e676fb8ba2 |
| 127 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | 6b0221502d27d87d |
| 128 | `docs/DECISIONI.md` | 64 | 8a613ef926ee4bb0 |
| 129 | `docs/GUIDA_UTENTE.md` | 167 | d7f5e47ed6eef34c |
| 130 | `docs/STATO.md` | 542 | bedfd788602aa027 |
| 131 | `docs/schermate/03_dati_percorso.jpg` | binario | f3dbc4b4630b09f4 |
| 132 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | e4594cb7c6e7ed5e |
| 133 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | e69c9889e6434888 |
| 134 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | 9305c96170a9f493 |
| 135 | `docs/schermate/09_assistente_proposta.jpg` | binario | fc0515136997b228 |
| 136 | `docs/schermate/10_avviso_privacy.jpg` | binario | 6b33fcb603d1dbbe |
| 137 | `docs/schermate/12_ore.jpg` | binario | a070c795e3479986 |
| 138 | `docs/schermate/13_giorni.jpg` | binario | 6920a9fbf3700f15 |
| 139 | `docs/schermate/16_condivisione.jpg` | binario | 6bc92748b34871a1 |
| 140 | `docs/schermate/18_impostazioni.jpg` | binario | 5c3c67a1fcf3d517 |
| 141 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 142 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 143 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 144 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 145 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 146 | `strumenti/audit_contesto_modello.md` | 100 | 22ec3c418c36219e |
| 147 | `strumenti/audit_prompt_modello.md` | 46 | 49dec95da870271e |
| 148 | `strumenti/pacchetto_audit.py` | 122 | ca7f5313ac844ecd |
| 149 | `strumenti/prova_discriminazione.py` | 78 | a0b89baa5e008a13 |
| 150 | `strumenti/prove_discriminazione.json` | 2891 | 2d2716c2d5ce7102 |
| 151 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 152 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 153 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 154 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 1078 tests collected in 1.00s); la CI GitHub la esegue su Ubuntu, Windows e macOS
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
variante attiva potrebbe non comparire su nessuna pagina); la formattazione degli stili di tabella non è
considerata (D-052); per i PDF dipende da pypdf, senza una verità con cui confrontarlo (un PDF che disegna i
caratteri in un ordine diverso da quello di lettura può dare un testo diverso da quello visibile).

## 4. Criteri di accettazione

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I12 (contratto dei dati v21) in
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

# Rimediazione del giro 21 di audit

Base congelata: commit `493a1d5` (codice di `3c9cc53`, rev26). Revisore: ChatGPT (sforzo Alto). Quarto e ultimo dei 4
giri autorizzati da D-050.
Rilievi ricevuti: 4 (Critici 1, Medi 3). Accettati: 4. Scartati: 0. Rimandati: 0.
Decisioni del committente: D-050 («dopo 4 giri di audit, se non si arriva a convergenza, passa a 1»). Il giro 21 non
converge (un Critico residuo), quindi si applica l'alternativa 1: **D-054**. Restano aperte, del committente: Gemini e
la firma degli eseguibili.

## Arbitrato

- **E2:** superato (150/150 file; SHA-256, dimensione e CRC dell'archivio).
- **E10:** tutti e quattro i rilievi riprodotti con test rossi sul codice di 3c9cc53 (`ROSSO_SU_a3d11e8.txt`: 25 falliti
  e 3 passati, più 2 falliti in un'aggiunta successiva allo stesso file).
- **Limite di D-050:** il revisore osserva che il limite di quattro giri è amministrativo e che il Critico resta
  riprodotto. È corretto, e D-054 non lo nasconde: il Critico G21-01 viene corretto *e* la natura «documento» esce
  dall'uscita dell'assistente, così che un eventuale difetto residuo della stessa classe non possa più produrre una
  data dichiarata «letta nel documento».
- **Responsabilità:** G21-01 è un errore della correzione del giro 20 dell'autore (segni scelti fra caratteri che un
  documento può contenere, senza neutralizzarli in ingresso). G21-02 e G21-03 sono difetti originari dei giri 10 e 6.
  G21-04 è originario del giro 2.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su a3d11e8) | Prove di discriminazione |
|---|---|---|---|---|---|
| G21-01 | Critica | Corretto | `documenti._NEUTRALIZZA`: ogni U+FFF9/FFFA/FFFB presente nel documento diventa un segnaposto, nel Word (w:t), nei file di testo e nelle pagine PDF; i segni del programma non sono più falsificabili dal contenuto | `test_g21_01_segno_di_fine_nel_documento_non_chiude_il_segmento`, `test_g21_01_segni_del_documento_neutralizzati` (8: 4 segni × docx/txt) | G21-01, G21-01-docx, G21-01-txt |
| G21-02 | Media | Corretto | Colonna `documento.avvisi` (schema 3, migrazione 2→3), scritta al caricamento e riletta da `leggi_documento`; nel backup (`tutorprova.backup/2` ancora ripristinabile); integrità con JSON canonico in `dominio.avvisi_validi`; l'interfaccia mostra gli avvisi del caricamento | `test_g21_02_avvisi_conservati_con_il_documento`, `…_avvisi_nel_backup`, `…_backup_di_schema_2_ripristinabile`, `…_migrazione_da_schema_2`, `…_integrita_degli_avvisi` (parametrizzato) | G21-02, -integrita, -canonico, -migrazione |
| G21-03 | Media | Corretto | `documenti.testo_leggibile` (almeno un carattere alfanumerico) per la copertura e per `subagenti._testo_documento`: un testo di soli segni non è testo disponibile | `test_g21_03_solo_segni_non_e_testo`, `…_regola_del_testo_leggibile` (parametrizzato) | G21-03 |
| G21-04 | Media | Corretto | `proposte.data_nella_citazione`: l'anno numerico si accetta solo a quattro cifre | `test_g21_04_anno_a_due_cifre_ambiguo` (parametrizzato) | G21-04 |
| D-054 | — | Applicata | `proposte.approva`: la data proposta dall'assistente si registra sempre con natura «utente»; il flag `conferma_data_documentale` è ignorato; la citazione resta nella fonte come riferimento; interfaccia e guida aggiornate | `test_d054_data_proposta_sempre_inserita_da_te` | D-054 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Tutti e tre i segni di segmento più il segnaposto**, non solo U+FFFB del revisore; e **tutti i formati di
   ingresso** (Word, testo, PDF), non solo il Word.
2. **Avvisi persi anche nel backup e nel ripristino**, oltre che nella rilettura segnalata dal revisore.
3. **JSON degli avvisi non canonico** (spazi, escape): l'integrità del backup lo rifiuta, come per le altre colonne
   JSON.

## Test esistenti modificati

- `tests/test_ai.py::test_contrassegno` e `::test_g2_06_senza_conferma_la_data_e_dell_utente`: esigevano natura
  «documento» con conferma; D-054 la toglie. Ora esigono «utente», con la citazione ancora nella fonte.
- `tests/test_ai.py::test_data_nella_citazione`: la forma «31-10-26» (anno a due cifre) non vale più (G21-04); usa
  «31-10-2026».
- `tests/test_ui.py::test_assistente_ponte_fino_all_approvazione`: la casella di conferma non esiste più; il test
  verifica la frase che la sostituisce e la natura «utente».
- `tests/test_dominio.py::test_migrazione_da_schema_1`: la catena delle migrazioni arriva ora allo schema 3; verifica
  anche gli avvisi vuoti dei documenti esistenti.

## Prove di discriminazione ritirate o riposizionate

- **Ritirata G2-06** (perturbava la condizione `and conferma_data` in `proposte.approva`, test
  `tests/test_ai.py::test_g2_06_senza_conferma_la_data_e_dell_utente`): con D-054 la proprietà sorvegliata — senza
  conferma la data non è «documento» — vale per costruzione, perché la natura «documento» non si assegna più; la riga
  perturbata non esiste. La proprietà più forte che la sostituisce è sorvegliata dalla prova D-054.
- Riposizionate (la riga perturbata è cambiata): R02 (sulla riga del contrassegno `if p["verifica_citazione"] ==
  "trovata" and invariata and not citata:`), G6-03-copertura e G7-02-incluse (su `testo_leggibile`).

## Numeri

- Suite: 1078 test verdi su Linux (1048 + 30 in `tests/test_giro21.py`).
- Prove di discriminazione: 343 (334 − 1 ritirata + 10 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati (invariati)

- La fedeltà del PDF dipende da pypdf; l'impaginazione delle intestazioni attive non è calcolata; gli stili di tabella
  non sono considerati. Con D-054 questi limiti non possono più produrre una data «letta nel documento»: al più una
  citazione mostrata come riferimento, che l'utente controlla sull'originale.

## Non eseguito

- Collaudo di livello C: a carico del committente.


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
