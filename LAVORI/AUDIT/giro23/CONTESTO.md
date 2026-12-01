# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 23 |
| Data di questa consegna | 2026-12-01 |
| Commit esaminato | `62ec0ab` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 1826644 | `7bd656a3f8422952b2907cfad07b86e53bd19f9f370cee2d9c10c5036e16d598` | artefatto principale: 158 file |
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
| 41 | `LAVORI/AUDIT/giro22/RIMEDIAZIONE.md` | 88 | 3d25fa6805b92bd1 |
| 42 | `LAVORI/AUDIT/giro22/RISPOSTA_CHATGPT_SINTESI.md` | 32 | ed712a7cbf14e936 |
| 43 | `LAVORI/AUDIT/giro22/ROSSO_SU_9129961.txt` | 110 | 223f358bdb3e478c |
| 44 | `LAVORI/AUDIT/giro3/RIMEDIAZIONE.md` | 60 | 5b8081e6a176d8a2 |
| 45 | `LAVORI/AUDIT/giro3/RISPOSTA_CHATGPT_SINTESI.md` | 51 | a90500e0fa43b87a |
| 46 | `LAVORI/AUDIT/giro4/RIMEDIAZIONE.md` | 54 | 7cc8992c73cf08ea |
| 47 | `LAVORI/AUDIT/giro4/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8ae190b74ecaad5c |
| 48 | `LAVORI/AUDIT/giro5/RIMEDIAZIONE.md` | 68 | 5ff2ea018441b2b0 |
| 49 | `LAVORI/AUDIT/giro5/RISPOSTA_CHATGPT_SINTESI.md` | 51 | 4d78d568dccd5d26 |
| 50 | `LAVORI/AUDIT/giro6/RIMEDIAZIONE.md` | 55 | bc88d9d9776fc376 |
| 51 | `LAVORI/AUDIT/giro6/RISPOSTA_CHATGPT_SINTESI.md` | 55 | dc30db1114802eaf |
| 52 | `LAVORI/AUDIT/giro7/RIMEDIAZIONE.md` | 51 | 0a157593a23c62b1 |
| 53 | `LAVORI/AUDIT/giro7/RISPOSTA_CHATGPT_SINTESI.md` | 47 | 70aed21e69c6e113 |
| 54 | `LAVORI/AUDIT/giro8/RIMEDIAZIONE.md` | 48 | d99c724cf0897531 |
| 55 | `LAVORI/AUDIT/giro8/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8c8d0b95ee521f95 |
| 56 | `LAVORI/AUDIT/giro9/RIMEDIAZIONE.md` | 69 | 5315132a26b6c00a |
| 57 | `LAVORI/AUDIT/giro9/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8f6cc4dadcb90607 |
| 58 | `LAVORI/AUDIT/giro9/ROSSO_SU_dec1457.txt` | 29 | f3bf345b99e33669 |
| 59 | `LAVORI/CI_EVIDENZE.md` | 23 | a49fa0f7cd352369 |
| 60 | `LAVORI/DISCRIMINAZIONE.md` | 364 | e73ae6ce2770b0c8 |
| 61 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 62 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 63 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 64 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 65 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 66 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 67 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 68 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 69 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 70 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 71 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 72 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 73 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 74 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 75 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 76 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 77 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 78 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 79 | `tutorprova/ai/chiavi.py` | 97 | f8d98cedbd3ffb7b |
| 80 | `tutorprova/ai/coordinatore.py` | 155 | f6e178d609b27f03 |
| 81 | `tutorprova/ai/ponte.py` | 66 | fdacc461d4cc9a59 |
| 82 | `tutorprova/ai/proposte.py` | 424 | 8295b610e67f0340 |
| 83 | `tutorprova/ai/servizi.py` | 299 | 05284cf4ed4be713 |
| 84 | `tutorprova/ai/subagenti.py` | 332 | b1f5a27bdd28176d |
| 85 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 86 | `tutorprova/config.py` | 115 | 6ea6fd56f70967a7 |
| 87 | `tutorprova/db.py` | 335 | f6f31897b4995d94 |
| 88 | `tutorprova/documenti.py` | 655 | f35eea4ea28428b6 |
| 89 | `tutorprova/dominio.py` | 1392 | 1eb603e47bf13f61 |
| 90 | `tutorprova/esporta.py` | 289 | 4b34fb30f1f212a0 |
| 91 | `tutorprova/modello_nazionale.py` | 124 | fcfaffedc09ebf8a |
| 92 | `tutorprova/rotte.py` | 583 | 30a8c7542363c489 |
| 93 | `tutorprova/scambio.py` | 655 | 2a4a1a13e623cd67 |
| 94 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 95 | `tutorprova/static/app.js` | 993 | 9c281ac935a9bdf4 |
| 96 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 97 | `tutorprova/static/stile.css` | 63 | 60132b8163dbb057 |
| 98 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 99 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 100 | `tests/test_ai.py` | 879 | 568b46b19772a6dc |
| 101 | `tests/test_api.py` | 711 | e3f133026b7a0762 |
| 102 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 103 | `tests/test_documenti.py` | 243 | 8e13aa4340c7e2b7 |
| 104 | `tests/test_dominio.py` | 346 | c9aeedd140c17d18 |
| 105 | `tests/test_esporta.py` | 313 | fc037c49b5512cf7 |
| 106 | `tests/test_giro10.py` | 474 | c92404b1f60c2f35 |
| 107 | `tests/test_giro11.py` | 287 | ff45e02706b9e56b |
| 108 | `tests/test_giro12.py` | 130 | 2287f37dfdbe850f |
| 109 | `tests/test_giro13.py` | 213 | 6938baa7141755da |
| 110 | `tests/test_giro14.py` | 253 | f202c443a0c2f096 |
| 111 | `tests/test_giro15.py` | 167 | dccac53a3268b0d9 |
| 112 | `tests/test_giro16.py` | 193 | 72669340a50cbb40 |
| 113 | `tests/test_giro17.py` | 258 | 723c71671d3ad540 |
| 114 | `tests/test_giro18.py` | 185 | cf257e974730471d |
| 115 | `tests/test_giro19.py` | 214 | 6cea29a71c7564bb |
| 116 | `tests/test_giro20.py` | 126 | 2c8d5c355c859b2d |
| 117 | `tests/test_giro21.py` | 205 | b514483448231453 |
| 118 | `tests/test_giro22.py` | 211 | 98dd5329bdc61553 |
| 119 | `tests/test_giro4.py` | 446 | b38153b4f41af7da |
| 120 | `tests/test_giro5.py` | 345 | 6baf6109f2b3e44f |
| 121 | `tests/test_giro6.py` | 286 | 8768851c8572f115 |
| 122 | `tests/test_giro7.py` | 280 | 692da13a93817bce |
| 123 | `tests/test_giro8.py` | 240 | cbb51ea133b29f76 |
| 124 | `tests/test_giro9.py` | 439 | 8e046d87f9ac8bce |
| 125 | `tests/test_modello.py` | 40 | 6d57152694ef788e |
| 126 | `tests/test_scambio.py` | 725 | baef82b664199158 |
| 127 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 128 | `tests/test_ui.py` | 727 | b293bbf838e9b6da |
| 129 | `docs/COLLAUDO_LIVELLO_C.md` | 104 | 15c2e376ba0020e6 |
| 130 | `docs/CONTRATTO_DATI.md` | 346 | e0b09caab1b07fd9 |
| 131 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | 6b0221502d27d87d |
| 132 | `docs/DECISIONI.md` | 65 | 87c2a908c6eaa3dd |
| 133 | `docs/GUIDA_UTENTE.md` | 167 | d7f5e47ed6eef34c |
| 134 | `docs/STATO.md` | 563 | e24cfa0c69184851 |
| 135 | `docs/schermate/03_dati_percorso.jpg` | binario | f3dbc4b4630b09f4 |
| 136 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | e4594cb7c6e7ed5e |
| 137 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | e69c9889e6434888 |
| 138 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | 9305c96170a9f493 |
| 139 | `docs/schermate/09_assistente_proposta.jpg` | binario | fc0515136997b228 |
| 140 | `docs/schermate/10_avviso_privacy.jpg` | binario | 6b33fcb603d1dbbe |
| 141 | `docs/schermate/12_ore.jpg` | binario | a070c795e3479986 |
| 142 | `docs/schermate/13_giorni.jpg` | binario | 6920a9fbf3700f15 |
| 143 | `docs/schermate/16_condivisione.jpg` | binario | 6bc92748b34871a1 |
| 144 | `docs/schermate/18_impostazioni.jpg` | binario | 5c3c67a1fcf3d517 |
| 145 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 146 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 147 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 148 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 149 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 150 | `strumenti/audit_contesto_modello.md` | 100 | ffba62750bac5893 |
| 151 | `strumenti/audit_prompt_modello.md` | 46 | 9985a34a461efbed |
| 152 | `strumenti/pacchetto_audit.py` | 122 | ca7f5313ac844ecd |
| 153 | `strumenti/prova_discriminazione.py` | 78 | a0b89baa5e008a13 |
| 154 | `strumenti/prove_discriminazione.json` | 2976 | 4961e252801f285a |
| 155 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 156 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 157 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 158 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 1112 tests collected in 0.61s); la CI GitHub la esegue su Ubuntu, Windows e macOS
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

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I12 (contratto dei dati v22) in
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

# Rimediazione del giro 22 di audit

Base congelata: commit `85da033` (codice di `fb3c64a`, rev27). Revisore: ChatGPT (sforzo Alto). Giro di verifica dopo
D-054 (lettura adottata in STATO.md: D-050 regolava il contratto dei giri 18–21, non il criterio di arresto).
Rilievi ricevuti: 4 (Critici 1, Alti 1, Medi 2; il revisore considera G22-04 non ostativo). Accettati: 4. Scartati: 0.
Rimandati: 0.
Decisioni del committente: nessuna nuova necessaria (correzioni tecniche, D-055; D-054 resta). Restano aperte, del
committente: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (154/154 file; SHA-256, dimensione e CRC dell'archivio; dieci ancoraggi citati con le impronte).
- **E10:** G22-01, G22-02 e G22-03 riprodotti con test rossi sul codice di fb3c64a (`ROSSO_SU_9129961.txt`, eseguito
  in un worktree separato di 9129961 con la versione finale dei test: 24 falliti e 10 passati, elencati sotto).
  G22-04 è un difetto di sorveglianza: il test nuovo è verde sul codice attuale; la sua discriminazione è la prova
  G22-04, che applica la perturbazione del revisore («art. 12» → «art. 99» in N01).
- **Indicazione strutturale accolta:** le tre correzioni rendono unica la regola che prima era doppia (estensione:
  una funzione per caricamento e integrità; natura: un solo insieme di nature riservate per tutti i canali; messaggi:
  forma chiusa per ogni valore ricevuto dal servizio in quell'adattatore).
- **Responsabilità:** G22-02 è un'applicazione incompleta di D-054 da parte dell'autore (giro 21: corretto il canale
  delle proposte, non gli altri). G22-01 è originario del giro 6 (G6-07, sanificazione del nome interno). G22-03 è
  originario della prima stesura degli adattatori. G22-04 è originario della prima stesura dei test del modello.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 9129961) | Prove di discriminazione |
|---|---|---|---|---|---|
| G22-01 | Critica | Corretto | `dominio.estensione_originale`: regola unica dell'estensione del nome originale, usata da `limite_pagine_testo` (integrità) e da `carica_documento`, che rifiuta un file la cui estensione non coincide con quella del nome originale (vale anche per `carica_da_bytes`, che ci passa) | `test_g22_01_estensione_che_la_sanificazione_cambierebbe` (6 di 7; «.doçx» era già rifiutato per il formato), `…_nome_originale_diverso_dal_file`, `…_regola_unica_dell_estensione`; protettivo `…_nomi_ammessi_restano_ammessi` (4, con backup e ripristino) | G22-01, -originale, -regola |
| G22-02 | Alta | Corretto | `dominio.NATURE_RISERVATE` («documento», «norma», «stimata»): `crea_compito` le rifiuta; `modifica_compito` le conserva solo se natura e data (e per «documento» la fonte) restano quelle del compito, dopo il controllo di coerenza esistente | `test_g22_02_creazione_con_natura_riservata` (3), `…_creazione_dall_api`, `…_modifica_verso_natura_riservata` (3), `…_natura_storica_non_si_sposta` (2); protettivi `…_natura_storica_conservata_se_invariata`, `…_cambio_data_dello_storico_diventa_utente`, `…_compiti_del_modello_invariati` | G22-02, -api, -modifica, -fonte |
| G22-03 | Media | Corretto | `servizi._gemini`: il motivo del blocco entra nel messaggio solo se è un codice in forma chiusa (`[A-Z][A-Z_]{0,39}`) che non contiene la chiave; altrimenti «richiesta bloccata dal servizio» | `test_g22_03_motivo_del_blocco_non_documentato` (6), `…_chiave_maiuscola_mai_mostrata`; protettivo `…_codice_documentato_mostrato` | G22-03, -chiave |
| G22-04 | Media | Corretto | Matrice dei riferimenti attesi per i 24 compiti, scritta nei test a parte dal codice di produzione | `test_g22_04_riferimenti_normativi_del_modello` (verde sul codice attuale; discrimina per perturbazione) | G22-04 |

Test passati su 9129961 (10): i 4 protettivi di G22-01, i 3 di G22-02, quello di G22-03, il test di G22-04 (vedi
sopra) e il caso «.doçx» di G22-01 (lì già rifiutato perché «.dox» non è un formato ammesso).

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altri caratteri nell'estensione** (`!`, `~`, accenti, spazio iniziale), non solo «.téxt» del revisore; e
   **`carica_documento` chiamata da sola** con un nome originale di altra estensione.
2. **Nature «norma» e «stimata»** su un compito fuori dal modello: nessun controllo di coerenza le riguardava; stessa
   forma di «documento».
3. **Spostamento di una natura storica:** cambiando la data o la fonte di un compito storico di natura «documento» la
   natura restava, e la provenienza passava a una data o a un brano mai letti.
4. **Altri adattatori:** OpenAI, Anthropic e Ollama non mettono nei messaggi testo ricevuto dal servizio (solo le
   descrizioni d'errore HTTP, già ripulite dalla chiave da `_pulisci`): nessuna correzione necessaria, verificato
   leggendo `servizi.py`.

Una correzione proposta dal revisore non è stata ripetuta: il controllo in `carica_da_bytes` era una seconda difesa
uguale a quella di `carica_documento` (che `carica_da_bytes` chiama sempre); con due difese uguali nessuna prova
avrebbe potuto mostrare che l'una o l'altra serve. Resta una regola sola, sorvegliata dalle prove G22-01.

## Test esistenti modificati

- `tests/test_dominio.py::test_ricalcolo_non_tocca_scadenze_documentate`: assegnava la natura «documento» a N07 con
  `modifica_compito`, che ora la rifiuta (G22-02). La proprietà sorvegliata (il ricalcolo non tocca una data di natura
  «documento») vale per gli archivi precedenti alla v21: il test scrive la natura direttamente, come la troverebbe in
  uno di quegli archivi.

## Prove di discriminazione ritirate o riposizionate

- Nessuna ritirata.
- **G4-03-modifica** riposizionata: perturbava solo il controllo di coerenza in `modifica_compito`; la nuova regola
  delle nature riservate, nel blocco adiacente, protegge la stessa proprietà nel caso del test (una data di natura
  «norma» spostata) e il test falliva con il suo messaggio. Le due difese si perturbano ora insieme (nota nel JSON).
- **D-054**: perturbando `proposte.approva` verso la natura «documento», da G22-02 l'approvazione fallisce in
  `crea_compito` invece di registrare la natura sbagliata. Dichiarate entrambe le ragioni del rosso (nota nel JSON).
- Nella prima esecuzione completa queste due risultavano «NON DISCRIMINA» (351/353); l'esito in
  `LAVORI/DISCRIMINAZIONE.md` è quello di una seconda esecuzione completa dopo la correzione del solo file delle prove.

## Numeri

- Suite: 1112 test verdi su Linux (1078 + 34 in `tests/test_giro22.py`).
- Prove di discriminazione: 353 (343 + 10 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- **Scambio fra tutor e neoassunto (nuovo, D-055):** le definizioni dei compiti dell'altra parte si importano come le
  ha prodotte il suo programma (integrità del file per I8); la regola delle nature riservate non si ripete
  nell'importazione, per non rifiutare compiti storici legittimi. L'impronta del file (I8) protegge dagli errori di
  trasferimento, non da chi modifica deliberatamente il file e ricalcola l'impronta: un file così modificato può
  portare una natura riservata in un compito dell'altra parte.
- Invariati: fedeltà del PDF dipendente da pypdf; impaginazione delle intestazioni attive non calcolata; stili di
  tabella non considerati (con D-054 non producono più una data «letta nel documento»).

## Non eseguito

- Collaudo di livello C: a carico del committente.


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
