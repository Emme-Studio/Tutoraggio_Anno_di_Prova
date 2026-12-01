# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 14 |
| Data di questa consegna | 2026-12-01 |
| Commit esaminato | `8cb6999` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 1717050 | `1c12a4d6c78b9896f6631f92310cb55db79cea191dec4589dfcd984864a8aca4` | artefatto principale: 122 file |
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
| 15 | `LAVORI/AUDIT/giro2/RIMEDIAZIONE.md` | 72 | a85f12fb95ee486d |
| 16 | `LAVORI/AUDIT/giro2/RISPOSTA_CHATGPT_SINTESI.md` | 56 | ce76cb14060f483a |
| 17 | `LAVORI/AUDIT/giro3/RIMEDIAZIONE.md` | 60 | 5b8081e6a176d8a2 |
| 18 | `LAVORI/AUDIT/giro3/RISPOSTA_CHATGPT_SINTESI.md` | 51 | a90500e0fa43b87a |
| 19 | `LAVORI/AUDIT/giro4/RIMEDIAZIONE.md` | 54 | 7cc8992c73cf08ea |
| 20 | `LAVORI/AUDIT/giro4/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8ae190b74ecaad5c |
| 21 | `LAVORI/AUDIT/giro5/RIMEDIAZIONE.md` | 68 | 5ff2ea018441b2b0 |
| 22 | `LAVORI/AUDIT/giro5/RISPOSTA_CHATGPT_SINTESI.md` | 51 | 4d78d568dccd5d26 |
| 23 | `LAVORI/AUDIT/giro6/RIMEDIAZIONE.md` | 55 | bc88d9d9776fc376 |
| 24 | `LAVORI/AUDIT/giro6/RISPOSTA_CHATGPT_SINTESI.md` | 55 | dc30db1114802eaf |
| 25 | `LAVORI/AUDIT/giro7/RIMEDIAZIONE.md` | 51 | 0a157593a23c62b1 |
| 26 | `LAVORI/AUDIT/giro7/RISPOSTA_CHATGPT_SINTESI.md` | 47 | 70aed21e69c6e113 |
| 27 | `LAVORI/AUDIT/giro8/RIMEDIAZIONE.md` | 48 | d99c724cf0897531 |
| 28 | `LAVORI/AUDIT/giro8/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8c8d0b95ee521f95 |
| 29 | `LAVORI/AUDIT/giro9/RIMEDIAZIONE.md` | 69 | 5315132a26b6c00a |
| 30 | `LAVORI/AUDIT/giro9/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8f6cc4dadcb90607 |
| 31 | `LAVORI/AUDIT/giro9/ROSSO_SU_dec1457.txt` | 29 | f3bf345b99e33669 |
| 32 | `LAVORI/CI_EVIDENZE.md` | 23 | 4621ef498c1caa2d |
| 33 | `LAVORI/DISCRIMINAZIONE.md` | 268 | 57367e67e1613f2e |
| 34 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 35 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 36 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 37 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 38 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 39 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 40 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 41 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 42 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 43 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 44 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 45 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 46 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 47 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 48 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 49 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 50 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 51 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 52 | `tutorprova/ai/chiavi.py` | 97 | f8d98cedbd3ffb7b |
| 53 | `tutorprova/ai/coordinatore.py` | 155 | f6e178d609b27f03 |
| 54 | `tutorprova/ai/ponte.py` | 66 | fdacc461d4cc9a59 |
| 55 | `tutorprova/ai/proposte.py` | 325 | 96e962517c272c66 |
| 56 | `tutorprova/ai/servizi.py` | 289 | cba8456a697295d8 |
| 57 | `tutorprova/ai/subagenti.py` | 331 | fd4cf05789a45879 |
| 58 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 59 | `tutorprova/config.py` | 115 | 6ea6fd56f70967a7 |
| 60 | `tutorprova/db.py` | 321 | ca70edf6a048be07 |
| 61 | `tutorprova/documenti.py` | 379 | 60f4e56e303d3e89 |
| 62 | `tutorprova/dominio.py` | 1307 | 507c903392fb23d6 |
| 63 | `tutorprova/esporta.py` | 287 | a60f1dee2b26b722 |
| 64 | `tutorprova/modello_nazionale.py` | 124 | fcfaffedc09ebf8a |
| 65 | `tutorprova/rotte.py` | 583 | 30a8c7542363c489 |
| 66 | `tutorprova/scambio.py` | 626 | f4a73906e5729e21 |
| 67 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 68 | `tutorprova/static/app.js` | 995 | 707102eea7cdccf3 |
| 69 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 70 | `tutorprova/static/stile.css` | 63 | 60132b8163dbb057 |
| 71 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 72 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 73 | `tests/test_ai.py` | 877 | b1f2d9858bd8f698 |
| 74 | `tests/test_api.py` | 711 | e3f133026b7a0762 |
| 75 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 76 | `tests/test_documenti.py` | 243 | 8e13aa4340c7e2b7 |
| 77 | `tests/test_dominio.py` | 342 | 9b29214c8632d633 |
| 78 | `tests/test_esporta.py` | 313 | fc037c49b5512cf7 |
| 79 | `tests/test_giro10.py` | 474 | c92404b1f60c2f35 |
| 80 | `tests/test_giro11.py` | 287 | ff45e02706b9e56b |
| 81 | `tests/test_giro12.py` | 130 | 2287f37dfdbe850f |
| 82 | `tests/test_giro13.py` | 213 | 6938baa7141755da |
| 83 | `tests/test_giro4.py` | 446 | b38153b4f41af7da |
| 84 | `tests/test_giro5.py` | 345 | 6baf6109f2b3e44f |
| 85 | `tests/test_giro6.py` | 286 | 8768851c8572f115 |
| 86 | `tests/test_giro7.py` | 280 | 692da13a93817bce |
| 87 | `tests/test_giro8.py` | 240 | cbb51ea133b29f76 |
| 88 | `tests/test_giro9.py` | 439 | 8e046d87f9ac8bce |
| 89 | `tests/test_modello.py` | 40 | 6d57152694ef788e |
| 90 | `tests/test_scambio.py` | 725 | baef82b664199158 |
| 91 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 92 | `tests/test_ui.py` | 727 | ecb3bbcf2dc001b9 |
| 93 | `docs/COLLAUDO_LIVELLO_C.md` | 104 | 15c2e376ba0020e6 |
| 94 | `docs/CONTRATTO_DATI.md` | 276 | 9f1db2a7324dc082 |
| 95 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | 6b0221502d27d87d |
| 96 | `docs/DECISIONI.md` | 55 | c81a8e41b1ab39ae |
| 97 | `docs/GUIDA_UTENTE.md` | 166 | 9253d2f9050153f7 |
| 98 | `docs/STATO.md` | 374 | 5e19ba50978b84d7 |
| 99 | `docs/schermate/03_dati_percorso.jpg` | binario | f3dbc4b4630b09f4 |
| 100 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | e4594cb7c6e7ed5e |
| 101 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | e69c9889e6434888 |
| 102 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | 9305c96170a9f493 |
| 103 | `docs/schermate/09_assistente_proposta.jpg` | binario | fc0515136997b228 |
| 104 | `docs/schermate/10_avviso_privacy.jpg` | binario | 6b33fcb603d1dbbe |
| 105 | `docs/schermate/12_ore.jpg` | binario | a070c795e3479986 |
| 106 | `docs/schermate/13_giorni.jpg` | binario | 6920a9fbf3700f15 |
| 107 | `docs/schermate/16_condivisione.jpg` | binario | 6bc92748b34871a1 |
| 108 | `docs/schermate/18_impostazioni.jpg` | binario | 5c3c67a1fcf3d517 |
| 109 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 110 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 111 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 112 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 113 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 114 | `strumenti/audit_contesto_modello.md` | 94 | 64e743276504c7d8 |
| 115 | `strumenti/audit_prompt_modello.md` | 46 | a5167e42578ca47a |
| 116 | `strumenti/pacchetto_audit.py` | 122 | ca7f5313ac844ecd |
| 117 | `strumenti/prova_discriminazione.py` | 78 | a0b89baa5e008a13 |
| 118 | `strumenti/prove_discriminazione.json` | 2162 | 2942036f250ddc3e |
| 119 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 120 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 121 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 122 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 613 tests collected in 0.42s); la CI GitHub la esegue su Ubuntu, Windows e macOS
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

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I12 (contratto dei dati v13) in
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

# Rimediazione del giro 13 di audit

Base congelata: commit `9e94cb6` (codice di `2e98314`, rev18). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 5 (Critici 1, Alti 1, Medi 2, Bassi oggettivi 1). Accettati: 5. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria per la correzione (tecniche, D-045, che corregge D-039 (a)). Restano
aperte, del committente: Gemini e firma degli eseguibili.

## Arbitrato

- **E2:** superato (118/118 nomi e impronte, SHA-256 e CRC).
- **E10:** ogni rilievo riprodotto con un test rosso sul codice di 2e98314 (`ROSSO_SU_b7bf0e7.txt`: 22 falliti,
  7 passati fra protettivi e parametri già respinti), G13-01 fino al compito approvato.
- **Responsabilità:** G13-01 nasce da una scelta dell'autore al giro 7 (D-039 (a): citazioni «anche senza
  trattini»), presa per tollerare le sillabazioni copiate dal modello. Era sbagliata: ha introdotto un falso positivo
  semantico. D-045 la corregge.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su b7bf0e7) | Prove di discriminazione |
|---|---|---|---|---|---|
| G13-01 | Critica | Corretto | `_normalizza` senza rimozione dei trattini e con sillabazione solo fra lettere; `_contiene` con una sola normalizzazione | `test_g13_01_trattini_che_cambiano_il_senso` (5), `…_approvazione_non_attribuisce_al_documento_una_data_falsa`; protettivo `…_normalizzazioni_legittime_restano` (4) | G13-01, G13-01-approvazione, G13-01-sillabazione |
| G13-02 | Alta | Corretto | `scambio._rev` e la storia usano `valida_revisione` (minimo 1 per definizioni e record, 0 per stati e riferimenti), con massimo `MAX_REVISIONE = 2^62`; `valida_ordine` con il massimo SQLite; `valida_intero_persistente` come base comune | `test_g13_02_revisioni_dello_scambio_con_la_regola_unica` (12: testo, decimale, booleano, 2^63, zero; storia; ordine), `…_revisione_massima_ammessa_e_incrementabile` | G13-02, G13-02-storia, G13-02-massimo |
| G13-03 | Media | Corretto | `valida_citazione`: pagina fino a `MAX_PAGINA = 100 000`; `_verifica_una` non lega la pagina citata nell'interrogazione delle altre pagine (confronto in Python) | `test_g13_03_pagina_non_rappresentabile` (3) | G13-03, G13-03-citazione |
| G13-04 | Media | Corretto | `_riverifica_alla_decisione`, usata da `approva` e `rifiuta` | `test_g13_04_rifiuto_riverifica` (anche l'esito salvato) | G13-04 |
| G13-05 | Bassa (oggettivo) | Corretto | `_ore_mostrate`: per difetto sotto la soglia, per eccesso oltre il limite, al centesimo altrimenti; anche il totale | `test_g13_05_ore_mostrate_coerenti_con_la_soglia`; protettivo `…_valori_esatti_invariati` | G13-05 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Sillabazione che univa cifre** («1-\n2 dicembre» → «12 dicembre»): corretta con G13-01.
2. **Ore degli incontri e totale** con la stessa contraddizione di G13-05 («6 ore … oltre il limite»; «50 su 50 —
   sotto la soglia»): corretti con lo stesso arrotondamento direzionale.
3. **Ordine dei compiti senza massimo** (2^63 → OverflowError nello scambio): massimo SQLite.

## Test esistenti modificati

- `tests/test_giro7.py::test_g7_01_citazioni_vere_restano_trovate`: esigeva che «peertopeer» fosse trovato in
  «peer-to-peer» (trattini ignorati), cioè il comportamento che G13-01 dimostra sbagliato. Ora esige il contrario.
- `tests/test_giro4.py::test_g4_08_…`: esigeva «12,0» mostrato per 11,999 sotto la soglia (G13-05); ora 11,99.

## Prove di discriminazione ritirate o riposizionate

- Ritirate **G7-01-compito** e **G7-01-dopo**: sorvegliavano la variante «senza trattini», che non esiste più (la
  forma che proteggevano non può più presentarsi). Testo delle due prove conservato qui sotto.
- **G7-01** riposizionata sul test delle citazioni senza lettere né cifre (la regola «probante» resta necessaria).
- Riposizionate sulle righe nuove (stessa perturbazione, stesso test): R12, G4-08 (ore), R13, G2-03-approva, G3-09
  (riverifica comune), G6-03-altrove, G10-02-pagina (pagina).

```json
[
 {
  "id": "G7-01-compito",
  "file": "tutorprova/ai/proposte.py",
  "da": "    return len(c) >= MIN_CARATTERI_CITAZIONE and sum(ch.isalnum() for ch in c) >= MIN_CARATTERI_CITAZIONE // 2",
  "a": "    return True",
  "test": "tests/test_giro7.py::test_g7_01_fino_al_compito_approvato",
  "atteso": "trovata",
  "nota": "giro 7: le due difese (lunghezza e lettere/cifre prima e dopo aver tolto i trattini) si coprono a vicenda; la prova toglie l'intera regola della citazione «probante»"
 },
 {
  "id": "G7-01-dopo",
  "file": "tutorprova/ai/proposte.py",
  "da": "    return _probante(senza) and senza in _normalizza(pagina, True)",
  "a": "    return senza in _normalizza(pagina, True)",
  "test": "tests/test_giro7.py::test_g7_01_lunghezza_controllata_anche_senza_trattini",
  "atteso": "assert"
 }
]```

## Numeri

- Suite: 613 test verdi su Linux (584 + 29 in `tests/test_giro13.py`).
- Prove di discriminazione: 256 (248 + 10 nuove − 2 ritirate), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Non eseguito

- Collaudo di livello C: a carico del committente.


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
