# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 21 |
| Data di questa consegna | 2026-12-01 |
| Commit esaminato | `493a1d5` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 1799003 | `929e73967563704f0f32fbddb3a2f4c2d675bd69da0e8d7cbfcb38efdb296bc7` | artefatto principale: 150 file |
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
| 38 | `LAVORI/AUDIT/giro3/RIMEDIAZIONE.md` | 60 | 5b8081e6a176d8a2 |
| 39 | `LAVORI/AUDIT/giro3/RISPOSTA_CHATGPT_SINTESI.md` | 51 | a90500e0fa43b87a |
| 40 | `LAVORI/AUDIT/giro4/RIMEDIAZIONE.md` | 54 | 7cc8992c73cf08ea |
| 41 | `LAVORI/AUDIT/giro4/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8ae190b74ecaad5c |
| 42 | `LAVORI/AUDIT/giro5/RIMEDIAZIONE.md` | 68 | 5ff2ea018441b2b0 |
| 43 | `LAVORI/AUDIT/giro5/RISPOSTA_CHATGPT_SINTESI.md` | 51 | 4d78d568dccd5d26 |
| 44 | `LAVORI/AUDIT/giro6/RIMEDIAZIONE.md` | 55 | bc88d9d9776fc376 |
| 45 | `LAVORI/AUDIT/giro6/RISPOSTA_CHATGPT_SINTESI.md` | 55 | dc30db1114802eaf |
| 46 | `LAVORI/AUDIT/giro7/RIMEDIAZIONE.md` | 51 | 0a157593a23c62b1 |
| 47 | `LAVORI/AUDIT/giro7/RISPOSTA_CHATGPT_SINTESI.md` | 47 | 70aed21e69c6e113 |
| 48 | `LAVORI/AUDIT/giro8/RIMEDIAZIONE.md` | 48 | d99c724cf0897531 |
| 49 | `LAVORI/AUDIT/giro8/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8c8d0b95ee521f95 |
| 50 | `LAVORI/AUDIT/giro9/RIMEDIAZIONE.md` | 69 | 5315132a26b6c00a |
| 51 | `LAVORI/AUDIT/giro9/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8f6cc4dadcb90607 |
| 52 | `LAVORI/AUDIT/giro9/ROSSO_SU_dec1457.txt` | 29 | f3bf345b99e33669 |
| 53 | `LAVORI/CI_EVIDENZE.md` | 23 | 25e0f6c05bf8d40f |
| 54 | `LAVORI/DISCRIMINAZIONE.md` | 347 | 13d01f2d366cf52e |
| 55 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 56 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 57 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 58 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 59 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 60 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 61 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 62 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 63 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 64 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 65 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 66 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 67 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 68 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 69 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 70 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 71 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 72 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 73 | `tutorprova/ai/chiavi.py` | 97 | f8d98cedbd3ffb7b |
| 74 | `tutorprova/ai/coordinatore.py` | 155 | f6e178d609b27f03 |
| 75 | `tutorprova/ai/ponte.py` | 66 | fdacc461d4cc9a59 |
| 76 | `tutorprova/ai/proposte.py` | 423 | 8f60540204d10059 |
| 77 | `tutorprova/ai/servizi.py` | 291 | e49c53c8ad679cee |
| 78 | `tutorprova/ai/subagenti.py` | 331 | fd4cf05789a45879 |
| 79 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 80 | `tutorprova/config.py` | 115 | 6ea6fd56f70967a7 |
| 81 | `tutorprova/db.py` | 321 | ca70edf6a048be07 |
| 82 | `tutorprova/documenti.py` | 639 | 0f07b216a67d536d |
| 83 | `tutorprova/dominio.py` | 1340 | 70a5cba0857cb231 |
| 84 | `tutorprova/esporta.py` | 287 | a60f1dee2b26b722 |
| 85 | `tutorprova/modello_nazionale.py` | 124 | fcfaffedc09ebf8a |
| 86 | `tutorprova/rotte.py` | 583 | 30a8c7542363c489 |
| 87 | `tutorprova/scambio.py` | 655 | 2a4a1a13e623cd67 |
| 88 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 89 | `tutorprova/static/app.js` | 995 | 707102eea7cdccf3 |
| 90 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 91 | `tutorprova/static/stile.css` | 63 | 60132b8163dbb057 |
| 92 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 93 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 94 | `tests/test_ai.py` | 877 | b1f2d9858bd8f698 |
| 95 | `tests/test_api.py` | 711 | e3f133026b7a0762 |
| 96 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 97 | `tests/test_documenti.py` | 243 | 8e13aa4340c7e2b7 |
| 98 | `tests/test_dominio.py` | 342 | 9b29214c8632d633 |
| 99 | `tests/test_esporta.py` | 313 | fc037c49b5512cf7 |
| 100 | `tests/test_giro10.py` | 474 | c92404b1f60c2f35 |
| 101 | `tests/test_giro11.py` | 287 | ff45e02706b9e56b |
| 102 | `tests/test_giro12.py` | 130 | 2287f37dfdbe850f |
| 103 | `tests/test_giro13.py` | 213 | 6938baa7141755da |
| 104 | `tests/test_giro14.py` | 253 | f202c443a0c2f096 |
| 105 | `tests/test_giro15.py` | 167 | dccac53a3268b0d9 |
| 106 | `tests/test_giro16.py` | 193 | 72669340a50cbb40 |
| 107 | `tests/test_giro17.py` | 258 | 723c71671d3ad540 |
| 108 | `tests/test_giro18.py` | 185 | cf257e974730471d |
| 109 | `tests/test_giro19.py` | 214 | 6cea29a71c7564bb |
| 110 | `tests/test_giro20.py` | 126 | 2c8d5c355c859b2d |
| 111 | `tests/test_giro4.py` | 446 | b38153b4f41af7da |
| 112 | `tests/test_giro5.py` | 345 | 6baf6109f2b3e44f |
| 113 | `tests/test_giro6.py` | 286 | 8768851c8572f115 |
| 114 | `tests/test_giro7.py` | 280 | 692da13a93817bce |
| 115 | `tests/test_giro8.py` | 240 | cbb51ea133b29f76 |
| 116 | `tests/test_giro9.py` | 439 | 8e046d87f9ac8bce |
| 117 | `tests/test_modello.py` | 40 | 6d57152694ef788e |
| 118 | `tests/test_scambio.py` | 725 | baef82b664199158 |
| 119 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 120 | `tests/test_ui.py` | 727 | ecb3bbcf2dc001b9 |
| 121 | `docs/COLLAUDO_LIVELLO_C.md` | 104 | 15c2e376ba0020e6 |
| 122 | `docs/CONTRATTO_DATI.md` | 323 | 127018fc38744b3c |
| 123 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | 6b0221502d27d87d |
| 124 | `docs/DECISIONI.md` | 63 | 6536c21148d21968 |
| 125 | `docs/GUIDA_UTENTE.md` | 166 | 9253d2f9050153f7 |
| 126 | `docs/STATO.md` | 515 | 8666cd13b462949d |
| 127 | `docs/schermate/03_dati_percorso.jpg` | binario | f3dbc4b4630b09f4 |
| 128 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | e4594cb7c6e7ed5e |
| 129 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | e69c9889e6434888 |
| 130 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | 9305c96170a9f493 |
| 131 | `docs/schermate/09_assistente_proposta.jpg` | binario | fc0515136997b228 |
| 132 | `docs/schermate/10_avviso_privacy.jpg` | binario | 6b33fcb603d1dbbe |
| 133 | `docs/schermate/12_ore.jpg` | binario | a070c795e3479986 |
| 134 | `docs/schermate/13_giorni.jpg` | binario | 6920a9fbf3700f15 |
| 135 | `docs/schermate/16_condivisione.jpg` | binario | 6bc92748b34871a1 |
| 136 | `docs/schermate/18_impostazioni.jpg` | binario | 5c3c67a1fcf3d517 |
| 137 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 138 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 139 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 140 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 141 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 142 | `strumenti/audit_contesto_modello.md` | 100 | 06eb109c14115c88 |
| 143 | `strumenti/audit_prompt_modello.md` | 46 | 125bea81a6f76d07 |
| 144 | `strumenti/pacchetto_audit.py` | 122 | ca7f5313ac844ecd |
| 145 | `strumenti/prova_discriminazione.py` | 78 | a0b89baa5e008a13 |
| 146 | `strumenti/prove_discriminazione.json` | 2816 | b45271219205e59f |
| 147 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 148 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 149 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 150 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 1048 tests collected in 0.75s); la CI GitHub la esegue su Ubuntu, Windows e macOS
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

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I12 (contratto dei dati v20) in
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

# Rimediazione del giro 20 di audit

Base congelata: commit `0e5a772` (codice di `f650bf1`, rev25). Revisore: ChatGPT (sforzo Alto). Terzo dei 4 giri
autorizzati da D-050.
Rilievi ricevuti: 2 (Critici 1, Medi 1). Accettati: 2. Scartati: 0. Rimandati: 0.
Decisioni del committente: D-050 in vigore. Nessuna nuova decisione necessaria (correzioni tecniche, D-053). Restano
aperte, del committente: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (146/146 ancoraggi; SHA-256, dimensione e CRC).
- **E10:** entrambi i rilievi riprodotti con test rossi sul codice di f650bf1 (`ROSSO_SU_223b627.txt`: 16 falliti e
  3 passati), G20-01 fino al compito approvato con natura «documento».
- **Indicazione strutturale accolta nell'effetto:** il revisore proponeva due rappresentazioni del testo (da mostrare
  e da verificare). Ottengo la stessa proprietà con un testo solo e due segni distinti di inizio e fine: la verifica
  maschera ogni segmento alterato prima di cercare la citazione. Nessuna condizione aggiunta a `_attaccato` (il
  revisore lo sconsigliava).
- **Responsabilità:** G20-01 è un errore della correzione del giro 19 dell'autore (segnaposto uguali ai due lati:
  separano ma non escludono). G20-02 è un difetto originario del giro 10.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 223b627) | Prove di discriminazione |
|---|---|---|---|---|---|
| G20-01 | Critica | Corretto | `documenti`: segni `INIZIO_ALTERATO`/`FINE_ALTERATO` intorno ai run alterati; `proposte._senza_segmenti_alterati` nella verifica; citazioni con uno dei tre segni rifiutate | `test_g20_01_segmento_formattato_non_citabile` (6), `…_fino_al_compito_approvato`, `…_regola_dei_segmenti` (3), `…_citazione_con_un_segno_non_verificata` (3; FFFC già respinto dal giro 17); protettivo `…_testo_fuori_dai_segmenti_resta_citabile` | G20-01, -approvazione, -regola, -segni, -chiusura, -fuori, -estrazione |
| G20-02 | Media | Corretto | `_unisci_testi`: elemento non oggetto → 502; blocco scelto senza testo → 502 | `test_g20_02_blocchi_malformati_rifiutati` (4); protettivo `…_blocchi_non_scelti_ignorati` | G20-02, -testo |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Tutte le formattazioni del giro 19 che cambiano il valore** (doppio barrato, apice, pedice, posizione, barrato da
   stile), non solo il barrato del revisore: stessa forma, stessi test.
2. **Pezzo della frase alterata** («il 20 dicembre 2026», «Entro il 20 dicembre»): anche questi non citabili.
3. **Segmento non chiuso o segno di fine isolato** nel testo: regola dichiarata e testata.

## Test esistenti modificati

- `tests/test_giro19.py::test_g19_01_formato_che_cambia_il_valore`: esigeva la rappresentazione del giro 19 (due
  segnaposto), che G20-01 dimostra insufficiente; ora esige i segni di inizio e fine. La proprietà del giro 19 (mai
  «20») è invariata.
- `tests/test_giro17.py`, `test_giro18.py`, `test_giro19.py`: le costanti dei segni scritte come sequenze di escape
  (`"￼"`) invece del carattere invisibile; nessun cambiamento di comportamento. Lo stesso in
  `tutorprova/documenti.py` per `SEGNAPOSTO`.

## Prove di discriminazione ritirate o riposizionate

- Riposizionate (la riga perturbata è cambiata): G10-07-testi, G13-01, G13-01-approvazione, G17-02-citazione.
- Nessuna ritirata.

## Numeri

- Suite: 1048 test verdi su Linux (1029 + 19 in `tests/test_giro20.py`).
- Prove di discriminazione: 334 (325 + 9 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Non eseguito

- Collaudo di livello C: a carico del committente.


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
