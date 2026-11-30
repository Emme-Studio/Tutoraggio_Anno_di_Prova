# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 9 |
| Data di questa consegna | 2026-11-30 |
| Commit esaminato | `dec1457` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 1743676 | `4d5d150c6671332d3e55f4e1c46f50e4097bb85cfa6542d64202a552e255530e` | artefatto principale: 102 file |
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
| 13 | `LAVORI/AUDIT/giro7/RIMEDIAZIONE.md` | 51 | 0a157593a23c62b1 |
| 14 | `LAVORI/AUDIT/giro7/RISPOSTA_CHATGPT_SINTESI.md` | 47 | 70aed21e69c6e113 |
| 15 | `LAVORI/AUDIT/giro8/RIMEDIAZIONE.md` | 48 | d99c724cf0897531 |
| 16 | `LAVORI/AUDIT/giro8/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8c8d0b95ee521f95 |
| 17 | `LAVORI/CI_EVIDENZE.md` | 27 | 8dc72c6d5c987511 |
| 18 | `LAVORI/DISCRIMINAZIONE.md` | 188 | 22660605bce34edf |
| 19 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 20 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 21 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 22 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 23 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 24 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 25 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 26 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 27 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 28 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 29 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 30 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 31 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 32 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 33 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 34 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 35 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 36 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 37 | `tutorprova/ai/chiavi.py` | 97 | f8d98cedbd3ffb7b |
| 38 | `tutorprova/ai/coordinatore.py` | 154 | 6b065a5029d0b135 |
| 39 | `tutorprova/ai/ponte.py` | 64 | df2681504a393ad9 |
| 40 | `tutorprova/ai/proposte.py` | 278 | 2d0b74920c6b4800 |
| 41 | `tutorprova/ai/servizi.py` | 267 | 782ed00210df4791 |
| 42 | `tutorprova/ai/subagenti.py` | 328 | bb1a49da0732a51c |
| 43 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 44 | `tutorprova/config.py` | 115 | 72ba4cff0075ac26 |
| 45 | `tutorprova/db.py` | 321 | ca70edf6a048be07 |
| 46 | `tutorprova/documenti.py` | 365 | 7c11e2e067d7d5bb |
| 47 | `tutorprova/dominio.py` | 1056 | 964b48324ec6a807 |
| 48 | `tutorprova/esporta.py` | 285 | 416df24e4173ba0e |
| 49 | `tutorprova/modello_nazionale.py` | 124 | fcfaffedc09ebf8a |
| 50 | `tutorprova/rotte.py` | 572 | b680f367407acc07 |
| 51 | `tutorprova/scambio.py` | 621 | dd458c64766d5783 |
| 52 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 53 | `tutorprova/static/app.js` | 991 | d5937ae3c9d4f296 |
| 54 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 55 | `tutorprova/static/stile.css` | 63 | 60132b8163dbb057 |
| 56 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 57 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 58 | `tests/test_ai.py` | 869 | 5c87e0fbe468ebbd |
| 59 | `tests/test_api.py` | 711 | e3f133026b7a0762 |
| 60 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 61 | `tests/test_documenti.py` | 243 | 8e13aa4340c7e2b7 |
| 62 | `tests/test_dominio.py` | 342 | 9b29214c8632d633 |
| 63 | `tests/test_esporta.py` | 313 | 23aef0ca6b60063a |
| 64 | `tests/test_giro4.py` | 445 | 67622fdd52c83ed4 |
| 65 | `tests/test_giro5.py` | 345 | 6baf6109f2b3e44f |
| 66 | `tests/test_giro6.py` | 286 | 8768851c8572f115 |
| 67 | `tests/test_giro7.py` | 279 | 5a3215e0da0e861e |
| 68 | `tests/test_giro8.py` | 240 | 3384cbfeea57f3d6 |
| 69 | `tests/test_modello.py` | 40 | 6d57152694ef788e |
| 70 | `tests/test_scambio.py` | 725 | baef82b664199158 |
| 71 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 72 | `tests/test_ui.py` | 713 | 1565c143ca659853 |
| 73 | `docs/COLLAUDO_LIVELLO_C.md` | 104 | ad8b76c51e6fdd00 |
| 74 | `docs/CONTRATTO_DATI.md` | 230 | 50f5a1b73d4006cb |
| 75 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | 6b0221502d27d87d |
| 76 | `docs/DECISIONI.md` | 50 | 87288cdd84a8653e |
| 77 | `docs/GUIDA_UTENTE.md` | 161 | 5a516cd87983d92c |
| 78 | `docs/STATO.md` | 264 | d659e2e57971a247 |
| 79 | `docs/schermate/03_dati_percorso.jpg` | binario | ccfbc583c6914bcc |
| 80 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | 0a74e56e1ed266d8 |
| 81 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | cbc0e0de1c210f6c |
| 82 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | 54740c20fdbd5e7e |
| 83 | `docs/schermate/09_assistente_proposta.jpg` | binario | 057e4c8c5d082882 |
| 84 | `docs/schermate/10_avviso_privacy.jpg` | binario | 07dad008871f9ddf |
| 85 | `docs/schermate/12_ore.jpg` | binario | eb20a1455c6ef76c |
| 86 | `docs/schermate/13_giorni.jpg` | binario | 2851da1085e649a3 |
| 87 | `docs/schermate/16_condivisione.jpg` | binario | 139c56994e748cdb |
| 88 | `docs/schermate/18_impostazioni.jpg` | binario | d37ec66d6566bafd |
| 89 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 90 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 91 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 92 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 93 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 94 | `strumenti/audit_contesto_modello.md` | 94 | ea681ab3d5445dd8 |
| 95 | `strumenti/audit_prompt_modello.md` | 46 | 11a7d94fa147cb4b |
| 96 | `strumenti/pacchetto_audit.py` | 120 | 331988dbbb5f3553 |
| 97 | `strumenti/prova_discriminazione.py` | 78 | a0b89baa5e008a13 |
| 98 | `strumenti/prove_discriminazione.json` | 1466 | a1c5d894baa67ee1 |
| 99 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 100 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 101 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 102 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 403 tests collected in 0.40s); la CI GitHub la esegue su Ubuntu, Windows e macOS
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

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I12 (contratto dei dati v8) in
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

# Rimediazione del giro 8 di audit

Base congelata: commit `9a46942` (codice di `6c66ce8`, rev13). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 9 (Critici 1, Alti 2, Medi 4, Bassi oggettivi 2). Accettati: 9. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria (tutte tecniche, D-040).

## Arbitrato

- **E2:** superato (99/99 impronte, CRC; funzioni citate presenti nel commit inviato).
- **E10:** ogni rilievo riprodotto dall'autore con un test rosso sul codice di `9a46942` per la ragione attesa
  (`tests/test_giro8.py`, un test dell'interfaccia, test esistenti corretti). G8-07, riprodotto dal revisore in Node.js,
  è riprodotto nel browser vero (Playwright). **G8-08 non verificato personalmente dall'autore** (la lettura del PDF
  dell'USR Lazio richiedeva un'approvazione non disponibile): D-016 ora cita «art. 5 cc. 1-2», corretto in ogni caso
  (i commi di N06/N07, confermati dai revisori), con la nota che il revisore colloca il termine al c. 2.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 9a46942) | Prove di discriminazione |
|---|---|---|---|---|---|
| G8-01 | Critica | Corretto | `documenti.AMBITO_WORD`, unica descrizione di ciò che si legge del Word, usata da `rotte` (Documenti) e da `subagenti.dichiarazione_copertura` (assistente); un Word non è mai «incluso per intero». Collaudo B4 allineato. **Il test protettivo del giro 7 che esigeva «incluso per intero» per un Word fissava il difetto** (quinta volta in questo progetto): riscritto | `test_g8_01_word_mai_incluso_per_intero_per_l_assistente` (DOCX vero con commento), `…_stessa_descrizione_in_documenti_e_assistente`, `test_giro7.py::test_g7_02_word_con_testo_dichiarato_con_il_suo_ambito`; protettivo `…_testo_semplice_resta_per_intero` | G8-01, G8-01-ponte |
| G8-02 | Alta | Corretto | `_RifiutaRedirect` in `servizi._apri` (sempre, anche in locale); un 3xx diventa «redirezione … non seguita» | `test_g8_02_redirect_non_seguito_e_credenziali_non_inoltrate` (due server locali) | G8-02, G8-02-messaggio |
| G8-03 | Alta | Corretto | In `approva` la scadenza si valida per prima (tipo testo o null, poi `dominio._data`); `data_nella_citazione` non solleva mai. Stessa forma: `dominio._data` accettava un numero (20261031 → 31/10/2026). Test generale dei tipi rifatto: id veri di ogni tipo (una proposta nuova per ogni richiesta), campi anche in `modifiche`, e alla fine `valida_integrita` sull'archivio | `test_g8_03_approvazione_rifiuta_date_non_valide` (9), `…_data_nella_citazione_mai_eccezioni` (5), `…_dominio_accetta_solo_date_scritte_come_testo` (3); protettivo `…_approvazione_senza_scadenza_resta_ammessa` | G8-03, G8-03-citazione, G8-03-dominio |
| G8-04 | Media | Corretto | Ogni cella di testo dell'Excel con tipo «s» | `test_g8_04_codici_di_errore_restano_testo` (7 codici, Scadenzario e Punti) | G8-04 |
| G8-05 | Media | Corretto | Regola unica d'ingresso `dominio.controlla_testo` (compito, punto, percorso; a capo e tabulazioni ammessi), quindi anche scambio e ripristino; seconda difesa nelle esportazioni Excel e ICS con messaggio | `test_g8_05_caratteri_di_controllo_rifiutati_all_ingresso` (4), `…_esportazioni_difese_anche_con_dati_gia_presenti`; protettivo `…_a_capo_e_tabulazioni_restano_ammessi` | G8-05-ingresso, G8-05-excel, G8-05-ics |
| G8-06 | Media | Corretto | `prova_discriminazione.main` rifiuta id inesistenti (anche in selezioni miste) e selezioni vuote, codice 2 | `test_g8_06_identificativi_inesistenti_rifiutati` (2); protettivo `…_selezione_valida_eseguita` | G8-06 |
| G8-07 | Media | Corretto | «Copiato» solo se `writeText` o `execCommand("copy")` riescono; altrimenti messaggio rosso e testo selezionato | `test_ui.py::test_g8_07_copia_non_riuscita_dichiarata` | G8-07 |
| G8-08 | Bassa (oggettivo) | Corretto (vedi arbitrato) | D-016: «art. 5 cc. 1-2» | — | — |
| G8-09 | Bassa (oggettivo) | Corretto | Tolta la regola `pre.messaggio-ponte` | — | — |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Date numeriche nel dominio**: `_data` convertiva in testo e accettava «20261031» come data ISO compatta.
2. **Il test generale dei tipi del giro 7 non raggiungeva l'approvazione** (id sbagliato, corpo non annidato) e non
   controllava la proprietà: rifatto come indicato dal revisore. Limite dichiarato: «False → nessuna scadenza» non
   lascia dati non validi, quindi la verifica finale dell'archivio non lo vede; lo sorveglia il test di dominio (la
   prova G8-03-api, tentata, non discriminava ed è stata tolta).
3. **Caratteri di controllo anche nei testi del percorso** (scuola, nomi), non solo nei compiti: stessa regola.

## Numeri

- Suite: 403 test verdi su Linux. Prove di discriminazione: 177 (164 + 13), esito in `LAVORI/DISCRIMINAZIONE.md`.
  Schermate rigenerate.

## Non eseguito

- Verifica personale del comma di art. 5 (G8-08).
- Collaudo di livello C (righe nuove H18–H20, B4 corretta): a carico del committente.


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
