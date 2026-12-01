# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 17 |
| Data di questa consegna | 2026-12-01 |
| Commit esaminato | `3dceff1` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 1755585 | `e692d257bd2d70471593118d92de06d6fedbe0e2c83cceaf3a45dff79d237c76` | artefatto principale: 134 file |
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
| 24 | `LAVORI/AUDIT/giro2/RIMEDIAZIONE.md` | 72 | a85f12fb95ee486d |
| 25 | `LAVORI/AUDIT/giro2/RISPOSTA_CHATGPT_SINTESI.md` | 56 | ce76cb14060f483a |
| 26 | `LAVORI/AUDIT/giro3/RIMEDIAZIONE.md` | 60 | 5b8081e6a176d8a2 |
| 27 | `LAVORI/AUDIT/giro3/RISPOSTA_CHATGPT_SINTESI.md` | 51 | a90500e0fa43b87a |
| 28 | `LAVORI/AUDIT/giro4/RIMEDIAZIONE.md` | 54 | 7cc8992c73cf08ea |
| 29 | `LAVORI/AUDIT/giro4/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8ae190b74ecaad5c |
| 30 | `LAVORI/AUDIT/giro5/RIMEDIAZIONE.md` | 68 | 5ff2ea018441b2b0 |
| 31 | `LAVORI/AUDIT/giro5/RISPOSTA_CHATGPT_SINTESI.md` | 51 | 4d78d568dccd5d26 |
| 32 | `LAVORI/AUDIT/giro6/RIMEDIAZIONE.md` | 55 | bc88d9d9776fc376 |
| 33 | `LAVORI/AUDIT/giro6/RISPOSTA_CHATGPT_SINTESI.md` | 55 | dc30db1114802eaf |
| 34 | `LAVORI/AUDIT/giro7/RIMEDIAZIONE.md` | 51 | 0a157593a23c62b1 |
| 35 | `LAVORI/AUDIT/giro7/RISPOSTA_CHATGPT_SINTESI.md` | 47 | 70aed21e69c6e113 |
| 36 | `LAVORI/AUDIT/giro8/RIMEDIAZIONE.md` | 48 | d99c724cf0897531 |
| 37 | `LAVORI/AUDIT/giro8/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8c8d0b95ee521f95 |
| 38 | `LAVORI/AUDIT/giro9/RIMEDIAZIONE.md` | 69 | 5315132a26b6c00a |
| 39 | `LAVORI/AUDIT/giro9/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8f6cc4dadcb90607 |
| 40 | `LAVORI/AUDIT/giro9/ROSSO_SU_dec1457.txt` | 29 | f3bf345b99e33669 |
| 41 | `LAVORI/CI_EVIDENZE.md` | 23 | 1d3cc7d7f2404edd |
| 42 | `LAVORI/DISCRIMINAZIONE.md` | 308 | 9d536edb3448966c |
| 43 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 44 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 45 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 46 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 47 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 48 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 49 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 50 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 51 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 52 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 53 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 54 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 55 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 56 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 57 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 58 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 59 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 60 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 61 | `tutorprova/ai/chiavi.py` | 97 | f8d98cedbd3ffb7b |
| 62 | `tutorprova/ai/coordinatore.py` | 155 | f6e178d609b27f03 |
| 63 | `tutorprova/ai/ponte.py` | 66 | fdacc461d4cc9a59 |
| 64 | `tutorprova/ai/proposte.py` | 412 | cdb30facb38d12f9 |
| 65 | `tutorprova/ai/servizi.py` | 289 | cba8456a697295d8 |
| 66 | `tutorprova/ai/subagenti.py` | 331 | fd4cf05789a45879 |
| 67 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 68 | `tutorprova/config.py` | 115 | 6ea6fd56f70967a7 |
| 69 | `tutorprova/db.py` | 321 | ca70edf6a048be07 |
| 70 | `tutorprova/documenti.py` | 433 | 9d49a086184a35db |
| 71 | `tutorprova/dominio.py` | 1340 | 70a5cba0857cb231 |
| 72 | `tutorprova/esporta.py` | 287 | a60f1dee2b26b722 |
| 73 | `tutorprova/modello_nazionale.py` | 124 | fcfaffedc09ebf8a |
| 74 | `tutorprova/rotte.py` | 583 | 30a8c7542363c489 |
| 75 | `tutorprova/scambio.py` | 655 | 2a4a1a13e623cd67 |
| 76 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 77 | `tutorprova/static/app.js` | 995 | 707102eea7cdccf3 |
| 78 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 79 | `tutorprova/static/stile.css` | 63 | 60132b8163dbb057 |
| 80 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 81 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 82 | `tests/test_ai.py` | 877 | b1f2d9858bd8f698 |
| 83 | `tests/test_api.py` | 711 | e3f133026b7a0762 |
| 84 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 85 | `tests/test_documenti.py` | 243 | 8e13aa4340c7e2b7 |
| 86 | `tests/test_dominio.py` | 342 | 9b29214c8632d633 |
| 87 | `tests/test_esporta.py` | 313 | fc037c49b5512cf7 |
| 88 | `tests/test_giro10.py` | 474 | c92404b1f60c2f35 |
| 89 | `tests/test_giro11.py` | 287 | ff45e02706b9e56b |
| 90 | `tests/test_giro12.py` | 130 | 2287f37dfdbe850f |
| 91 | `tests/test_giro13.py` | 213 | 6938baa7141755da |
| 92 | `tests/test_giro14.py` | 253 | f202c443a0c2f096 |
| 93 | `tests/test_giro15.py` | 167 | dccac53a3268b0d9 |
| 94 | `tests/test_giro16.py` | 193 | 72669340a50cbb40 |
| 95 | `tests/test_giro4.py` | 446 | b38153b4f41af7da |
| 96 | `tests/test_giro5.py` | 345 | 6baf6109f2b3e44f |
| 97 | `tests/test_giro6.py` | 286 | 8768851c8572f115 |
| 98 | `tests/test_giro7.py` | 280 | 692da13a93817bce |
| 99 | `tests/test_giro8.py` | 240 | cbb51ea133b29f76 |
| 100 | `tests/test_giro9.py` | 439 | 8e046d87f9ac8bce |
| 101 | `tests/test_modello.py` | 40 | 6d57152694ef788e |
| 102 | `tests/test_scambio.py` | 725 | baef82b664199158 |
| 103 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 104 | `tests/test_ui.py` | 727 | ecb3bbcf2dc001b9 |
| 105 | `docs/COLLAUDO_LIVELLO_C.md` | 104 | 15c2e376ba0020e6 |
| 106 | `docs/CONTRATTO_DATI.md` | 300 | 3e325ffb5e818e13 |
| 107 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | 6b0221502d27d87d |
| 108 | `docs/DECISIONI.md` | 58 | 90dee9780350ff81 |
| 109 | `docs/GUIDA_UTENTE.md` | 166 | 9253d2f9050153f7 |
| 110 | `docs/STATO.md` | 431 | 6267d7e4146b999a |
| 111 | `docs/schermate/03_dati_percorso.jpg` | binario | f3dbc4b4630b09f4 |
| 112 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | e4594cb7c6e7ed5e |
| 113 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | e69c9889e6434888 |
| 114 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | 9305c96170a9f493 |
| 115 | `docs/schermate/09_assistente_proposta.jpg` | binario | fc0515136997b228 |
| 116 | `docs/schermate/10_avviso_privacy.jpg` | binario | 6b33fcb603d1dbbe |
| 117 | `docs/schermate/12_ore.jpg` | binario | a070c795e3479986 |
| 118 | `docs/schermate/13_giorni.jpg` | binario | 6920a9fbf3700f15 |
| 119 | `docs/schermate/16_condivisione.jpg` | binario | 6bc92748b34871a1 |
| 120 | `docs/schermate/18_impostazioni.jpg` | binario | 5c3c67a1fcf3d517 |
| 121 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 122 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 123 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 124 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 125 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 126 | `strumenti/audit_contesto_modello.md` | 97 | 54f0840cb3ba972b |
| 127 | `strumenti/audit_prompt_modello.md` | 46 | c67448e87980c608 |
| 128 | `strumenti/pacchetto_audit.py` | 122 | ca7f5313ac844ecd |
| 129 | `strumenti/prova_discriminazione.py` | 78 | a0b89baa5e008a13 |
| 130 | `strumenti/prove_discriminazione.json` | 2485 | 8cab41709ed461df |
| 131 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 132 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 133 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 134 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 980 tests collected in 0.49s); la CI GitHub la esegue su Ubuntu, Windows e macOS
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
completezza (D-048); per i PDF dipende da pypdf, senza una verità con cui confrontarlo (un PDF che disegna i
caratteri in un ordine diverso da quello di lettura può dare un testo diverso da quello visibile).

## 4. Criteri di accettazione

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I12 (contratto dei dati v16) in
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

# Rimediazione del giro 16 di audit

Base congelata: commit `13a96b9` (codice di `dca7818`, rev21). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 2 (Critici 2). Accettati: 2. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria per la correzione (tecniche, D-048). Restano aperte, del committente:
Gemini e firma degli eseguibili.

## Arbitrato

- **E2:** superato (130/130 nomi, ordine e impronte; SHA-256 e dimensione).
- **E10:** entrambi i rilievi riprodotti con test rossi sul codice di dca7818 (`ROSSO_SU_2ace224.txt`: 95 falliti e
  83 passati), entrambi fino al compito approvato con natura «documento».
- **Indicazione del revisore accolta nel principio (G16-01):** il revisore proponeva un elenco di contenitori inline
  da attraversare, e insieme avvertiva di non estrarre «tutti i w:t» in modo indiscriminato. Ho invertito l'elenco:
  si legge tutto il testo del paragrafo tranne le esclusioni dichiarate (revisioni cancellate o spostate, copia di
  riserva, caselle lette a parte, proprietà), e un controllo di completezza confronta il testo attraversato con tutto
  il testo della parte: se resta qualcosa fuori dalle esclusioni, il documento si conserva senza testo e con avviso.
  L'elenco proposto avrebbe lasciato fuori `w:dir`, `w:bdo`, `w:moveTo` (trovati dall'autore, rossi su 2ace224).
- **G16-02:** accolta la correzione proposta (sequenze di connettori), con la stessa regola per la punteggiatura
  («1...2», «1.-2») e con i separatori che la interrompono dichiarati.
- **Responsabilità:** G16-02 è il terzo residuo della regola dei confini (G14-01 → G15-01 → G16-02): al giro 15
  l'autore aveva generalizzato i caratteri ma non la struttura della sequenza. G16-01 è un difetto originario del
  giro 6 (G6-04 aveva aggiunto tabelle, caselle e intestazioni, ma il paragrafo restava `Paragraph.text`).

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 2ace224) | Prove di discriminazione |
|---|---|---|---|---|---|
| G16-01 | Critica | Corretto | `_testo_paragrafo` (tutto il testo tranne `_ESCLUSI_NEL_PARAGRAFO`) e `_testo_non_letto` (controllo di completezza su corpo, intestazioni, piè di pagina) | `test_g16_01_contenitori_inline_letti` (9 contenitori, 8 rossi: tutti tranne `w:hyperlink`), `…_struttura_non_riconosciuta_nessun_testo`, `…_fino_al_compito_approvato`; protettivo `…_esclusioni_dichiarate` | G16-01, -controllo, -approvazione, -esclusioni; G6-04-annidate e -caselle riposizionate |
| G16-02 | Critica | Corretto | `_numero_legato` percorre la sequenza di spazi, connettori e punteggiatura di qualunque lunghezza | `test_g16_02_connettori_composti` (158 sequenze, 84 rosse), `…_fino_al_compito_approvato`; protettivo `…_date_autonome_restano_trovate` (8) | G16-02, -approvazione, -spazi; G15-01-connettore, -connettore-dopo, -approvazione, -punteggiatura, -spazi riposizionate |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altri contenitori inline omessi** da `Paragraph.text`: `w:smartTag`, `w:customXml` inline, `w:fldSimple`,
   `w:ins`, `w:moveTo`, `w:dir`, `w:bdo` (tutti rossi su 2ace224). Coperti dalla lettura per esclusione.
2. **Contenitori di blocco non riconosciuti** nel corpo: prima omessi in silenzio (le righe vicine si univano nella
   verifica), ora rilevati dal controllo di completezza.
3. **Sequenze di sola punteggiatura** («1...2», «1..2») e miste («1.-2», «1, -2»): stessa regola.
4. **PDF:** l'estrazione dipende da pypdf e non esiste una verità di confronto senza OCR; dichiarato come limite in
   CONTESTO §3 (nuovo), invece che taciuto.

## Test esistenti modificati

Nessuno.

## Prove di discriminazione ritirate o riposizionate

- Riposizionate sulle righe nuove: **G6-04-annidate**, **G6-04-caselle** (firma con `visti`), **G15-01-connettore**,
  **-connettore-dopo**, **-approvazione**, **-punteggiatura**, **-spazi** (la regola del giro 15 è riscritta: stessa
  proprietà sorvegliata, perturbazione equivalente sulla funzione nuova).
- Nessuna ritirata.

## Numeri

- Suite: 980 test verdi su Linux (802 + 178 in `tests/test_giro16.py`).
- Prove di discriminazione: 294 (287 + 7 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Non eseguito

- Collaudo di livello C: a carico del committente.
- Word prodotti da programmi diversi da Word e python-docx (LibreOffice, Google Documenti): non provati; il controllo
  di completezza li tratta con la stessa regola (se resta testo non attraversato, nessun testo e avviso).


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
