# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 15 |
| Data di questa consegna | 2026-12-01 |
| Commit esaminato | `602f027` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 1731128 | `0ef9d3692700dfe1b9f924330303cc7c243c062df677fe7b5327fbd6797feae4` | artefatto principale: 126 file |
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
| 18 | `LAVORI/AUDIT/giro2/RIMEDIAZIONE.md` | 72 | a85f12fb95ee486d |
| 19 | `LAVORI/AUDIT/giro2/RISPOSTA_CHATGPT_SINTESI.md` | 56 | ce76cb14060f483a |
| 20 | `LAVORI/AUDIT/giro3/RIMEDIAZIONE.md` | 60 | 5b8081e6a176d8a2 |
| 21 | `LAVORI/AUDIT/giro3/RISPOSTA_CHATGPT_SINTESI.md` | 51 | a90500e0fa43b87a |
| 22 | `LAVORI/AUDIT/giro4/RIMEDIAZIONE.md` | 54 | 7cc8992c73cf08ea |
| 23 | `LAVORI/AUDIT/giro4/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8ae190b74ecaad5c |
| 24 | `LAVORI/AUDIT/giro5/RIMEDIAZIONE.md` | 68 | 5ff2ea018441b2b0 |
| 25 | `LAVORI/AUDIT/giro5/RISPOSTA_CHATGPT_SINTESI.md` | 51 | 4d78d568dccd5d26 |
| 26 | `LAVORI/AUDIT/giro6/RIMEDIAZIONE.md` | 55 | bc88d9d9776fc376 |
| 27 | `LAVORI/AUDIT/giro6/RISPOSTA_CHATGPT_SINTESI.md` | 55 | dc30db1114802eaf |
| 28 | `LAVORI/AUDIT/giro7/RIMEDIAZIONE.md` | 51 | 0a157593a23c62b1 |
| 29 | `LAVORI/AUDIT/giro7/RISPOSTA_CHATGPT_SINTESI.md` | 47 | 70aed21e69c6e113 |
| 30 | `LAVORI/AUDIT/giro8/RIMEDIAZIONE.md` | 48 | d99c724cf0897531 |
| 31 | `LAVORI/AUDIT/giro8/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8c8d0b95ee521f95 |
| 32 | `LAVORI/AUDIT/giro9/RIMEDIAZIONE.md` | 69 | 5315132a26b6c00a |
| 33 | `LAVORI/AUDIT/giro9/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8f6cc4dadcb90607 |
| 34 | `LAVORI/AUDIT/giro9/ROSSO_SU_dec1457.txt` | 29 | f3bf345b99e33669 |
| 35 | `LAVORI/CI_EVIDENZE.md` | 23 | bb9d2f50e4098699 |
| 36 | `LAVORI/DISCRIMINAZIONE.md` | 291 | d72f5c888d4eddd6 |
| 37 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 38 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 39 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 40 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 41 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 42 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 43 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 44 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 45 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 46 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 47 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 48 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 49 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 50 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 51 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 52 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 53 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 54 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 55 | `tutorprova/ai/chiavi.py` | 97 | f8d98cedbd3ffb7b |
| 56 | `tutorprova/ai/coordinatore.py` | 155 | f6e178d609b27f03 |
| 57 | `tutorprova/ai/ponte.py` | 66 | fdacc461d4cc9a59 |
| 58 | `tutorprova/ai/proposte.py` | 377 | 885af285b210a07c |
| 59 | `tutorprova/ai/servizi.py` | 289 | cba8456a697295d8 |
| 60 | `tutorprova/ai/subagenti.py` | 331 | fd4cf05789a45879 |
| 61 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 62 | `tutorprova/config.py` | 115 | 6ea6fd56f70967a7 |
| 63 | `tutorprova/db.py` | 321 | ca70edf6a048be07 |
| 64 | `tutorprova/documenti.py` | 379 | 60f4e56e303d3e89 |
| 65 | `tutorprova/dominio.py` | 1340 | 70a5cba0857cb231 |
| 66 | `tutorprova/esporta.py` | 287 | a60f1dee2b26b722 |
| 67 | `tutorprova/modello_nazionale.py` | 124 | fcfaffedc09ebf8a |
| 68 | `tutorprova/rotte.py` | 583 | 30a8c7542363c489 |
| 69 | `tutorprova/scambio.py` | 626 | f4a73906e5729e21 |
| 70 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 71 | `tutorprova/static/app.js` | 995 | 707102eea7cdccf3 |
| 72 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 73 | `tutorprova/static/stile.css` | 63 | 60132b8163dbb057 |
| 74 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 75 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 76 | `tests/test_ai.py` | 877 | b1f2d9858bd8f698 |
| 77 | `tests/test_api.py` | 711 | e3f133026b7a0762 |
| 78 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 79 | `tests/test_documenti.py` | 243 | 8e13aa4340c7e2b7 |
| 80 | `tests/test_dominio.py` | 342 | 9b29214c8632d633 |
| 81 | `tests/test_esporta.py` | 313 | fc037c49b5512cf7 |
| 82 | `tests/test_giro10.py` | 474 | c92404b1f60c2f35 |
| 83 | `tests/test_giro11.py` | 287 | ff45e02706b9e56b |
| 84 | `tests/test_giro12.py` | 130 | 2287f37dfdbe850f |
| 85 | `tests/test_giro13.py` | 213 | 6938baa7141755da |
| 86 | `tests/test_giro14.py` | 253 | f202c443a0c2f096 |
| 87 | `tests/test_giro4.py` | 446 | b38153b4f41af7da |
| 88 | `tests/test_giro5.py` | 345 | 6baf6109f2b3e44f |
| 89 | `tests/test_giro6.py` | 286 | 8768851c8572f115 |
| 90 | `tests/test_giro7.py` | 280 | 692da13a93817bce |
| 91 | `tests/test_giro8.py` | 240 | cbb51ea133b29f76 |
| 92 | `tests/test_giro9.py` | 439 | 8e046d87f9ac8bce |
| 93 | `tests/test_modello.py` | 40 | 6d57152694ef788e |
| 94 | `tests/test_scambio.py` | 725 | baef82b664199158 |
| 95 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 96 | `tests/test_ui.py` | 727 | ecb3bbcf2dc001b9 |
| 97 | `docs/COLLAUDO_LIVELLO_C.md` | 104 | 15c2e376ba0020e6 |
| 98 | `docs/CONTRATTO_DATI.md` | 285 | b5d49e37c50779e4 |
| 99 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | 6b0221502d27d87d |
| 100 | `docs/DECISIONI.md` | 56 | 25294fcbd058ed5b |
| 101 | `docs/GUIDA_UTENTE.md` | 166 | 9253d2f9050153f7 |
| 102 | `docs/STATO.md` | 393 | 2096f4f30c19cbb5 |
| 103 | `docs/schermate/03_dati_percorso.jpg` | binario | f3dbc4b4630b09f4 |
| 104 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | e4594cb7c6e7ed5e |
| 105 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | e69c9889e6434888 |
| 106 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | 9305c96170a9f493 |
| 107 | `docs/schermate/09_assistente_proposta.jpg` | binario | fc0515136997b228 |
| 108 | `docs/schermate/10_avviso_privacy.jpg` | binario | 6b33fcb603d1dbbe |
| 109 | `docs/schermate/12_ore.jpg` | binario | a070c795e3479986 |
| 110 | `docs/schermate/13_giorni.jpg` | binario | 6920a9fbf3700f15 |
| 111 | `docs/schermate/16_condivisione.jpg` | binario | 6bc92748b34871a1 |
| 112 | `docs/schermate/18_impostazioni.jpg` | binario | 5c3c67a1fcf3d517 |
| 113 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 114 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 115 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 116 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 117 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 118 | `strumenti/audit_contesto_modello.md` | 94 | 975d7a9b94cd7451 |
| 119 | `strumenti/audit_prompt_modello.md` | 46 | ce9492ed220d704f |
| 120 | `strumenti/pacchetto_audit.py` | 122 | ca7f5313ac844ecd |
| 121 | `strumenti/prova_discriminazione.py` | 78 | a0b89baa5e008a13 |
| 122 | `strumenti/prove_discriminazione.json` | 2344 | e892e80b6583d62d |
| 123 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 124 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 125 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 126 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 667 tests collected in 0.52s); la CI GitHub la esegue su Ubuntu, Windows e macOS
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

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I12 (contratto dei dati v14) in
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

# Rimediazione del giro 14 di audit

Base congelata: commit `8cb6999` (codice di `81d0b6b`, rev19). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 3 (Critici 1, Alti 2). Accettati: 3. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria per la correzione (tecniche, D-046, che corregge in parte D-045 (a)).
Restano aperte, del committente: Gemini e firma degli eseguibili.

## Arbitrato

- **E2:** superato (122/122 nomi e impronte dichiarati dal revisore, SHA-256 dell'archivio coincidente).
- **E10:** ogni rilievo riprodotto con un test rosso sul codice di 81d0b6b (`ROSSO_SU_be3fa84.txt`: 25 falliti,
  18 passati fra protettivi e casi limite ammessi; più 5 falliti e 6 passati nell'aggiunta §4.2), G14-01 fino al
  compito approvato.
- **Indicazione del revisore accolta in parte (G14-01, NFC):** NFC puro perderebbe le legature dei PDF («ﬁ»,
  «ﬂ»), frequenti nei documenti scolastici. Adottata la sola parte tipografica della compatibilità Unicode, con
  esclusi apici, pedici, frazioni, cifre cerchiate e quadrate: il caso del revisore («²0» ≠ «20») è coperto da test
  e da prova di discriminazione (G14-01-compatibilita, G14-01-normalizzazione); la direzione opposta (legature ancora
  trovate) da G14-01-fine. Scelta registrata in D-046, contestabile.
- **Responsabilità:** G14-01 è un difetto residuo della correzione G13-01 dell'autore (aveva tolto le equivalenze
  dei trattini ma lasciato la verifica «per sottostringa»). G14-02 è la metà mancante di G13-02: la regola valeva
  per ciò che si legge, non per ciò che il programma scrive. G14-03 è la stessa forma sull'ordine.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su be3fa84) | Prove di discriminazione |
|---|---|---|---|---|---|
| G14-01 | Critica | Corretto | `_occorrenza_intera` (confini di parola, segno e numero) su ogni occorrenza; `_normalizza` con NFC più le sole equivalenze di compatibilità tipografiche (`_compatibile`) | `test_g14_01_citazione_come_unita_intera` (11), `…_approvazione_non_attribuisce_al_documento_una_data_falsa`; protettivo `…_unita_intere_e_tipografia_restano_trovate` (10) | G14-01-confini, -compatibilita, -prima, -dopo, -normalizzazione, -fine |
| G14-02 | Alta | Corretto | `prossima_revisione` (409 al massimo, prima di scrivere) in tutti i nove incrementi; `revisione_valida` con il massimo nel controllo d'integrità di giorni, attività, punti | `test_g14_02_incremento_rifiutato_al_massimo` (7 famiglie), `…_giorni_al_massimo` (2), `…_integrita_controlla_il_massimo` (3); protettivo `…_ultimo_incremento_ammesso` (7) | G14-02 e una per sito: -percorso, -norma, -stimata, -definizione, -stato, -attivita, -giorni-reimposta, -giorni-elimina, -punto, -integrita-giorni, -integrita-attivita, -integrita-punto |
| G14-03 | Alta | Corretto | `crea_compito`: ultimo ordine letto e validato in Python, 409 al massimo SQLite, `valida_ordine` sul nuovo | `test_g14_03_ordine_al_massimo`; protettivo `…_ultimo_ordine_ammesso` | G14-03 (controllo e validazione tolti insieme: si coprono), G14-03-codice |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **`data_nella_citazione`** guardava solo le cifre ASCII adiacenti: «2 dicembre 2026» risultava nel brano «1-2
   dicembre 2026», e così con «1.2», «2026-2027», «-12», un apice dopo l'anno. Ora usa la stessa normalizzazione e
   gli stessi confini della citazione (`_contiene_intera`). Test `test_g14_01_data_nella_citazione_come_unita_intera`
   (5, rossi su be3fa84) e protettivo `…_forme_ammesse` (6); prova G14-01-data.
2. **Altri confini della citazione** oltre ai casi del revisore: «1.2 dicembre», «12,5», «2026-2027», «-12»,
   apice dopo un numero, «½»: coperti dalla stessa regola e dai test.
3. **Incrementi non elencati dal revisore:** i due ricalcoli delle scadenze (norma e stimate) dopo una modifica del
   percorso, e la riattivazione dei giorni di un mese eliminato: stessa correzione.
4. **Controllo d'integrità** di giorni, attività e punti con il solo minimo: ora con la regola unica.

## Test esistenti modificati

Nessuno.

## Prove di discriminazione ritirate o riposizionate

- Riposizionate sulle righe nuove (stessa perturbazione «trattini tolti», stesso test): **G13-01**,
  **G13-01-approvazione**.
- Nessuna ritirata.

## Numeri

- Suite: 667 test verdi su Linux (613 + 54 in `tests/test_giro14.py`).
- Prove di discriminazione: 278 (256 + 22 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Non eseguito

- Collaudo di livello C: a carico del committente.


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
