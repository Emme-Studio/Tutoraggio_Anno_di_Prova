# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 7 |
| Data di questa consegna | 2026-11-30 |
| Commit esaminato | `beec6d5` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 1711580 | `20b63def258a1786542cf4c4f5383c658428c1bbff0be0cb36ca80d83bef9ca5` | artefatto principale: 96 file |
| `CONTESTO.md` | (questo file) | vedi MANIFEST lato autore | contesto |

## 2-bis. Tabella di ancoraggio (estratta programmaticamente dall'archivio)

Unità = file. Prima dell'esame granulare verifica il tuo elenco contro questa tabella su almeno
cinque punti distribuiti (primo, ultimo, e i confini fra le cartelle `docs/`, `tests/`, `tutorprova/`);
se il tuo conteggio diverge, fermati e ricalcola.

| N. | File | Righe | SHA-256 (primi 16) |
|---|---|---|---|
| 1 | `LAVORI/AUDIT/giro1/RIMEDIAZIONE.md` | 40 | dcbb0a8333f23ee9 |
| 2 | `LAVORI/AUDIT/giro1/RISPOSTA_CHATGPT.md` | 2573 | 14dbda3b4923e567 |
| 3 | `LAVORI/AUDIT/giro2/RIMEDIAZIONE.md` | 72 | a85f12fb95ee486d |
| 4 | `LAVORI/AUDIT/giro2/RISPOSTA_CHATGPT_SINTESI.md` | 56 | ce76cb14060f483a |
| 5 | `LAVORI/AUDIT/giro3/RIMEDIAZIONE.md` | 60 | 5b8081e6a176d8a2 |
| 6 | `LAVORI/AUDIT/giro3/RISPOSTA_CHATGPT_SINTESI.md` | 51 | a90500e0fa43b87a |
| 7 | `LAVORI/AUDIT/giro4/RIMEDIAZIONE.md` | 54 | 7cc8992c73cf08ea |
| 8 | `LAVORI/AUDIT/giro4/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8ae190b74ecaad5c |
| 9 | `LAVORI/AUDIT/giro5/RIMEDIAZIONE.md` | 68 | 5ff2ea018441b2b0 |
| 10 | `LAVORI/AUDIT/giro5/RISPOSTA_CHATGPT_SINTESI.md` | 51 | 4d78d568dccd5d26 |
| 11 | `LAVORI/AUDIT/giro6/RIMEDIAZIONE.md` | 55 | bc88d9d9776fc376 |
| 12 | `LAVORI/AUDIT/giro6/RISPOSTA_CHATGPT_SINTESI.md` | 55 | dc30db1114802eaf |
| 13 | `LAVORI/CI_EVIDENZE.md` | 23 | 7bdf0234c7a6c876 |
| 14 | `LAVORI/DISCRIMINAZIONE.md` | 154 | 082e0081182551a7 |
| 15 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 16 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 17 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 18 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 19 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 20 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 21 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 22 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 23 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 24 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 25 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 26 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 27 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 28 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 29 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 30 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 31 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 32 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 33 | `tutorprova/ai/chiavi.py` | 92 | 3873143492f69938 |
| 34 | `tutorprova/ai/coordinatore.py` | 152 | 45cabbc1bc1b8de6 |
| 35 | `tutorprova/ai/ponte.py` | 64 | 51567ce5fd959c97 |
| 36 | `tutorprova/ai/proposte.py` | 261 | 32f7d7806c47a4ee |
| 37 | `tutorprova/ai/servizi.py` | 239 | 4684eaa2c303ed5e |
| 38 | `tutorprova/ai/subagenti.py` | 313 | 73a4dc49caba0b04 |
| 39 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 40 | `tutorprova/config.py` | 115 | 72ba4cff0075ac26 |
| 41 | `tutorprova/db.py` | 321 | ca70edf6a048be07 |
| 42 | `tutorprova/documenti.py` | 361 | 9e0ceb5f896db4ae |
| 43 | `tutorprova/dominio.py` | 1000 | 849cb3d7eca8a3a5 |
| 44 | `tutorprova/esporta.py` | 258 | 8e5632c12d3b1bd2 |
| 45 | `tutorprova/modello_nazionale.py` | 124 | fcfaffedc09ebf8a |
| 46 | `tutorprova/rotte.py` | 564 | 876ab26502ed9a5a |
| 47 | `tutorprova/scambio.py` | 618 | 569cb3a5badfeb70 |
| 48 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 49 | `tutorprova/static/app.js` | 988 | 36dcbc1b02abf029 |
| 50 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 51 | `tutorprova/static/stile.css` | 64 | 18c38654014dda6e |
| 52 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 53 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 54 | `tests/test_ai.py` | 860 | aea562f6779adff5 |
| 55 | `tests/test_api.py` | 630 | 39afa797bf7d2d83 |
| 56 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 57 | `tests/test_documenti.py` | 243 | 8e13aa4340c7e2b7 |
| 58 | `tests/test_dominio.py` | 342 | 9b29214c8632d633 |
| 59 | `tests/test_esporta.py` | 313 | 23aef0ca6b60063a |
| 60 | `tests/test_giro4.py` | 445 | 67622fdd52c83ed4 |
| 61 | `tests/test_giro5.py` | 345 | 6baf6109f2b3e44f |
| 62 | `tests/test_giro6.py` | 286 | 8768851c8572f115 |
| 63 | `tests/test_modello.py` | 40 | 6d57152694ef788e |
| 64 | `tests/test_scambio.py` | 725 | baef82b664199158 |
| 65 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 66 | `tests/test_ui.py` | 683 | 45f4b5ba89ba6816 |
| 67 | `docs/COLLAUDO_LIVELLO_C.md` | 98 | f238a4bf425dd3c7 |
| 68 | `docs/CONTRATTO_DATI.md` | 217 | c1dcc84e5eea16f8 |
| 69 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | 6b0221502d27d87d |
| 70 | `docs/DECISIONI.md` | 48 | b94bfaf0d6460508 |
| 71 | `docs/GUIDA_UTENTE.md` | 158 | 6390155311fe0d51 |
| 72 | `docs/STATO.md` | 219 | 8acc8332e88708a6 |
| 73 | `docs/schermate/03_dati_percorso.jpg` | binario | 765835eaca354ab4 |
| 74 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | 0a74e56e1ed266d8 |
| 75 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | cbc0e0de1c210f6c |
| 76 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | 54740c20fdbd5e7e |
| 77 | `docs/schermate/09_assistente_proposta.jpg` | binario | 78bcaf21b3f69cdb |
| 78 | `docs/schermate/10_avviso_privacy.jpg` | binario | 07dad008871f9ddf |
| 79 | `docs/schermate/12_ore.jpg` | binario | aa56ae0448765802 |
| 80 | `docs/schermate/13_giorni.jpg` | binario | f6c78d8eaba51ab7 |
| 81 | `docs/schermate/16_condivisione.jpg` | binario | 8514743dfbd461a9 |
| 82 | `docs/schermate/18_impostazioni.jpg` | binario | 12e3fbcea91609d6 |
| 83 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 84 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 85 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 86 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 87 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 88 | `strumenti/audit_contesto_modello.md` | 94 | e7aec1bb0adea0b7 |
| 89 | `strumenti/audit_prompt_modello.md` | 46 | 2b17d05f798b0a45 |
| 90 | `strumenti/pacchetto_audit.py` | 120 | 331988dbbb5f3553 |
| 91 | `strumenti/prova_discriminazione.py` | 69 | 6c78ed50ec46f0d0 |
| 92 | `strumenti/prove_discriminazione.json` | 1183 | 2b9f04dff8dccaab |
| 93 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 94 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 95 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 96 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 301 tests collected in 0.40s); la CI GitHub la esegue su Ubuntu, Windows e macOS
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

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I12 (contratto dei dati v6) in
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

# Rimediazione del giro 6 di audit

Base congelata: commit `96190be` (codice di `6c412d8`, rev11). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 9 (Critici 2, Alti 2, Medi 3, Bassi oggettivi 2). Accettati: 9. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria (tutte tecniche, D-038).

## Arbitrato

- **E2:** superato (93/93 impronte; funzioni e righe citate presenti nel commit inviato).
- **E10:** ogni rilievo riprodotto dall'autore con un test scritto prima della correzione, rosso sul codice di
  `96190be` per la ragione attesa (`tests/test_giro6.py`, più due test dell'API e due dell'interfaccia). I test
  dichiarati protettivi sono verdi anche prima e lo dicono nel loro commento.
- G6-06 e G6-09, dichiarati dal revisore da codice/schermata e da analisi statica, confermati: la schermata 16 diceva
  davvero «riuscita» con il file del collega assente; la riga `dominio.imposta_giorni_mese` della fixture non faceva
  nulla.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 96190be) | Prove di discriminazione |
|---|---|---|---|---|---|
| G6-01 | Alta | Corretto | `scambio.scrivi` sotto `Archivio.pubblicazione()`, blocco dedicato (non quello del database): la seconda scrittura costruisce l'istantanea dopo che la prima ha finito | `test_g6_01_pubblicazione_concorrente_ordinata` | G6-01 |
| G6-02 | Critica | Corretto | `config.scrivi_impostazioni` sotto un `RLock` di modulo; file temporaneo con nome unico, rimosso in ogni caso | `test_g6_02_disattivazione_ai_non_annullata`, `test_g6_02_revoca_privacy_non_annullata`; protettivo `test_g6_02_nessun_file_temporaneo_condiviso` | G6-02, G6-02-privacy |
| G6-03 | Critica | Corretto | `dominio.limite_pagine_testo` (regola unica): `valida_integrita` rifiuta righe di testo fuori dalle pagine; `_verifica_una` considera solo quelle pagine (anche nella ricerca «altrove»); la copertura non conta righe inesistenti. Stessa forma (§4.2): voce di checklist «caricato» senza documenti rifiutata nel ripristino | `test_g6_03_ripristino_pagina_fuori_intervallo` (txt, pdf), `test_g6_03_citazione_pagina_inesistente` (txt, pdf), `test_g6_03_copertura_non_supera_le_pagine`, `test_g6_03_checklist_caricata_senza_documenti_rifiutata` | G6-03-integrita, G6-03-citazione, G6-03-altrove, G6-03-copertura, G6-03-checklist |
| G6-04 | Alta | Corretto | `_estrai_docx` riscritta: corpo, tabelle anche annidate, controlli di contenuto, caselle di testo (la copia `mc:Fallback` non si legge), intestazioni e piè di pagina di ogni sezione. Copertura del Word: «testo estratto da corpo, tabelle, caselle di testo, intestazioni e piè di pagina (…; note e commenti esclusi)» | `test_g6_04_word_intestazioni_tabelle_nidificate`, `test_api.py::test_copertura_testo_pdf_e_word`; protettivo `test_g6_04_word_celle_del_giro5_restano` | G6-04-annidate, G6-04-intestazioni, G6-04-caselle, G6-04-riserva, G6-04-copertura |
| G6-05 | Media | Corretto | Riga TOTALE del foglio Ore con esito in parole (`_esito_ore`: «sotto la soglia» / «soglia raggiunta») | `test_g6_05_esito_totale_ore_xlsx` (0; 49,5; 50; 51) | G6-05 |
| G6-06 | Media | Corretto | `esitoSincronizzazione()` in `app.js` per il dettaglio della Condivisione (in attesa / parziale con il numero dei sospesi / completata / NON riuscita); il registro della rotta conserva `sospesi`. Schermata 16 rigenerata | `test_ui.py::test_g6_06_dettaglio_sincronizzazione_senza_file_del_collega`; asserzione aggiunta a `test_g5_07_messaggio_sincronizzazione_parziale` | G6-06-assente, G6-06-parziale |
| G6-07 | Media | Corretto | `carica_da_bytes` conserva il nome originale (senza cartelle; rifiuta caratteri di controllo e nomi oltre 255 caratteri) e lo passa a `carica_documento(nome_originale=…)`; il file interno resta sanificato. Asserzione permissiva di `test_documenti.py` resa esatta | `test_g6_07_nome_originale_conservato`, `test_g6_07_nome_non_valido_rifiutato` | G6-07, G6-07-nome |
| G6-08 | Bassa (oggettivo) | Corretto | C4 del collaudo: natura «inserita a mano»; la natura «documento» si prova nelle righe G | — (documento) | — |
| G6-09 | Bassa (oggettivo) | Corretto | Fixture `pieno`: docstring vera, riga inerte tolta; giorni di servizio nel backup provati da `test_g6_09_backup_con_giorni_di_servizio` (protettivo) | `test_g6_09_backup_con_giorni_di_servizio` | — |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Relazione checklist-documenti nel ripristino** (stessa classe di G6-03): una voce «caricato» senza documenti,
   che `imposta_checklist` rifiuta, era accettata. Corretta e provata.
2. **Un test che fissava il difetto** (quarta volta in questo progetto): `test_ui.py::test_primo_avvio` esigeva il
   nome sanificato «decreto_nomina.txt» per un file chiamato «decreto nomina.txt». Ora esige il nome vero.
3. **Messaggio di verifica della citazione**: con la nuova regola delle pagine si perdeva l'indicazione utile «testo
   presente nel testo unico del documento» per una citazione a pagina 2 di un Word (`test_g3_09…` rosso). Ripristinata:
   se la pagina citata non esiste si cerca comunque nelle pagine vere; se il testo non c'è, la nota dice «il documento
   non ha una pagina N».
4. **Testo ripetuto nella schermata rigenerata**: «in attesa del file del collega (nulla da applicare)» seguito dal
   messaggio «… nulla da applicare.»; tolta la parentesi.

## Numeri

- Suite: 301 test verdi su Linux (278 + 23). Prove di discriminazione: 142/142 (124 + 18).
- Le 18 nuove prove: 18/18 discriminano al primo tentativo.

## Non eseguito

- Una prova di discriminazione per il nome unico del file temporaneo delle impostazioni: con il blocco, due scritture
  non si sovrappongono più, quindi il nome unico non è osservabile da un test; resta come difesa in profondità, il
  test protettivo controlla solo che non resti alcun file temporaneo.
- Collaudo di livello C (righe nuove H12–H14, C4 corretta): a carico del committente.


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
