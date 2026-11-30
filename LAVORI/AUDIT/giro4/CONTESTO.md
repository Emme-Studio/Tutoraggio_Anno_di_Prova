# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 4 |
| Data di questa consegna | 2026-11-30 |
| Commit esaminato | `3c6bc7c` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 1457581 | `b5a592905c6f10c7388330c607b98c18ff1fb0e119e559905d12c9ecb8e4b01d` | artefatto principale: 87 file |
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
| 7 | `LAVORI/CI_EVIDENZE.md` | 25 | 1362d850ba179696 |
| 8 | `LAVORI/DISCRIMINAZIONE.md` | 103 | ed8bb5b50957a239 |
| 9 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 10 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 11 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 12 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 13 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 14 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 15 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 16 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 17 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 18 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 19 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 20 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 21 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 22 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 23 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 24 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 25 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 26 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 27 | `tutorprova/ai/chiavi.py` | 92 | 3873143492f69938 |
| 28 | `tutorprova/ai/coordinatore.py` | 152 | 45cabbc1bc1b8de6 |
| 29 | `tutorprova/ai/ponte.py` | 64 | 51567ce5fd959c97 |
| 30 | `tutorprova/ai/proposte.py` | 257 | e6602f8876097263 |
| 31 | `tutorprova/ai/servizi.py` | 228 | 8696b6e8f0e4d53d |
| 32 | `tutorprova/ai/subagenti.py` | 313 | 73a4dc49caba0b04 |
| 33 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 34 | `tutorprova/config.py` | 100 | e1d48fc260792617 |
| 35 | `tutorprova/db.py` | 285 | 40a69a4cd8e7f8de |
| 36 | `tutorprova/documenti.py` | 308 | 836f24c01f299807 |
| 37 | `tutorprova/dominio.py` | 794 | dda6f3571aafd370 |
| 38 | `tutorprova/esporta.py` | 252 | 99b08637387b1adb |
| 39 | `tutorprova/modello_nazionale.py` | 124 | fcfaffedc09ebf8a |
| 40 | `tutorprova/rotte.py` | 558 | 68288dc44623a186 |
| 41 | `tutorprova/scambio.py` | 520 | 30cd4b9473c1c658 |
| 42 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 43 | `tutorprova/static/app.js` | 970 | 0e4be6a0e3eccb83 |
| 44 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 45 | `tutorprova/static/stile.css` | 64 | 18c38654014dda6e |
| 46 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 47 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 48 | `tests/test_ai.py` | 841 | 203b516b84ce4566 |
| 49 | `tests/test_api.py` | 605 | e584cf537511c34a |
| 50 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 51 | `tests/test_documenti.py` | 243 | 60725d53ba4e2825 |
| 52 | `tests/test_dominio.py` | 342 | 9b29214c8632d633 |
| 53 | `tests/test_esporta.py` | 305 | 501abdfbfd2d32cb |
| 54 | `tests/test_modello.py` | 40 | 6d57152694ef788e |
| 55 | `tests/test_scambio.py` | 718 | 16a97791289450a5 |
| 56 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 57 | `tests/test_ui.py` | 627 | f4f94ebd35f10c35 |
| 58 | `docs/COLLAUDO_LIVELLO_C.md` | 91 | a5f3508d66d9bc67 |
| 59 | `docs/CONTRATTO_DATI.md` | 183 | e351f177ebe76fb4 |
| 60 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | 6b0221502d27d87d |
| 61 | `docs/DECISIONI.md` | 44 | f04e922900787559 |
| 62 | `docs/GUIDA_UTENTE.md` | 151 | f000962f8defaefb |
| 63 | `docs/STATO.md` | 138 | 368e68bfa7cff756 |
| 64 | `docs/schermate/03_dati_percorso.jpg` | binario | 746695703f1df4fc |
| 65 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | ab2d682f2c69d08f |
| 66 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | 74212d9ec35ae713 |
| 67 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | de69ef70cc48db6c |
| 68 | `docs/schermate/09_assistente_proposta.jpg` | binario | daa873efd1eabeb6 |
| 69 | `docs/schermate/10_avviso_privacy.jpg` | binario | 05dc9a6dcec10313 |
| 70 | `docs/schermate/12_ore.jpg` | binario | 88a168dbe47f357a |
| 71 | `docs/schermate/13_giorni.jpg` | binario | 13884b471a7735bc |
| 72 | `docs/schermate/16_condivisione.jpg` | binario | 548a828830a5c988 |
| 73 | `docs/schermate/18_impostazioni.jpg` | binario | 739f2515b28d38f0 |
| 74 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 75 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 76 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 77 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 78 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 79 | `strumenti/audit_contesto_modello.md` | 94 | cbae781ba755942b |
| 80 | `strumenti/audit_prompt_modello.md` | 46 | b548526cc7054df1 |
| 81 | `strumenti/pacchetto_audit.py` | 120 | 331988dbbb5f3553 |
| 82 | `strumenti/prova_discriminazione.py` | 69 | 6c78ed50ec46f0d0 |
| 83 | `strumenti/prove_discriminazione.json` | 771 | 3dfce53f60bc68b9 |
| 84 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 85 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 86 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 87 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 231 tests collected in 0.72s); la CI GitHub la esegue su Ubuntu, Windows e macOS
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

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I12 (contratto v3) in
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

## Tabella di rimediazione del giro 3 (commit esaminato b5ea5d3 → commit corretto: vedi CONTESTO §1)

Arbitrato dell'autore, prima di entrare nel merito:

- **E2, identità dell'esame:** superato (84/84 file e impronte; numerazione e funzioni citate esistenti).
- **E1:** non applicabile (14 rilievi, 4 Critici e 4 Alti).
- **E10, verifiche dichiarate:** G3-01 e G3-05 **riprodotti dall'autore** con uno script indipendente prima di
  correggere; G3-02, G3-03, G3-04 e G3-07 confermati per lettura del codice esaminato e poi da test che falliscono
  sulla versione esaminata (ogni prova di discriminazione G3-* riporta il codice al comportamento esaminato e
  osserva il rosso). G3-06 confermato per lettura (`inWizard` copre tutto quando manca il profilo).
  G3-10 confermato sulla schermata consegnata (campo data vuoto con «dd/mm/yyyy»).
- **G3-01 è un errore dell'autore**: D-029 era stata applicata al riepilogo ma non a `valida_integrita`.
- **Raccomandazione strutturale del revisore accolta prima delle correzioni puntuali:** ogni regola sui dati
  persistenti ora esiste una volta sola in `dominio` ed è chiamata da tutti i canali (contratto v3, I10), e c'è un
  test di composizione: dopo ogni passo di una sequenza di operazioni ammesse, sincronizzazione compresa, entrambe
  le installazioni superano `valida_integrita` e il loro backup si ripristina identico.

Due scelte di comportamento sono state chieste al committente (quesiti uno per uno, con opzioni):
D-030 per G3-01 (opzione A: cambio d'anno rifiutato con mesi estranei) e D-031 per G3-07 (opzione A: rifiuto
dell'eliminazione dell'ultimo file di un obbligatorio). Le altre scelte tecniche sono D-032…D-034.

### Nuovi rilievi G3-01 … G3-14

| # | Gravità | Correzione | Test / prova | Verifica del revisore |
|---|---|---|---|---|
| G3-01 | Critica | **D-030 (sostituisce D-029, scelta del committente):** `controlla_cambio_anno` rifiuta il cambio d'anno con giorni non eliminati di mesi estranei, nella modifica locale e nel cambio ricevuto dallo scambio (che resta in sospeso con avviso). Eliminazione di un mese: contrassegno `eliminato` con revisione, propagato al collega; pulsante «Elimina» nella sezione Giorni. Il riepilogo non ha più «mesi esclusi» | `test_g3_01_*` (dominio, scambio, UI), test di composizione; prove G3-01-cambio, G3-01-propagazione, G3-01-ui, G3-composizione, G2-01-regola | |
| G3-02 | Alta | Lo scambio applica al cambio d'anno le stesse regole del dominio (`controlla_limite_percorsi` con la motivazione locale, `controlla_cambio_anno`); in conflitto l'aggiornamento resta in sospeso con avviso e si riapplica dopo la correzione | `test_g3_02_cambio_anno_dallo_scambio_rispetta_le_regole`; prova G3-02 | |
| G3-03 | Critica | Lo scambio usa `valida_giorni` (interi, entro la durata del mese), `valida_attivita` (ore finite, niente booleani), `normalizza_percorso` (percentuale intera, senza troncamenti) e revisioni intere; un valore impossibile rifiuta l'intero file. Schema: vincoli `typeof` su percentuale e giorni | `test_g3_03_valori_impossibili_dallo_scambio_rifiutati`; prove G3-03-giorni, G3-03-percorso | |
| G3-04 | Alta | `valida_integrita` copre il contratto: UUID e valori canonici del percorso, un solo percorso per il neoassunto, giorni con `valida_giorni`, attività con `valida_attivita`, profilo, origini e autori dei compiti. Nel ripristino i tipi JSON si controllano prima dell'inserimento (niente booleani, niente decimali al posto di interi). **Divergenza dichiarata:** lo stato del ruolo non proprietario non si esige `da_fare` (D-032: renderebbe non ripristinabile uno stato raggiungibile cambiando il proprietario) | `test_g3_04_ripristino_rifiuta_cio_che_il_programma_non_scriverebbe` (7 casi, ciascuno verificato per la sua ragione); prove G3-04-tipi, G3-04-neoassunto | |
| G3-05 | Critica | `valida_uuid4` (UUID4 canonico) su creazione con id esterno, lettura e importazione dei file di scambio, nome del file e ripristino; seconda difesa: `_dentro` rifiuta ogni destinazione fuori dalla cartella di scambio, in lettura e scrittura | `test_g3_05_identificativo_non_uuid_rifiutato`; prove G3-05-uuid, G3-05-cartella | |
| G3-06 | Critica | Il ripristino è nel primo avvio («Oppure: ripristina un backup», passo 1); in Impostazioni solo la spiegazione, nessun pulsante destinato al rifiuto | `test_g3_06_ripristino_dal_primo_avvio` (UI); prova G3-06 | |
| G3-07 | Alta | **D-031 (scelta del committente):** dopo il primo avvio l'ultimo file di un obbligatorio non si elimina se la voce non è già risolta in altro modo; messaggio con cosa fare | `test_g3_07_ultimo_file_obbligatorio_dopo_l_avvio`; prova G3-07 | |
| G3-08 | Alta | Consenso privacy accettato solo come booleano per un servizio esistente (API) e letto solo come `True` (server e interfaccia); il ponte ha il suo avviso prima del primo messaggio, verificato anche dal server; l'avviso dice che oltre ai documenti può esserci l'elenco dei compiti | `test_ai_spento_e_ponte`, `test_g2_04_*` (consenso "false" nel file), test UI del ponte; prove G3-08-booleano, G3-08-ponte, G3-08-consenso, G3-08-ui | |
| G3-09 | Media | All'approvazione esito e nota della verifica si aggiornano insieme (nota tolta se non c'è più) | `test_g3_09_nota_aggiornata_con_l_esito_e_testo_unico`; prova G3-09 | |
| G3-10 | Bassa | Date come testo `gg/mm/aaaa` validate (D-033); mese da elenco dei mesi dell'anno; schermate rigenerate | asserzioni nel test UI dello scadenzario; prova G3-10; `docs/schermate/12_ore.jpg` | |
| G3-11 | Media | «Ultima lettura» aggiornata solo se il file del collega è stato letto e applicato; **stessa forma trovata dall'autore nell'intestazione** («sincronizzata alle…» anche senza il file del collega) e corretta; il test che fissava «sincronizzata» è stato riscritto | test UI delle sezioni; prove G3-11-lettura, G3-11-intestazione | |
| G3-12 | Media | `stato_git` controlla l'intero ambito (cartelle incluse e `LAVORI`, file non tracciati compresi): un file tracciato eliminato blocca il pacchetto | `test_g3_12_file_tracciato_eliminato_blocca_il_pacchetto` (repository git temporaneo); prova G3-12 | |
| G3-13 | Media | `annoCorrente`: nuovo anno da settembre (`getMonth() >= 8`), come la finestra del dominio | `test_g3_13_anno_corrente_da_settembre` (orologio simulato); prova G3-13 | |
| G3-14 | Bassa | N23: «Colloquio e test finale davanti al Comitato di valutazione»; descrizione con art. 13 c. 2 e c. 3 | `test_g3_14_colloquio_e_test_finale_distinti`; prova G3-14 | |

### Residui e osservazioni del giro 3

| Voce | Correzione |
|---|---|
| Residuo G2-07 (nota «testo presente a pagina 1» per documenti senza pagine) | «testo presente nel testo unico del documento»; test e prova G2-07-residuo |
| C08 (criterio scritto male) | criterio riscritto: avvisi distinti per soglie minime, monte ore e tetto ordinario degli incontri |
| T2 («modello più economico») | commento corretto in `config.py`: valore proposto a basso costo, non un confronto con tutti i modelli |
| R11 (interi e numeri finiti non usati da ogni canale) | chiuso da G3-03 e G3-04 |
| G2-10 (solo limite probatorio) | nessuna modifica; resta da collaudare con un portachiavi reale (Livello B in CI, C dal committente) |
| D-019 | invariato: compatibilità reale con `2023-06-01` non certificata (Livello C) |

### Trovati dall'autore durante la rimediazione

- Intestazione «Condivisione: sincronizzata» senza il file del collega (stessa forma di G3-11).
- Messaggi dello scambio con accenti scritti come apostrofi («non c'e'», «gia'»): corretti in 28 righe.
- Transazioni non rientranti: le funzioni di dominio ora transazionali non si potevano chiamare dentro scambio
  e approvazione; risolto con SAVEPOINT (D-034).
- Test dei sottoinsiemi del revisore: le due verifiche che falliscono nel suo ambiente dipendono da `keyring`
  assente; in CI `keyring` è installato e i test girano (vedi `LAVORI/CI_EVIDENZE.md`).


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
