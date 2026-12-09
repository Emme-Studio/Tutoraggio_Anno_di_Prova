# File di stato del progetto

> Cresce per sezioni, una per sessione. Nessuno riscrive o cancella le sezioni precedenti (§6.3).

Versionamento: modo = ibrido ; eventi automatici = commit alla generazione (rev00), commit dopo ogni giro di audit corretto e riverificato, push solo sul ramo `sviluppo`. Merge su `main`, etichette di versione e rilasci: solo su richiesta del committente.

## Sessione 1 — 2026-11-30 (Opus, presidiata, poi autonoma)

- Quesiti sottoposti al committente uno per uno: decisioni D-001…D-010.
- Scritti: contratto dati v1, criteri di accettazione C01–C35, registro decisioni.
- Repository GitHub: **non ancora creato** (la sessione non può creare repository; richiesto al committente).
- Repository creato dal committente: `Emme-Studio/tutoraggio_anno_di_prova`; ramo di lavoro `sviluppo`.
- Commit rev00 (nucleo) e incarichi ondata 1; push su `sviluppo`.
- Lanciati 4 subagenti Sonnet in parallelo (W1A documenti/esporta, W1B scambio, W1C AI, W1D avvio/pacchetti/CI).
- Modelli AI proposti aggiornati da fonti ufficiali (D-018): la prima bozza aveva nomi superati.
- Strumento `strumenti/prova_discriminazione.py`: 10/10 prove sul nucleo discriminano (C01–C04, C07, C08, C10, I3, I4, C13).
- **Difetto dello strumento trovato e corretto (§2.2):** una perturbazione della stessa lunghezza
  scritta nello stesso secondo lasciava in `__pycache__` un `.pyc` ritenuto valido dopo il ripristino,
  e il "verde dopo" falliva su codice già ripristinato (C04). Correzione: `-B` e
  `PYTHONDONTWRITEBYTECODE=1`. Conseguenza da verificare (§4.2): le prove di discriminazione dichiarate
  dai subagenti possono avere lo stesso difetto → si rieseguono tutte con lo strumento alla raccolta.
- **Interferenza scoperta (§4.2, §7.1.1):** W1A ha visto 3 errori di raccolta transitori ("ORE_NAZIONALI mancante") mentre
  `strumenti/prova_discriminazione.py` perturbava `modello_nazionale.py`/`dominio.py`. Verificato con `git diff`: i file
  del nucleo sono identici al commit. Regola aggiunta: **le prove di discriminazione sui file condivisi si eseguono solo
  quando nessun'altra sessione sta lavorando nel repository** (sono scritture su file comuni, anche se temporanee).
- **Consolidamento ondata 1 (presidiato):** suite 144 → 146 test verdi dopo due test aggiunti dal PM.
  - Strumento di discriminazione rieseguito sui moduli dei subagenti: C11, C14, C15, C16, C21, C23, C24 discriminano.
  - **C17 non discriminava** (§1): il test sorvegliava solo record già presenti; un file altrui poteva *inserire*
    record nuovi attribuiti al ruolo locale senza che nessun test se ne accorgesse (la difesa c'era, la sorveglianza no).
    Aggiunto `test_record_nuovo_attribuito_al_ruolo_locale_ignorato`: ora discrimina.
  - **C21 parziale:** il confronto canonico non sorvegliava la copertura delle tabelle. Aggiunto test che confronta
    l'elenco del backup con lo schema reale (`sqlite_master`): discrimina.
  - Anthropic `anthropic-version`: D-019. Bivi dei subagenti: D-020.
  - NON provato in questa fase: servizi AI reali, portachiavi Windows/macOS, build Windows/macOS (partirà con il push).
- **CI, primo push (rev01):** due difetti visibili solo su macchine vere (§4.4 Livello B):
  1. `build.yml` usava `python -m pyinstaller` nel job Windows e `python -m PyInstaller` nel job macOS: il modulo
     si chiama `PyInstaller`; il subagente aveva provato su Linux con il comando `pyinstaller`. Corretto (§4.2:
     cercate e corrette tutte le occorrenze, anche in `README_BUILD.md`).
  2. `test_chiave_non_su_disco` presupponeva l'assenza del portachiavi (vero solo su Linux): su Windows e macOS il
     portachiavi esiste e la chiave vi viene salvata (comportamento corretto). Test reso deterministico con il
     backend `fail` forzato.
  Aggiunto `pyyaml` a requirements-dev: il test di struttura dei workflow era saltato in CI.
- **CI rev02 (4605b0c): tutto verde.** Test 146/146 su ubuntu, windows, macos. Eseguibili: Windows e macOS
  compilati, `--autotest` → `AUTOTEST OK 0.1.0` su entrambi (C33, C34 Livello B superati per il nucleo senza UI).
  Artefatti: TutorProva-0.1.0-4605b0c-windows (22,1 MB), -macos (20,8 MB).
- **Ondata 2 (W2, rotte e interfaccia) consolidata:** 183 test verdi. Controllo visivo del PM sulle schermate:
  **due difetti di forma non visti da nessun test** — `[object HTMLParagraphElement]` accanto a «Copia» (array passato
  a `replaceChildren` senza espansione) e «1 pagine su 1». Corretti; trovato che due test (UI e API) avevano
  **fissato nell'asserzione il testo sgrammaticato** (un test che consolida il difetto). Aggiunto controllo di classe:
  ogni schermata dei test UI fallisce se il testo visibile contiene `[object `, `undefined` o `NaN` (prova F-residui:
  discrimina). Cercata la stessa forma (§4.2): nessun'altra chiamata DOM riceve array non espansi.
- Strumento di discriminazione: 32 prove; C31-cambio dava due ragioni di rosso entrambe corrette ma alternate secondo i
  tempi di aggiornamento della pagina (misurato su 5 esecuzioni: 2/3): lo strumento ora accetta più ragioni **solo se
  dichiarate** nel JSON. Lo strumento riporta anche le righe d'errore quando una prova non discrimina.
- **CI rev03:** Linux e macOS verdi; **Windows: 1 difetto reale.** Eliminare un documento il cui file è ancora aperto
  (nel test: risposta di download non chiusa; nella realtà: Word, anteprima) → `PermissionError [WinError 32]` → 500
  "errore imprevisto". Correzione: errore leggibile 409 ("aperto in un altro programma… non è stato eliminato"),
  nessuna riga cancellata (lo spostamento avviene prima della transazione). Test nuovo con `shutil.move` che fallisce:
  discrimina (W-file-aperto). §4.2: stessa forma in `config.scrivi_impostazioni` (`os.replace` senza gestione) →
  5 tentativi e poi errore leggibile, con test. `scambio.scrivi` aveva già i tentativi; `avvio` già gestisce OSError.
- Audit giro 1 inviato a ChatGPT (sforzo di ragionamento "High") alle ~10:40 sul commit 405ffc7 (rev03).
  Nota piattaforma: lo strumento Chrome carica solo file presi dalla cartella collegata e messi in
  `/mnt/user-data/uploads/...` (non accetta percorsi Windows né `/mnt/user-data/outputs`).

## Audit giro 1 (ChatGPT, sforzo High) — esito e rimediazione

- Risposta integrale salvata in `LAVORI/AUDIT/giro1/RISPOSTA_CHATGPT.md` (la pagina era troncata a 50 000 su 69 012
  caratteri: le parti 8–12 e T1–T8 recuperate a blocchi dalla pagina e lette per intero).
- Arbitrato (E2): numerazione 51/51 coerente, impronte coincidenti. E1 non applicabile (20 rilievi). E10: le
  dichiarazioni di verifica sono state ricontrollate; i 7 controesempi riprodotti dal revisore sono stati riprodotti
  anche dall'autore con uno script indipendente.
- 20 rilievi (3 Critici, 9 Alti, 6 Medi, 2 Bassi oggettivi): **tutti accolti** (R14 in parte, motivato). Tabella in
  `LAVORI/AUDIT/giro1/RIMEDIAZIONE.md`. Decisioni D-022…D-026.
- Classe di difetto ricorrente trovata dal revisore e confermata: **test che consolidano il difetto** (C13 non
  pertinente, contrassegno senza data, TXT "1 pagina"): stesso schema già visto al consolidamento W2. Nella
  riscrittura ogni test nuovo è stato visto fallire sulla versione esaminata (prove di discriminazione: 48/48).
- Stessa forma cercata altrove (§4.2): `Number(...) || 100` lato interfaccia (R11 anche nel browser), TXT con
  `pagine = 1` incoerente col Word (R14).
- Suite: 203 test verdi su Linux. CI del commit di rimediazione: vedi sezione successiva.
- **CI rev05 (1b4a78c): verde su tutto.** Test 203/203 su ubuntu, windows, macos; eseguibili Windows e macOS con
  `AUTOTEST OK 0.1.0`. Su macOS 5 avvisi: eccezione EBADF nel thread di waitress alla chiusura (socket chiusi con il
  ciclo ancora in `select()`). Corretto: ciclo interrompibile, chiusura dei socket dopo l'uscita dal ciclo; la CI ora
  fallisce su qualunque eccezione non gestita in un thread (`-W error::PytestUnhandledThreadExceptionWarning`).
  Su Linux il difetto non si manifesta: la prova è di Livello B (macOS in CI).

## Audit giro 2 (ChatGPT, sforzo Alto, commit 628a22d) — esito e rimediazione

- Verdetto: 6,5/10, **non idoneo**, giro 3 richiesto. Identità dell'esame confermata (80/80 file, impronte).
  Sintesi in `LAVORI/AUDIT/giro2/RISPOSTA_CHATGPT_SINTESI.md` (testo integrale letto dalla pagina per intero,
  non copiato nel pacchetto); arbitrato e tabella in `LAVORI/AUDIT/giro2/RIMEDIAZIONE.md`.
- Rilievi del giro 1: 12 risolti, 7 parziali (R01, R02, R04, R05, R08, R09, R14), 1 regressione (R13).
  Nuovi: G2-01…G2-12 (2 Critici, 3 Alti, 5 Medi, 2 Bassi). **Tutti accolti**; G2-01 con una divergenza
  dichiarata dalla proposta del revisore (D-029), G2-08 in forma prudente (commi «1-2», verifica letterale del
  DM non eseguita: lo strumento di lettura web chiede un permesso non concesso). Decisioni D-027…D-029.
- Classe di difetto confermata: **una regola corretta in un canale e non negli altri** (inserimento sì, cambio
  d'anno / scambio / ripristino no). Risposta strutturale: regole uniche (`mese_nell_anno`, `voce_risolta`,
  `verifica_complessiva`), vincoli CHECK nello schema e `valida_integrita` prima di confermare un ripristino
  (contratto v2, I10).
- Stessa forma cercata altrove (§4.2): il test UI nuovo di G2-05 ha trovato il pulsante «Nuovo percorso»
  nascosto con tre percorsi **in totale** (conteggio non per anno, come G2-05) — corretto. Rigenerando le
  schermate (controllo visivo del PM) trovati 4 difetti di forma non visti dai test (doppie parentesi,
  etichetta attaccata al pulsante, casella separata dal testo, messaggio col vecchio nome del pulsante) e il
  campo data ancora `mm/dd/yyyy`: in Chromium headless il formato segue `LANG`, non solo `--lang`; i test UI
  ora girano con lingua di sistema italiana.
- Nota del revisore su R11 accolta: interi esatti (`_intero`) e numeri finiti (`_numero`).
- Suite: 219 test verdi su Linux. Prove di discriminazione: **69/69** (`LAVORI/DISCRIMINAZIONE.md`); R01 e R02
  aggiornate al codice rifattorizzato (la perturbazione non si trovava più: lo strumento lo segnala come ERRORE,
  non come verde).
- Non eseguito: verifica letterale del DM (art. 5, 9, 12); CI del commit rev08 (sezione successiva);
  collaudo di Livello C.
- **CI rev08 (f87e696): verde su tutto.** 219/219 su ubuntu, windows, macos; eseguibili Windows e macOS con
  `AUTOTEST OK 0.1.0`. Dettaglio in `LAVORI/CI_EVIDENZE.md`. Audit giro 3 preparato su questo codice.
- **Audit giro 3 inviato** a ChatGPT (sforzo High) alle ~12:50 sul commit b5ea5d3 (codice f87e696 + evidenze CI).
  Pacchetto `LAVORI/AUDIT/giro3/` (codice.zip 1 426 069 byte, sha256 f9209d98…; CONTESTO.md sha256 964740ab…);
  impronte ricontrollate sui file effettivamente caricati (E3). Al prompt standard è aggiunta un'indicazione
  per la verifica della rimediazione (tabella §6, controllo dei canali, D-029, G2-08).

## Audit giro 3 (ChatGPT, commit b5ea5d3) — esito

- Verdetto 6/10, **non idoneo**, giro 4 necessario. 14 rilievi nuovi (4 Critici, 4 Alti, 4 Medi, 2 Bassi);
  G2-01 in **regressione**. Sintesi: `LAVORI/AUDIT/giro3/RISPOSTA_CHATGPT_SINTESI.md`.
- Arbitrato iniziale (E10): G3-01 e G3-05 **riprodotti dall'autore** con script indipendente. G3-01 è un errore
  dell'autore: D-029 è stata applicata al riepilogo ma non a `valida_integrita`, che è la regola usata dal
  ripristino — cioè proprio la forma di difetto (una regola, due implementazioni) che I10 doveva eliminare.
- Il revisore raccomanda una revisione architetturale delle invarianti prima delle correzioni puntuali.
  La scelta su D-029 (bloccare il cambio d'anno o marcare i mesi storici) spetta al committente.
- **Rimediazione del giro 3:** decisioni del committente D-030 (cambio d'anno rifiutato con mesi estranei;
  sostituisce D-029) e D-031 (ultimo file di un obbligatorio non eliminabile dopo l'avvio); decisioni tecniche
  D-032…D-034. Revisione architetturale come chiesto dal revisore: regole uniche in `dominio` chiamate da tutti i
  canali, `valida_integrita` estesa, controllo dei tipi nel ripristino, test di composizione (ogni stato
  raggiungibile valida e si ripristina identico). Contratto dei dati v3 (I12). Tabella in
  `LAVORI/AUDIT/giro3/RIMEDIAZIONE.md`. Suite: 231 test verdi su Linux; prove di discriminazione 92.
- Stessa forma cercata altrove (§4.2): intestazione «sincronizzata» senza file del collega (come G3-11); test UI
  che fissava «sincronizzata» (test che consolida il difetto, terza volta in questo progetto); accenti scritti come
  apostrofi nei messaggi dello scambio.
- **CI rev09 (7d3bcf1): verde su tutto.** 231/231 su ubuntu, windows, macos; eseguibili con `AUTOTEST OK 0.1.0`.
  Audit giro 4 preparato su questo codice.
- **Audit giro 4 inviato** a ChatGPT (sforzo Alto) alle ~14:15 sul commit 3c6bc7c (codice 7d3bcf1 + evidenze e
  modelli di audit). Pacchetto `LAVORI/AUDIT/giro4/` (codice.zip 1 457 581 byte, sha256 b5a59290…; CONTESTO.md
  b561678c…), impronte ricontrollate sui file caricati (E3). Due bozze precedenti del pacchetto spostate in
  `_quarantena_audit/` (non inviate): la prima aveva ancora «I1–I9» nel prompt, la seconda una dichiarazione
  imprecisa in CI_EVIDENZE. Nota piattaforma: ChatGPT conservava nel compositore la bozza del prompt del giro 3;
  rilevato contando le occorrenze prima dell'invio, compositore svuotato e prompt reincollato.

## Audit giro 4 (ChatGPT, commit 3c6bc7c) — esito

- Verdetto 6,5/10, **non idoneo**, giro 5 necessario. 9 rilievi (4 Critici, 4 Alti, 1 Medio). La centralizzazione
  è riconosciuta; manca l'**atomicità** (controllo e scrittura separati, server a 8 thread) e la rappresentazione
  delle dipendenze distribuite. Sintesi: `LAVORI/AUDIT/giro4/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 4:** scelta del committente D-035 (stati con revisione d'origine e storia dei
  proprietari; G4-07) e decisione tecnica D-036 (atomicità per operazione, istantanea del backup, scadenze
  derivate coerenti, esito `parziale`). Contratto dei dati v4. Test deterministici di concorrenza (un thread
  fermato fra controllo e scrittura) e 12 sequenze multiple riproducibili (anche 80 semi: verdi); capacità
  discriminante del generatore misurata (G4-07: 3 semi su 60). Tabella in `LAVORI/AUDIT/giro4/RIMEDIAZIONE.md`.
  Suite: 255 test verdi su Linux; prove di discriminazione 108/108.
- Trovati dall'autore: il generatore di sequenze non era riproducibile (ordinava per id casuali), corretto; una
  prova (G3-08-consenso) non discriminava più perché il nuovo controllo nel punto della chiamata (G4-09) maschera
  quello della rotta: riportata su un test in cui il controllo della rotta è l'unica difesa (ponte).
- **CI rev10 (04460e1): verde su tutto.** 255/255 su ubuntu, windows, macos; eseguibili con `AUTOTEST OK 0.1.0`
  (job macOS rilanciato: il primo tentativo era stato annullato in coda da GitHub senza partire). Audit giro 5
  preparato su questo codice.
- **Audit giro 5 inviato** a ChatGPT (sforzo Alto) alle ~19:10 sul commit a45a825 (codice 04460e1 + evidenze e
  modelli di audit). Pacchetto `LAVORI/AUDIT/giro5/` (codice.zip 1 475 578 byte, sha256 673c7f86…; CONTESTO.md
  9546576b…), impronte ricontrollate sui file caricati (E3). Una bozza precedente del pacchetto in
  `_quarantena_audit/` (citava ancora «contratto v3»), non inviata.

## Audit giro 5 (ChatGPT, commit a45a825) — esito

- Verdetto 5,5/10, **non idoneo**, giro 6 necessario. 7 rilievi (2 Critici, 3 Alti, 2 Medi). Tema: le singole
  operazioni sono atomiche, le **composizioni** no (esportazione, importazione, fusione), e i validatori dei canali
  non coincidevano ancora (UUID, storia dei proprietari, PDF senza pagine). Sintesi:
  `LAVORI/AUDIT/giro5/RISPOSTA_CHATGPT_SINTESI.md`. Il revisore ha eseguito 112 dei 255 test (Flask non installabile
  nel suo ambiente: limite suo, non rilievo).
- Arbitrato: E2 superato (90/90 impronte); ogni rilievo riprodotto dall'autore con un test scritto prima della
  correzione, rosso su a45a825 per la ragione attesa; G5-05 (dichiarato da analisi statica) riprodotto in modo
  deterministico.
- **Rimediazione del giro 5:** decisione tecnica D-037 (composizioni consolidate: esportazione e importazione in una
  transazione; barriera di consolidamento che confronta le violazioni prima e dopo; UUID di ogni record ricevuto;
  validatore unico della storia; stato con revisione 0 canonico; PDF senza pagine rifiutato; celle Word per identità;
  sospesi contati anche per giorni e stati; messaggi transitori che distinguono `parziale`). Contratto dei dati v5.
  Nessuna decisione del committente necessaria. Tabella in `LAVORI/AUDIT/giro5/RIMEDIAZIONE.md`.
- Trovati dall'autore (§4.2): nessun test sorvegliava il controllo della storia nello scambio; la barriera mascherava
  i controlli puntuali nelle prove (test resi specifici); due casi del test di ripristino non isolavano la causa
  (rifiutati per tre motivi insieme); due test con id non validi come dati di prova.
- Suite: 278 test verdi su Linux (23 nuovi: 22 in `tests/test_giro5.py`, 1 dell'interfaccia). Sequenze multiple con
  80 semi: verdi. Prove di discriminazione: 124/124 (16 nuove; 6 dei giri precedenti con ragione attesa aggiornata
  per effetto della barriera, una delle quali — G3-03-giorni — restava verde e ha richiesto un test più specifico).
  Esito in `LAVORI/DISCRIMINAZIONE.md`.
- Modelli di audit aggiornati al contratto dei dati v5.
- **CI rev11 (6c412d8): verde su tutto al primo tentativo.** 278/278 su ubuntu, windows, macos; eseguibili con
  `AUTOTEST OK 0.1.0`. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 6 preparato su questo codice.
- **Audit giro 6 inviato** a ChatGPT (sforzo Alto) alle ~20:00 sul commit 96190be (codice 6c412d8 + evidenze CI).
  Pacchetto `LAVORI/AUDIT/giro6/` (codice.zip 1 491 058 byte, sha256 d9665de5…; CONTESTO.md ea8866a9…).
  Conversazione https://chatgpt.com/c/6b0dc6cc-0ad0-83eb-89b8-09604384618f. Il compositore conservava di nuovo la
  bozza del prompt del giro 5: svuotato e prompt incollato, verificato (una sola occorrenza, «n. 6»).

## Audit giro 6 (ChatGPT, commit 96190be) — esito

- Verdetto 6,5/10 (giro 5: 5,5), **non ancora idoneo**, giro 7 necessario. 9 rilievi oggettivi (2 Critici, 2 Alti,
  3 Medi, 2 Bassi). Tema: atomicità della funzione ma non dell'operazione completa (pubblicazione del file di
  scambio, impostazioni), entità validate ma non le loro relazioni (pagine del testo estratto), messaggi più
  assertivi delle evidenze (Word «per intero», «riuscita» senza file del collega, «sì» per sotto soglia, nome del file
  sanificato). Sintesi: `LAVORI/AUDIT/giro6/RISPOSTA_CHATGPT_SINTESI.md`. Il revisore ha eseguito 217 test passati su
  248 raccolti (dipendenze non installabili nel suo ambiente).
- Arbitrato: E2 superato (93/93); ogni rilievo riprodotto con un test rosso sul codice di 96190be.
- **Rimediazione del giro 6:** decisione tecnica D-038; contratto dei dati v6. Nessuna decisione del committente
  necessaria. Tabella in `LAVORI/AUDIT/giro6/RIMEDIAZIONE.md`. Schermate rigenerate.
- Trovati dall'autore (§4.2): relazione checklist-documenti non verificata nel ripristino; un test dell'interfaccia
  che fissava il nome sanificato (quarta volta che un test consolida un difetto); nota utile della verifica delle
  citazioni persa con la nuova regola, ripristinata; testo ripetuto nella schermata della Condivisione.
- Verifica letterale del DM (voce aperta dai giri precedenti): art. 13 c. 3 per colloquio e test finale confermato
  da due fonti indipendenti dal revisore (USR Campania, nota 18989 del 27/04/2023; Orizzonte Scuola) e dal
  revisore del giro 6 sul PDF dell'USR Lazio (c. 2 trasmissione del portfolio, cc. 1–3 colloquio e test). Il modello
  cita «art. 13 c. 2-3»: coerente. Voce chiusa.
- Suite: 301 test verdi su Linux (23 nuovi). Prove di discriminazione: 142/142 (18 nuove, tutte discriminanti al primo
  tentativo). Esito in `LAVORI/DISCRIMINAZIONE.md`. Modelli di audit aggiornati al contratto v6.
- **CI rev12 (5e2ef0b): verde su tutto al primo tentativo.** 301/301 su ubuntu, windows, macos; eseguibili con
  `AUTOTEST OK 0.1.0`. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 7 preparato su questo codice.
- **Audit giro 7 inviato** a ChatGPT (sforzo Alto) alle ~21:05 sul commit beec6d5 (codice 5e2ef0b + evidenze CI).
  Pacchetto `LAVORI/AUDIT/giro7/` (codice.zip 1 711 580 byte, sha256 20b63def…; CONTESTO.md c6591e69…).
  Conversazione https://chatgpt.com/c/6b0dd524-60fc-83eb-b3fd-5dd2c1cc2e71. Prompt verificato nel compositore
  (una sola occorrenza, «n. 7», contratto v6) e allegati presenti prima dell'invio.

## Audit giro 7 (ChatGPT, commit beec6d5) — esito

- Verdetto 7,5/10 (giro 6: 6,5), **non idoneo**, giro 8 necessario. 5 rilievi oggettivi (2 Critici, 1 Alto,
  2 Medi). Tema: controlli formalmente corretti che danno esito positivo senza che la proprietà sia vera (citazione
  vuota dopo la normalizzazione «trovata»; PDF illeggibile «incluso per intero»), chiave API nel testo di un'eccezione
  scritto nel registro, troncamento silenzioso nell'Excel, tipi JSON inattesi. Sintesi:
  `LAVORI/AUDIT/giro7/RISPOSTA_CHATGPT_SINTESI.md`. Il revisore ha eseguito 156 test (9 file, tutti verdi).
- Arbitrato: E2 superato (96/96); ogni rilievo riprodotto con un test rosso sul codice di beec6d5 (G7-03 fino al
  registro).
- **Rimediazione del giro 7:** decisione tecnica D-039 (con una scelta consapevole: il registro non contiene più il
  testo delle eccezioni); contratto dei dati v7. Nessuna decisione del committente necessaria. Tabella in
  `LAVORI/AUDIT/giro7/RIMEDIAZIONE.md`. Schermate rigenerate.
- Trovati dall'autore (§4.2): un test che prova **tutti** gli ingressi dell'API con tipi JSON inattesi ha trovato
  sette altri errori imprevisti, tutti corretti; punti aperti dallo scambio con tipi inattesi (regola unica
  `valida_punto`); copertura «formato senza estrazione» per un PDF illeggibile; codice morto in `app.js`.
- Suite: 363 test verdi su Linux. Prove di discriminazione: 164/164 (22 nuove; 3 riformulate prima del giro completo
  perché due difese si coprivano a vicenda). Esito in `LAVORI/DISCRIMINAZIONE.md`. Modelli di audit al contratto v7.
- **CI rev13 (6c66ce8): verde su tutto al primo tentativo.** 363/363 su ubuntu, windows, macos; eseguibili con
  `AUTOTEST OK 0.1.0`. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 8 preparato su questo codice.
- **Audit giro 8 inviato** a ChatGPT (sforzo Alto) alle ~22:05 sul commit 9a46942 (codice 6c66ce8 + evidenze CI).
  Pacchetto `LAVORI/AUDIT/giro8/` (codice.zip 1 730 503 byte, sha256 f6106ca0…; CONTESTO.md d310d047…).
  Conversazione https://chatgpt.com/c/6b0de3d0-d4b4-83ed-a772-2b6e850754fa. Prompt verificato nel compositore
  (una sola occorrenza, «n. 8», contratto v7) e allegati presenti prima dell'invio.

## Audit giro 8 (ChatGPT, commit 9a46942) — esito

- Verdetto 7,5/10 (come il giro 7), **non ancora idoneo**, giro 9 necessario. 9 rilievi oggettivi (1 Critico, 2 Alti,
  4 Medi, 2 Bassi). Tema: la stessa proprietà implementata in più punti e corretta in uno solo (copertura del Word,
  validazione delle date, testo nelle esportazioni); test che sorvegliano un sintomo (niente 500) invece della
  proprietà. Sintesi: `LAVORI/AUDIT/giro8/RISPOSTA_CHATGPT_SINTESI.md`. Il revisore ha eseguito 284 test passati.
- Arbitrato: E2 superato (99/99); otto rilievi riprodotti con un test rosso sul codice di 9a46942; G8-08 (comma del
  DM nel registro delle decisioni) non verificato personalmente, corretto in una forma vera in ogni caso.
- **Rimediazione del giro 8:** decisione tecnica D-040; contratto dei dati v8. Nessuna decisione del committente
  necessaria. Tabella in `LAVORI/AUDIT/giro8/RIMEDIAZIONE.md`. Schermate rigenerate.
- Lezione registrata: per la quinta volta un test (questa volta scritto al giro 7 come «protettivo») fissava un
  difetto. Il revisore ha ragione: il verde della suite non equivale al contratto; i test nuovi controllano la
  proprietà su tutti i canali (una sola descrizione del Word; l'archivio valido dopo il test dei tipi).
- Suite: 403 test verdi su Linux. Prove di discriminazione: 177/177 (13 nuove). Modelli di audit al contratto v8.
- **CI rev14 (2c57023): verde su tutto.** 403/403 su ubuntu, windows, macos (macOS rilanciato: il primo tentativo era
  stato annullato in coda senza partire); eseguibili con `AUTOTEST OK 0.1.0`. Audit giro 9 preparato su questo codice.
- **Audit giro 9 inviato** a ChatGPT (sforzo Alto) alle ~23:20 sul commit dec1457 (codice 2c57023 + evidenze CI).
  Pacchetto `LAVORI/AUDIT/giro9/` (codice.zip 1 743 676 byte, sha256 4d5d150c…; CONTESTO.md 8746d683…).
  Conversazione https://chatgpt.com/c/6b0df656-02b4-83eb-97be-6b741081ebe7. Prompt verificato nel compositore
  (una sola occorrenza, «n. 9», contratto v8) e allegati presenti prima dell'invio.

## Audit giro 9 (ChatGPT, commit dec1457) — esito

- Verdetto 7,5/10 (come il giro 8), **non ancora idoneo**, giro 10 necessario. 10 rilievi oggettivi (0 Critici,
  3 Alti, 5 Medi, 2 Bassi). Tema: i test dei tipi mandavano un campo alla volta e si fermavano alla prima validazione,
  quindi non raggiungevano quella del campo; contrassegni interpretati per «verità» ("false" eliminava un compito);
  due documenti con lo stesso file interno ammessi dal ripristino. Sintesi:
  `LAVORI/AUDIT/giro9/RISPOSTA_CHATGPT_SINTESI.md`.
- Arbitrato: E2 superato (102/102); ogni rilievo di codice riprodotto con un test rosso sul codice di dec1457
  (26 falliti, 8 protettivi passati: `LAVORI/AUDIT/giro9/ROSSO_SU_dec1457.txt`); G9-10 verificato sulla fonte già
  registrata nel modello, non sul testo del decreto.
- **Rimediazione del giro 9:** decisione tecnica D-041 (regole uniche `valida_testo`, `valida_flag`,
  `valida_codice_modello`, `valida_ordine`, `valida_file_interno`, `nome_file_valido`; data in formato esatto;
  surrogati e non-caratteri esclusi); contratto dei dati v9. Nessuna decisione del committente necessaria. Tabella in
  `LAVORI/AUDIT/giro9/RIMEDIAZIONE.md`.
- Trovati dall'autore (§4.2): i surrogati isolati davano un errore imprevisto su ogni rotta di testo e nella lettura
  di un file di scambio alterato; codice del modello e ordine dei compiti dallo scambio non validati; nomi di file con
  «..» non caricabili; spazi ai bordi accettati dal ripristino; possibile sovrascrittura in quarantena.
- Test a matrice Entità × Campo × Canale × Tipo non valido: 446 casi API (400 e archivio invariato), 115 di scambio
  (rifiuto e archivio invariato, ogni caso su una copia nuova), 35 di ripristino (rifiuto e archivio vuoto).
- Suite: 437 test verdi su Linux. Prove di discriminazione: 206 (29 nuove; 8 dei giri precedenti riposizionate sulle
  regole uniche), esito in `LAVORI/DISCRIMINAZIONE.md`. Modelli di audit al contratto v9.
- Non eseguito: verifica personale sul testo del DM 226/2022 dell'art. 5 (G8-08) e dell'art. 14 c. 6 (G9-10);
  collaudo di livello C (righe C1 e H15 corrette) a carico del committente.
- **CI rev15 (c5fe807): verde su tutto al primo tentativo.** 437/437 su ubuntu, windows, macos; eseguibili con
  `AUTOTEST OK 0.1.0`. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 10 preparato su questo codice.
- **Audit giro 10 inviato** a ChatGPT (sforzo Alto) alle ~00:35 del 01/12 sul commit 72a0188 (codice c5fe807 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro10/` (codice.zip 1 661 947 byte, sha256 0ad995bd…; CONTESTO.md 314f9627…).
  Conversazione https://chatgpt.com/c/6b0e06cd-395c-83ed-9c99-861eb9efa9a9. Prompt verificato nel compositore
  (una sola occorrenza, «n. 10», contratto v9) e allegati presenti prima dell'invio.

## Audit giro 10 (ChatGPT, commit 72a0188) — esito

- Verdetto 7,0/10 (giro 9: 7,5), **non ancora idoneo**, giro 11 necessario. 8 rilievi oggettivi (0 Critici, 5 Alti,
  2 Medi, 1 Basso). Tema: validazione profonda sui campi di primo livello ma non dentro le strutture (JSON delle
  proposte, risposte dei servizi, revisioni e istanti nel ripristino); importazione di una risposta AI non atomica;
  ingressi dell'assistente fuori dalle regole uniche; condizione dei termini di Gemini nel SEE non dichiarata.
  Sintesi: `LAVORI/AUDIT/giro10/RISPOSTA_CHATGPT_SINTESI.md`. Il revisore non ha potuto eseguire la suite completa
  (dipendenze non installabili): limite dichiarato.
- Arbitrato: E2 superato (105/105); ogni rilievo di codice riprodotto con un test rosso sul codice di 72a0188
  (`LAVORI/AUDIT/giro10/ROSSO_SU_72a0188.txt`); G10-06 verificato sulle versioni archiviate dei termini di Gemini API.
- **Rimediazione del giro 10:** decisione tecnica D-042; contratto dei dati v10. Tabella in
  `LAVORI/AUDIT/giro10/RIMEDIAZIONE.md`. Trovati dall'autore (§4.2): cartelle, file e motivazione della condivisione
  convertiti con `str()`; indirizzo di Ollama; campi estranei nelle risposte del modello; una fixture di test con un
  istante senza fuso.
- **Da sottoporre al committente (non bloccante per la correzione):** lettura dei termini di Gemini API per questo
  programma, ed eventuale scelta di togliere Gemini dai servizi proposti.
- Suite: 539 test verdi su Linux. Prove di discriminazione: 229 (23 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.
  Modelli di audit al contratto v10.
- **CI rev16 (c683050): verde su tutto al primo tentativo.** 539/539 su ubuntu, windows, macos; eseguibili con
  `AUTOTEST OK 0.1.0`. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 11 preparato su questo codice.
- **Audit giro 11 inviato** a ChatGPT (sforzo Alto) alle ~01:35 del 01/12 sul commit e83585a (codice c683050 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro11/` (codice.zip 1 682 723 byte, sha256 5baeac11…; CONTESTO.md 259963a0…).
  Conversazione https://chatgpt.com/c/6b0e15b9-5448-83eb-8f6a-d2abbc53626b. Prompt verificato nel compositore
  (una sola occorrenza, «n. 11», contratto v10) e allegati presenti prima dell'invio.

## Audit giro 11 (ChatGPT, commit e83585a) — esito

- Verdetto 8,5/10 (giro 10: 7,0), **non ancora idoneo**, giro 12 necessario. 5 rilievi oggettivi (0 Critici,
  2 Alti, 2 Medi, 1 Basso). Tema: chiusura dell'archivio nelle operazioni composte dell'assistente e struttura delle
  proposte per tipo. Sintesi: `LAVORI/AUDIT/giro11/RISPOSTA_CHATGPT_SINTESI.md`.
- Arbitrato: E2 superato (110/110); ogni rilievo riprodotto con un test rosso
  (`LAVORI/AUDIT/giro11/ROSSO_SU_2d5fbbd.txt`).
- **Rimediazione del giro 11:** decisione tecnica D-043; contratto dei dati v11. Tabella in
  `LAVORI/AUDIT/giro11/RIMEDIAZIONE.md`. Trovati dall'autore (§4.2): anni sotto il 1000 nel calendario; otto test
  che passavano a `crea` una forma di contenuto mai prodotta dal programma.
- Test di composizione nuovo: dopo importazioni, approvazioni, rifiuto e coordinatore l'archivio è valido e il backup
  si ripristina identico.
- Suite: 555 test verdi su Linux. Prove di discriminazione: 240 (11 nuove). Modelli di audit al contratto v11.
- **CI rev17 (650e938): verde su tutto al primo tentativo.** 555/555 su ubuntu, windows, macos; eseguibili con
  `AUTOTEST OK 0.1.0`. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 12 preparato su questo codice.
- **Audit giro 12 inviato** a ChatGPT (sforzo Alto) alle ~02:35 del 01/12 sul commit 278b060 (codice 650e938 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro12/` (codice.zip 1 696 336 byte, sha256 81f7d599…; CONTESTO.md e59b6e5c…).
  Conversazione https://chatgpt.com/c/6b0e23d9-b954-83eb-9b98-8b10a66590cd. Prompt verificato nel compositore
  (una sola occorrenza, «n. 12», contratto v11) e allegati presenti prima dell'invio.

## Audit giro 12 (ChatGPT, commit 278b060) — esito

- Verdetto 8,7/10 (giro 11: 8,5), **non ancora idoneo** (idoneo al collaudo controllato secondo il revisore). 4 rilievi
  oggettivi (0 Critici, 1 Alto, 2 Medi, 1 Basso): verifica delle citazioni presentata come attuale dopo
  l'eliminazione del documento; numero troppo grande; natura della scadenza per «verità»; date con anni sotto il 1000
  nell'interfaccia. Sintesi: `LAVORI/AUDIT/giro12/RISPOSTA_CHATGPT_SINTESI.md`.
- Arbitrato: E2 superato (114/114); ogni rilievo riprodotto con un test rosso
  (`LAVORI/AUDIT/giro12/ROSSO_SU_b90d4bf.txt`), G12-04 nel browser.
- **Rimediazione del giro 12:** decisione tecnica D-044; contratto dei dati v12. Tabella in
  `LAVORI/AUDIT/giro12/RIMEDIAZIONE.md`.
- Suite: 584 test verdi su Linux. Prove di discriminazione: 248 (8 nuove). Modelli di audit al contratto v12.
- **CI rev18 (2e98314): verde su tutto al primo tentativo.** 584/584 su ubuntu, windows, macos; eseguibili con
  `AUTOTEST OK 0.1.0`. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 13 preparato su questo codice.
- **Audit giro 13 inviato** a ChatGPT (sforzo Alto) alle ~03:25 del 01/12 sul commit 9e94cb6 (codice 2e98314 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro13/` (codice.zip 1 705 052 byte, sha256 4b291302…; CONTESTO.md ccb8210e…).
  Conversazione https://chatgpt.com/c/6b0e2fe1-5484-83ed-8003-e7c4c05920f3. Prompt verificato nel compositore
  (una sola occorrenza, «n. 13», contratto v12) e allegati presenti prima dell'invio.

## Audit giro 13 (ChatGPT, commit 9e94cb6) — esito

- Verdetto 8,0/10 (giro 12: 8,7), **non ancora idoneo**. 5 rilievi oggettivi (1 Critico, 1 Alto, 2 Medi, 1 Basso).
  Il Critico (G13-01) nasce da una scelta dell'autore al giro 7: la verifica delle citazioni ignorava i trattini, e
  «1-2 dicembre» diventava «12 dicembre», approvabile come data del documento. Sintesi:
  `LAVORI/AUDIT/giro13/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 13:** decisione tecnica D-045 (corregge D-039 (a)); contratto dei dati v13. Tabella in
  `LAVORI/AUDIT/giro13/RIMEDIAZIONE.md`. Test rossi in `LAVORI/AUDIT/giro13/ROSSO_SU_b7bf0e7.txt`.
- Suite: 613 test verdi su Linux. Prove di discriminazione: 256 (10 nuove, 2 ritirate perché la forma che
  sorvegliavano non esiste più). Modelli di audit al contratto v13.
- **CI rev19 (81d0b6b): verde su tutto al primo tentativo.** 613/613 su ubuntu, windows, macos; eseguibili con
  `AUTOTEST OK 0.1.0`. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 14 preparato su questo codice.
- **Audit giro 14 inviato** a ChatGPT (sforzo Alto) alle ~04:35 del 01/12 sul commit 8cb6999 (codice 81d0b6b +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro14/` (codice.zip 1 717 050 byte, sha256 1c12a4d6…; CONTESTO.md dd339d2d…).
  Conversazione https://chatgpt.com/c/6b0e3fd4-14bc-83eb-a580-0878ffb09f8d. Prompt verificato nel compositore
  (una sola occorrenza, «n. 14», contratto v13) e allegati presenti prima dell'invio.

## Audit giro 14 (ChatGPT, commit 8cb6999) — esito

- Verdetto 7,0/10 (giro 13: 8,0), **non ancora idoneo**. 3 rilievi oggettivi (1 Critico, 2 Alti): la verifica delle
  citazioni restava «per sottostringa» («2 dicembre» dentro «12 dicembre») e NFKC rendeva «²0» uguale a «20»; gli
  incrementi delle revisioni potevano superare il massimo che la lettura impone; stessa forma per l'ordine dei
  compiti. Sintesi: `LAVORI/AUDIT/giro14/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 14:** decisione tecnica D-046 (corregge in parte D-045 (a): equivalenze di compatibilità
  solo tipografiche, invece della NFC pura proposta dal revisore, per non perdere le legature dei PDF); contratto dei
  dati v14. Tabella in `LAVORI/AUDIT/giro14/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro14/ROSSO_SU_be3fa84.txt`. Trovato dall'autore (§4.2): la stessa forma in `data_nella_citazione`.
- Suite: 667 test verdi su Linux. Prove di discriminazione: 278 (22 nuove, 2 riposizionate). Modelli di audit al
  contratto v14.
- **CI rev20 (3068759): verde su tutto al primo tentativo.** 667/667 su ubuntu, windows, macos; eseguibili con
  `AUTOTEST OK 0.1.0`. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 15 preparato su questo codice.
- **Audit giro 15 inviato** a ChatGPT (sforzo Alto) alle ~05:35 del 01/12 sul commit 602f027 (codice 3068759 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro15/` (codice.zip 1 731 128 byte, sha256 0ef9d369…; CONTESTO.md 3f23995e…).
  Conversazione https://chatgpt.com/c/6b0e4deb-d260-83eb-8295-02b5a79242e9. Prompt verificato nel compositore
  (una sola occorrenza, «n. 15», contratto v14) e allegati presenti prima dell'invio.

## Audit giro 15 (ChatGPT, commit 602f027) — esito

- Verdetto 7,5/10 (giro 14: 7,0), **non ancora idoneo**. 2 rilievi oggettivi (1 Critico, 1 Alto): confini della
  citazione ancora per elenco («1 / 2 dicembre», «1⁄2»); pubblicazione attraverso un collegamento simbolico sul file
  del collega. G14-02 e G14-03 risolti secondo il revisore. Sintesi: `LAVORI/AUDIT/giro15/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 15:** decisione tecnica D-047 (la regola dei confini diventa un'invariante: caratteri
  neutri contro connettori); contratto dei dati v15. Tabella in `LAVORI/AUDIT/giro15/RIMEDIAZIONE.md`. Test rossi
  in `LAVORI/AUDIT/giro15/ROSSO_SU_13facb0.txt`. Trovati dall'autore (§4.2): altri connettori, simboli attaccati
  («12%», «€12»), il file temporaneo dello scambio.
- Suite: 802 test verdi su Linux. Prove di discriminazione: 287 (9 nuove, 2 riposizionate). Modelli di audit al
  contratto v15.
- **CI rev21 (dca7818): verde su tutto al primo tentativo.** 802/802 su ubuntu, windows, macos (nessun test
  saltato: i collegamenti simbolici si creano anche su windows-latest); eseguibili con `AUTOTEST OK 0.1.0`.
  Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 16 preparato su questo codice.
- **Audit giro 16 inviato** a ChatGPT (sforzo Alto) alle ~06:20 del 01/12 sul commit 13a96b9 (codice dca7818 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro16/` (codice.zip 1 744 277 byte, sha256 55f96a20…; CONTESTO.md 02cc71d3…).
  Conversazione https://chatgpt.com/c/6b0e5898-6108-83ed-91e9-aaa8b4850735. Prompt verificato nel compositore
  (una sola occorrenza, «n. 16», contratto v15) e allegati presenti prima dell'invio.

## Audit giro 16 (ChatGPT, commit 13a96b9) — esito

- Verdetto 7,0/10 (giro 15: 7,5), **non ancora idoneo**. 2 rilievi Critici: testo dei Word con buchi (controllo di
  contenuto dentro un paragrafo omesso: «2[1] dicembre» → «2 dicembre») e connettori numerici di due caratteri
  («1 -- 2»). G15-02 risolto secondo il revisore. Sintesi: `LAVORI/AUDIT/giro16/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 16:** decisione tecnica D-048 (testo letto per esclusione con controllo di completezza;
  sequenze di connettori); contratto dei dati v16; nuovo limite dichiarato nel contesto d'audit (fedeltà
  dell'estrazione dei PDF). Tabella in `LAVORI/AUDIT/giro16/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro16/ROSSO_SU_2ace224.txt`.
- Suite: 980 test verdi su Linux. Prove di discriminazione: 294 (7 nuove, 7 riposizionate). Modelli di audit al
  contratto v16.
- **CI rev22 (51ace55): verde su tutto al primo tentativo.** 980/980 su ubuntu, windows, macos (nessun test
  saltato); eseguibili con `AUTOTEST OK 0.1.0`. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 17 preparato su
  questo codice.
- **Audit giro 17 inviato** a ChatGPT (sforzo Alto) alle ~07:05 del 01/12 sul commit 3dceff1 (codice 51ace55 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro17/` (codice.zip 1 755 585 byte, sha256 e692d257…; CONTESTO.md 2906dfb3…).
  Conversazione https://chatgpt.com/c/6b0e62c9-88e8-83eb-879d-71aa8f3c2a10. Prompt verificato nel compositore
  (una sola occorrenza, «n. 17», contratto v16) e allegati presenti prima dell'invio.

## Audit giro 17 (ChatGPT, commit 3dceff1) — esito

- Verdetto 7,0/10 (giro 16: 7,0), **non ancora idoneo**. 3 rilievi Critici, tutti nell'estrazione dei Word: casella
  di testo cancellata con le revisioni letta come corrente; simbolo `w:sym` omesso («2[simbolo] dicembre» → «2
  dicembre»); intestazione della prima pagina non attiva letta come contenuto. G16-02 risolto. Il revisore propone
  un'alternativa di contratto che spetta al committente. Sintesi: `LAVORI/AUDIT/giro17/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 17:** decisione tecnica D-049 (tre proprietà dell'estrazione sorvegliate separatamente:
  esclusioni con regola unica, segnaposto invece di omissioni, controllo nei due sensi; solo intestazioni attive);
  contratto dei dati v17. Tabella in `LAVORI/AUDIT/giro17/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro17/ROSSO_SU_a4310a6.txt`.
- Suite: 1003 test verdi su Linux. Prove di discriminazione: 306 (12 nuove, 9 riposizionate). Modelli di audit al
  contratto v17.
- **STOP (§5.2) prima del giro 18:** quesito al committente sull'alternativa di contratto del revisore (testo
  estratto mai sufficiente da solo per la natura «documento»). Cinque giri consecutivi (13–17) hanno trovato rilievi
  Critici nella stessa catena estrazione → citazione → natura «documento».
- **CI rev23 (4091647): verde su tutto al primo tentativo.** 1003/1003 su ubuntu, windows, macos (nessun test
  saltato); eseguibili con `AUTOTEST OK 0.1.0`. Evidenze in `LAVORI/CI_EVIDENZE.md`. Giro 18 non ancora preparato:
  in attesa della decisione del committente (STOP §5.2).
- **Decisione del committente (D-050):** si tiene il contratto e si continuano gli audit per altri 4 giri (18–21);
  senza convergenza al giro 21, si passa all'alternativa del revisore (testo estratto mai sufficiente da solo).
- **Audit giro 18 inviato** (primo dei 4 giri di D-050) a ChatGPT (sforzo Alto) alle ~08:20 del 01/12 sul commit
  eebc209 (codice 4091647 + evidenze CI e D-050). Pacchetto `LAVORI/AUDIT/giro18/` (codice.zip 1 768 728 byte,
  sha256 7de3378e…; CONTESTO.md 5f2cb0e2…). Conversazione https://chatgpt.com/c/6b0e7368-66fc-83eb-9b4a-03a42e151b90.
  Prompt verificato nel compositore (una sola occorrenza, «n. 18», contratto v17) e allegati presenti prima dell'invio.

## Audit giro 18 (ChatGPT, commit eebc209) — esito (giro 1 di 4 secondo D-050)

- Verdetto 8,0/10 (giro 17: 7,0), **non ancora idoneo**. 2 rilievi Critici nell'estrazione dei Word: blocco
  importato `w:altChunk` omesso senza avviso; alternative `mc:Choice` multiple concatenate. Nessun nuovo rilievo
  critico negli altri sottosistemi secondo il revisore. Sintesi: `LAVORI/AUDIT/giro18/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 18:** decisione tecnica D-051 (blocchi classificati come i paragrafi, selezione unica
  delle alternative); contratto dei dati v18. Tabella in `LAVORI/AUDIT/giro18/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro18/ROSSO_SU_2db1e16.txt`.
- Suite: 1013 test verdi su Linux. Prove di discriminazione: 314 (8 nuove). Modelli di audit al contratto v18.
- **CI rev24 (f5a6630): verde su tutto al primo tentativo.** 1013/1013 su ubuntu, windows, macos (nessun test
  saltato); eseguibili con `AUTOTEST OK 0.1.0`. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 19 preparato su
  questo codice.
- **Audit giro 19 inviato** (secondo dei 4 giri di D-050) a ChatGPT (sforzo Alto) alle ~09:00 del 01/12 sul commit
  6ff9141 (codice f5a6630 + evidenze CI). Pacchetto `LAVORI/AUDIT/giro19/` (codice.zip 1 778 253 byte, sha256
  5fecf6d1…; CONTESTO.md 53ab58ca…). Conversazione https://chatgpt.com/c/6b0e7dd0-9184-83eb-8372-c5368702725f.
  Prompt verificato nel compositore (una sola occorrenza, «n. 19», contratto v18) e allegati presenti prima dell'invio.
- **Giro 19, primo invio bloccato dalla piattaforma:** la conversazione 6b0e7dd0-9184-83eb-8372-c5368702725f si è
  interrotta con «Impossibile mostrare questi contenuti — segnalato come possibile rischio per la sicurezza
  informatica» (filtro di ChatGPT, nessun esito d'audit). Non ho seguito l'offerta di un servizio diverso mostrata
  nella pagina. **Secondo invio** dello stesso pacchetto, identico, alle ~09:20 in una nuova conversazione:
  https://chatgpt.com/c/6b0e82c1-17f4-83ed-9d86-a3c39231c738.

## Audit giro 19 (ChatGPT, commit 6ff9141) — esito (giro 2 di 4 secondo D-050)

- Primo invio bloccato dal filtro di ChatGPT; il secondo, identico, ha dato l'esito. Verdetto 8/10, **non ancora
  idoneo**. 2 rilievi Critici nell'estrazione dei Word: apice, pedice e testo nascosto appiattiti in testo
  ordinario («2⁰» → «20»); righe di tabella cancellate con le revisioni lette come correnti. Sintesi:
  `LAVORI/AUDIT/giro19/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 19:** decisione tecnica D-052 (proprietà effettive dei run; cancellazioni come proprietà
  nella regola unica delle esclusioni); contratto dei dati v19; limite dichiarato sugli stili di tabella. Tabella in
  `LAVORI/AUDIT/giro19/RIMEDIAZIONE.md`. Test rossi in `LAVORI/AUDIT/giro19/ROSSO_SU_19f1298.txt`.
- Suite: 1029 test verdi su Linux. Prove di discriminazione: 325 (11 nuove, 4 riposizionate). Modelli di audit al
  contratto v19.
- **CI rev25 (f650bf1): verde su tutto al primo tentativo.** 1029/1029 su ubuntu, windows, macos (nessun test
  saltato); eseguibili con `AUTOTEST OK 0.1.0`. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 20 preparato su
  questo codice.
- **Audit giro 20 inviato** (terzo dei 4 giri di D-050) a ChatGPT (sforzo Alto) alle ~10:00 del 01/12 sul commit
  0e5a772 (codice f650bf1 + evidenze CI). Pacchetto `LAVORI/AUDIT/giro20/` (codice.zip 1 789 843 byte, sha256
  a34090bb…; CONTESTO.md 7ecaad5e…). Conversazione https://chatgpt.com/c/6b0e8ceb-8f54-83ed-a0bc-38a62194bf23.
  Prompt verificato nel compositore (una sola occorrenza, «n. 20», contratto v19) e allegati presenti prima dell'invio.

## Audit giro 20 (ChatGPT, commit 0e5a772) — esito (giro 3 di 4 secondo D-050)

- Verdetto 8/10, **non ancora idoneo**. 1 rilievo Critico (una frase interamente barrata, con gli spazi dentro i
  due segnaposto, restava citabile) e 1 Medio (risposte dei servizi con elementi malformati accettate in parte).
  Sintesi: `LAVORI/AUDIT/giro20/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 20:** decisione tecnica D-053 (segmenti alterati fra segni distinti e mai citabili;
  `_unisci_testi` senza elementi saltati); contratto dei dati v20. Tabella in `LAVORI/AUDIT/giro20/RIMEDIAZIONE.md`.
  Test rossi in `LAVORI/AUDIT/giro20/ROSSO_SU_223b627.txt`.
- Suite: 1048 test verdi su Linux. Prove di discriminazione: 334 (9 nuove, 4 riposizionate). Modelli di audit al
  contratto v20.
- **CI rev26 (3c9cc53): verde su tutto al primo tentativo.** 1048/1048 su ubuntu, windows, macos (nessun test
  saltato); eseguibili con `AUTOTEST OK 0.1.0`. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 21 (l'ultimo di
  D-050) preparato su questo codice.
- **Audit giro 21 inviato** (quarto e ultimo dei giri di D-050) a ChatGPT (sforzo Alto) alle ~10:50 del 01/12 sul
  commit 493a1d5 (codice 3c9cc53 + evidenze CI). Pacchetto `LAVORI/AUDIT/giro21/` (codice.zip 1 799 003 byte, sha256
  929e7396…; CONTESTO.md 873cce43…). Conversazione https://chatgpt.com/c/6b0e9838-18ec-83ed-a939-6e9ceb4c800b.
  Prompt verificato nel compositore (una sola occorrenza, «n. 21», contratto v20) e allegati presenti prima dell'invio.

## Audit giro 21 (ChatGPT, commit 493a1d5) — esito (giro 4 di 4 secondo D-050) e passaggio a D-054

- Verdetto 8/10, **non idoneo**. 1 rilievo Critico (un carattere U+FFFB scritto nel documento chiudeva il segmento
  alterato: il resto della frase barrata tornava citabile, fino alla natura «documento») e 3 Medi (avvisi
  dell'estrazione persi alla rilettura e nel backup; testo di soli segni contato come testo; anno a due cifre
  ambiguo). Sintesi: `LAVORI/AUDIT/giro21/RISPOSTA_CHATGPT_SINTESI.md`.
- **Nessuna convergenza al quarto giro: si applica l'alternativa 1 decisa dal committente con D-050 → D-054.** La
  data proposta dall'assistente si registra sempre come «inserita da te» (natura «utente»); il testo estratto non
  basta mai da solo; la citazione resta nella fonte come riferimento da controllare sull'originale. La casella di
  conferma della data è tolta dall'interfaccia.
- **Rimediazione del giro 21:** i quattro rilievi sono comunque corretti (segni del documento neutralizzati in
  ingresso; avvisi conservati con il documento, schema 3 con migrazione; `testo_leggibile`; anno solo a quattro
  cifre). Contratto dei dati v21 (I11 riscritto). Tabella in `LAVORI/AUDIT/giro21/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro21/ROSSO_SU_a3d11e8.txt`.
- Suite: 1078 test verdi su Linux. Prove di discriminazione: 343 (10 nuove, 1 ritirata — G2-06, resa obsoleta da
  D-054 —, 3 riposizionate). Modelli di audit al contratto v21.
- **CI rev27 (fb3c64a): verde su tutto al primo tentativo.** 1078/1078 su ubuntu, windows, macos (nessun test
  saltato); eseguibili con `AUTOTEST OK 0.1.0`. Evidenze in `LAVORI/CI_EVIDENZE.md`.
- **Lettura adottata dopo D-050:** D-050 regolava il contratto dei giri 18–21, non il criterio di arresto della
  richiesta iniziale (zero Critici e zero Alti). Dopo il passaggio a D-054 proseguo quindi con un audit di verifica
  (giro 22) sullo stesso metodo, solo ChatGPT. Se il committente intende diversamente, il giro 22 si può ignorare
  senza conseguenze sul codice.
- **Audit giro 22 inviato** (verifica dopo D-054) a ChatGPT (sforzo Alto) alle ~11:00 del 01/12 sul commit 85da033
  (codice fb3c64a + evidenze CI). Pacchetto `LAVORI/AUDIT/giro22/` (codice.zip 1 812 244 byte, sha256 2ac16d83…;
  CONTESTO.md 53477b6f…). Conversazione https://chatgpt.com/c/6b0ea57f-ab58-83ed-9c56-8a523e78723c. Prompt
  verificato nel compositore (una sola occorrenza, «n. 22», contratto v21) e allegati presenti prima dell'invio.

## Audit giro 22 (ChatGPT, commit 85da033) — esito (verifica dopo D-054)

- Verdetto 7/10, **non idoneo**. 1 rilievo Critico (un nome con un carattere non ammesso nell'estensione, «.téxt»,
  era accettato come testo ma lasciava un archivio non valido e un backup non ripristinabile), 1 Alto (D-054
  applicata solo alle proposte: creando o modificando un compito si poteva ancora assegnare la natura «documento»),
  2 Medi (motivo del blocco di Gemini nel messaggio d'errore senza filtro; test delle fonti normative solo
  sintattico, non ostativo per il revisore). Il revisore non raccomanda di riaprire D-054. Sintesi:
  `LAVORI/AUDIT/giro22/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 22:** decisione tecnica D-055 (nature riservate per ogni canale; regola unica
  dell'estensione; codici di blocco in forma chiusa; matrice dei riferimenti normativi nei test); contratto dei dati
  v22; nuovo limite dichiarato sullo scambio. Tabella in `LAVORI/AUDIT/giro22/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro22/ROSSO_SU_9129961.txt`.
- Suite: 1112 test verdi su Linux. Prove di discriminazione: 353 (10 nuove). Modelli di audit al contratto v22.
- **CI rev28 (6d81526): verde su tutto al primo tentativo.** 1112/1112 su ubuntu, windows, macos (nessun test
  saltato); eseguibili con `AUTOTEST OK 0.1.0`. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 23 (verifica)
  preparato su questo codice.
- **Audit giro 23 inviato** (verifica) a ChatGPT (sforzo Alto) alle ~11:45 del 01/12 sul commit 62ec0ab (codice
  6d81526 + evidenze CI). Pacchetto `LAVORI/AUDIT/giro23/` (codice.zip 1 826 644 byte, sha256 7bd656a3…;
  CONTESTO.md 1b7590dd…). Conversazione https://chatgpt.com/c/6b0eb20e-ab14-83ed-ae8b-d191c583c239. Prompt
  verificato nel compositore (una sola occorrenza, «n. 23», contratto v22) e allegati presenti prima dell'invio.

## Audit giro 23 (ChatGPT, commit 62ec0ab) — esito (verifica)

- Verdetto 7,5/10, **non idoneo**. 1 rilievo Critico (primo avvio: tornando indietro dal passo 4 e premendo «Avanti»
  si creava un secondo percorso), 1 Alto (un solo esito di sincronizzazione per tutti i percorsi: la risposta
  tardiva di un percorso compariva su un altro), 3 Medi (anno con cifre non ASCII → errore del database; frase del
  contratto v22 sui messaggi più larga del codice; date prima del 1900 perse nell'Excel), 1 Basso (nome di chi crea
  il percorso non obbligatorio). Sintesi: `LAVORI/AUDIT/giro23/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 23:** decisione tecnica D-056; contratto dei dati v23 (con la correzione della frase v22,
  motivata in rimediazione). Tabella in `LAVORI/AUDIT/giro23/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro23/ROSSO_SU_467b52c.txt` (G23-01 e G23-02 riprodotti nel browser).
- Suite: 1132 test verdi su Linux. Prove di discriminazione: 362 (9 nuove, 2 riposizionate). Modelli di audit al
  contratto v23.
- **CI rev29 (9760116): verde su tutto al primo tentativo.** 1132/1132 su ubuntu, windows, macos (nessun test
  saltato); eseguibili con `AUTOTEST OK 0.1.0`. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 24 (verifica)
  preparato su questo codice.
- **Audit giro 24 inviato** (verifica) a ChatGPT (sforzo Alto) alle ~12:50 del 01/12 sul commit 9e2cdb5 (codice
  9760116 + evidenze CI). Pacchetto `LAVORI/AUDIT/giro24/` (codice.zip 1 841 179 byte, sha256 7d6b3fad…;
  CONTESTO.md 0338c2da…). Conversazione https://chatgpt.com/c/6b0ec185-2820-83ed-88c0-b8f33af7af7a. Prompt
  verificato nel compositore (una sola occorrenza, «n. 24», contratto v23) e allegati presenti prima dell'invio.
- **Giro 24, primo invio bloccato dalla piattaforma** (come nel giro 19): la conversazione
  6b0ec185-2820-83ed-88c0-b8f33af7af7a si è chiusa con «Impossibile mostrare questi contenuti — segnalato come
  possibile rischio per la sicurezza informatica», nessun esito d'audit. Non ho seguito l'offerta di un servizio
  diverso mostrata nella pagina. **Secondo invio**, identico, alle ~13:15 in una nuova conversazione:
  https://chatgpt.com/c/6b0ec67c-a588-83ed-96a9-0a31fa3c4cda.

## Audit giro 24 (ChatGPT, commit 9e2cdb5) — esito (verifica)

- Verdetto 7/10, **non idoneo**. 1 rilievo Critico (risposte tardive: i compiti di un percorso nella vista di un
  altro; una vista vecchia al posto di quella aperta dal menu), 2 Alti («Salta» non spegneva la condivisione già
  salvata; motivazione della deroga impossibile correggendo l'anno del percorso appena creato, regressione di G23-01),
  1 Medio («Indietro» per un percorso ricevuto dopo un riavvio), 1 Basso (mese con anno sotto il 1000). Sintesi:
  `LAVORI/AUDIT/giro24/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 24:** decisione tecnica D-057; contratto dei dati v24 (deroga nel cambio d'anno). Tabella in
  `LAVORI/AUDIT/giro24/RIMEDIAZIONE.md`. Test rossi in `LAVORI/AUDIT/giro24/ROSSO_SU_6e29949.txt` (tutti nel browser).
- Suite: 1141 test verdi su Linux. Prove di discriminazione: 371 (9 nuove, 2 riposizionate). Modelli di audit al
  contratto v24.
- **CI rev30 (3104cae): verde su tutto, macOS al secondo tentativo.** Primo tentativo: il job dei test su macOS
  annullato da GitHub dopo ~15 minuti senza eseguire passi (code dei runner macOS); rieseguito solo quel job, verde.
  1141/1141 su ubuntu, windows, macos (nessun test saltato); eseguibili con `AUTOTEST OK 0.1.0`. Evidenze in
  `LAVORI/CI_EVIDENZE.md`.

## Decisione del committente D-058 (01/12/2026, pomeriggio)

- Dopo l'elenco dei 37 Critici dei giri 1–24 (`LAVORI/AUDIT/ELENCO_CRITICI.md`) il committente ha deciso: **(A)** gli
  audit continuano fino al criterio di arresto, senza tetto di giri; **(B)** prima del giro 25 si ripensa
  l'impostazione della verifica delle citazioni (gruppo B, giri 7–21). Fra le tre alternative proposte ha scelto la
  2, **verdetto solo in negativo**: il programma non dichiara mai che una citazione è nel documento; se il brano
  compare nel testo letto lo presenta come riferimento da controllare sull'originale, se non compare avvisa.
- Attuazione: D-058, contratto dei dati v25. Registro in coda a `LAVORI/AUDIT/giro24/RIMEDIAZIONE.md`; rosso in
  `LAVORI/D058/ROSSO_SU_01ea051.txt`. Suite: 1144 test verdi su Linux. Prove di discriminazione: 374 (3 nuove, 1
  riposizionata).
- **CI rev31 (c75e5d0): verde su tutto, macOS al secondo tentativo** (primo tentativo annullato da GitHub senza
  runner, come per rev30). 1144/1144 su ubuntu, windows, macos; eseguibili con `AUTOTEST OK 0.1.0`. Evidenze in
  `LAVORI/CI_EVIDENZE.md`. Audit giro 25 preparato su questo codice.
- **Audit giro 25 inviato** (primo dopo D-058) a ChatGPT (sforzo Alto) alle ~16:30 del 01/12 sul commit bb64fcf
  (codice c75e5d0 + evidenze CI). Pacchetto `LAVORI/AUDIT/giro25/` (codice.zip 1 859 600 byte, sha256 8e53e3c3…;
  CONTESTO.md 2b414b25…). Conversazione https://chatgpt.com/c/6b0ee56e-7dc0-83ed-834d-9e7ae3d2e864. Prompt
  verificato nel compositore (una sola occorrenza, «n. 25», contratto v25) e allegati presenti prima dell'invio.

## Audit giro 25 (ChatGPT, commit bb64fcf) — esito (primo giro dopo D-058)

- Verdetto 7/10, **non idoneo**. D-058 giudicata dal revisore un miglioramento sostanziale, senza regressioni. 1
  rilievo Critico (in Condivisione la cartella scelta per un percorso si salvava in un altro se si cambiava percorso
  durante la verifica), 3 Alti (verifica della cartella non legata al valore salvato; servizio dell'assistente
  cambiato da un'altra scheda; nome di un documento di un altro percorso nella fonte). Sintesi:
  `LAVORI/AUDIT/giro25/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 25:** decisione tecnica D-059; contratto dei dati v26. Tabella in
  `LAVORI/AUDIT/giro25/RIMEDIAZIONE.md`. Test rossi in `LAVORI/AUDIT/giro25/ROSSO_SU_a7889c0.txt`.
- **Quesito per il committente** (non bloccante): il revisore propone un'invariante del contratto sulle operazioni
  asincrone, da approvare.
- Suite: 1154 test verdi su Linux. Prove di discriminazione: 379 (5 nuove). Modelli di audit al contratto v26.
- **CI rev32 (5be4a20): rossa su Windows** per un difetto del test G25-01 (comando eseguito prima del caricamento
  dello stato della pagina; su Linux la pagina era già pronta). Corretto il test, rieseguiti suite (1154) e prova
  G25-01; nuovo commit.
- **CI di 8d740b5:** 1154/1154 su ubuntu e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS. **Test su
  macOS non eseguiti:** il job annullato da GitHub tre volte senza runner (code dei runner macOS). Evidenze in
  `LAVORI/CI_EVIDENZE.md`. Audit giro 26 preparato su questo codice, con il limite dichiarato.
- **Audit giro 26 inviato** a ChatGPT (sforzo Alto) alle ~18:15 del 01/12 sul commit d29d32f (codice 8d740b5 + evidenze
  CI + modello del contesto). Pacchetto `LAVORI/AUDIT/giro26/` (codice.zip 1 871 089 byte, sha256 4b083662…;
  CONTESTO.md 5e386413…). Conversazione https://chatgpt.com/c/6b0efd96-9d80-83eb-a33f-fd3f8820dab9. Prompt verificato
  nel compositore (una sola occorrenza, «n. 26», contratto v26) e allegati presenti prima dell'invio.

## Audit giro 26 (ChatGPT, commit d29d32f) — esito

- Verdetto 8/10 (giro 25: 7), **non idoneo**. 1 rilievo Critico (doppio invio del modulo delle ore: 6 ore contate
  12, soglia falsamente raggiunta), 3 Alti (risposta superata che disabilita «Avanti»; sincronizzazione automatica che
  cancella la compilazione; sincronizzazione che legge da una cartella e scrive in un'altra). Sintesi:
  `LAVORI/AUDIT/giro26/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 26:** D-060, con protezioni trasversali (doppio invio bloccato per ogni scrittura in
  `api()`, vista in compilazione protetta, cartella unica per sincronizzazione). Tabella in
  `LAVORI/AUDIT/giro26/RIMEDIAZIONE.md`. Test rossi in `LAVORI/AUDIT/giro26/ROSSO_SU_9ea4f9c.txt`.
- Suite: 1158 test verdi su Linux. Prove di discriminazione: 385 (6 nuove, 2 riposizionate).
- **CI rev33 (4a6b7ca):** 1158/1158 su ubuntu e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS.
  **Test su macOS non eseguiti** (job in coda senza runner). Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 27
  preparato su questo codice.
- **Audit giro 27 inviato** a ChatGPT (sforzo Alto) alle ~19:15 del 01/12 sul commit 4905921 (codice 4a6b7ca +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro27/` (codice.zip 1 879 284 byte, sha256 68d3577d…; CONTESTO.md d4158258…).
  Conversazione https://chatgpt.com/c/6b0f0cf9-fb68-83ed-aba0-bbc38456ff55. Prompt verificato nel compositore (una
  sola occorrenza, «n. 27», contratto v26) e allegati presenti prima dell'invio.

## Audit giro 27 (ChatGPT, commit 4905921) — esito

- Verdetto 7,5/10 (giro 26: 8), **non idoneo**. 1 rilievo Critico (due file diversi con metadati uguali accorpati: il
  secondo non arriva al programma ma riceve la conferma del primo), 3 Alti (risposta a un punto aperto cancellata dalla
  sincronizzazione; risposta tardiva di una scrittura che cancella una bozza successiva; sincronizzazione dopo il cambio
  della cartella accorpata alla precedente). Tutti difetti delle mie protezioni trasversali del giro 26. Sintesi:
  `LAVORI/AUDIT/giro27/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 27:** D-061 (file per identità; richieste senza contenuto mai accorpate; insieme dei campi
  modificati anche fuori dai moduli; ridisegno dopo una scrittura solo se il contesto vale ancora e non ci sono campi
  modificati fuori dall'ambito salvato; checklist ridisegnata per voce). Tabella in
  `LAVORI/AUDIT/giro27/RIMEDIAZIONE.md`. Test rossi in `LAVORI/AUDIT/giro27/ROSSO_SU_8fa039c.txt` (6 falliti).
- Suite: 1164 test verdi su Linux. Prove di discriminazione: 392/392 (7 nuove, 1 riposizionata). Contratto dei dati
  invariato (v26).
- **Incidente:** una prima esecuzione delle prove interrotta a metà ha lasciato in `app.js` la perturbazione C13-ui;
  ripristinata (impronta identica a quella registrata) e prove rieseguite da capo. Regola per i prossimi giri: non
  interrompere l'esecuzione delle prove; se serve, attendere la fine.
- Invariante sulle operazioni asincrone: riproposta dal revisore, **non scritta**; da sottoporre al committente.
- **CI rev34 (180f47b):** 1164/1164 su ubuntu, macOS e windows (macOS di nuovo eseguito dopo i commit precedenti);
  eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS (macOS al secondo tentativo, il primo annullato senza runner).
  Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 28 preparato su questo codice.
- **Audit giro 28 inviato** a ChatGPT (sforzo Alto) alle ~20:25 del 01/12 sul commit cb4d762 (codice 180f47b +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro28/` (codice.zip 1 892 844 byte, sha256 a1437ba7…; CONTESTO.md bcdca530…).
  Conversazione https://chatgpt.com/c/6b0f1dcd-4c40-83eb-89a0-295aee2aad43. Prompt verificato nel compositore (una
  sola occorrenza, «n. 28», contratto v26) e allegati presenti prima dell'invio.

## Audit giro 28 (ChatGPT, commit cb4d762) — esito

- Verdetto 8/10 (giro 27: 7,5), **non idoneo**. Nessun Critico; 3 Alti (checklist: motivo scritto dopo il clic
  sostituito nella stessa voce; chiave API e risposta del ponte scritte durante il salvataggio cancellate; nuove
  proposte che cancellano le correzioni a quella corrente); 1 Medio (N23: la finestra del colloquio non dice che il
  termine delle attività comprende gli esami di qualifica e di Stato, art. 13 c. 1). Sintesi:
  `LAVORI/AUDIT/giro28/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 28:** D-062. I campi che una scrittura consuma sono disabilitati finché la scrittura è in
  corso (`bloccaDurante`), in ogni sito in cui una risposta sostituisce, chiude o svuota qualcosa: checklist, chiave,
  ponte, proposte, finestra del compito, chiusura di un punto, passi 1–4 della procedura guidata. Nuove proposte non
  sostituiscono quella in correzione. N23 corretto. Tabella in `LAVORI/AUDIT/giro28/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro28/ROSSO_SU_3b7f5b0.txt` (6 falliti).
- **G28-04 riscontrato solo su fonti secondarie** (due articoli di Orizzonte Scuola concordi). Il testo primario
  dell'art. 13 non è stato aperto da me: da verificare dal committente, come gli artt. 5 e 14.
- Suite: 1170 test verdi su Linux. Prove di discriminazione: 399/399 (7 nuove). Contratto dei dati invariato (v26).
- Invariante sulle operazioni asincrone («I13» nella proposta del revisore): **non scritta**; da sottoporre al
  committente.
- **CI rev35 (0f07474):** 1170/1170 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS.
  Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 29 preparato su questo codice.
- **Audit giro 29 inviato** a ChatGPT (sforzo Alto) alle ~21:25 del 01/12 sul commit e35bd4a (codice 0f07474 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro29/` (codice.zip 1 905 678 byte, sha256 8d79d2f2…; CONTESTO.md 20999dc1…).
  Conversazione https://chatgpt.com/c/6b0f2c26-163c-83eb-bfb0-97f246e96762. Prompt verificato nel compositore (una
  sola occorrenza, «n. 29», contratto v26) e allegati presenti prima dell'invio.

## Audit giro 29 (ChatGPT, commit e35bd4a) — esito

- Verdetto 8,5/10 (giro 28: 8), **non idoneo**. Nessun Critico; 3 Alti (il blocco dei campi del giro 28 finiva con la
  scrittura e non con il ridisegno: checklist, proposte, procedura guidata), 2 Medi (scarto silenzioso delle
  indicazioni del piano su compiti inesistenti; note del piano senza il compito), 1 Basso oggettivo (controlli
  bloccati senza motivo visibile, F3). Sintesi: `LAVORI/AUDIT/giro29/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 29:** D-063 (blocco su tutta l'operazione, messaggio «Salvataggio in corso», scarto del
  piano dichiarato, titoli dei compiti nelle note del piano; stessa forma al passo 5). Tabella in
  `LAVORI/AUDIT/giro29/RIMEDIAZIONE.md`. Test rossi in `LAVORI/AUDIT/giro29/ROSSO_SU_8d911c3.txt` (6 falliti).
- Suite: 1176 test verdi su Linux. Prove di discriminazione: 406/406 (7 nuove, 1 riposizionata). Contratto v26.
- Invariante «I13»: sottoposta al committente il 01/12 (messaggio in chat), risposta in attesa.
- **CI rev36 (9eb2936):** 1176/1176 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS.
  Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 30 preparato su questo codice.
- **Audit giro 30 inviato** a ChatGPT (sforzo Alto) alle ~22:15 del 01/12 sul commit 7af17e1 (codice 9eb2936 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro30/` (codice.zip 1 917 225 byte, sha256 beb02c51…; CONTESTO.md df760db2…).
  Conversazione https://chatgpt.com/c/6b0f3711-17dc-83eb-bc5d-07f05b7a685a. Prompt verificato nel compositore (una
  sola occorrenza, «n. 30», contratto v26) e allegati presenti prima dell'invio.

## Audit giro 30 (ChatGPT, commit 7af17e1) — esito

- Verdetto 8/10 (giro 29: 8,5), **non idoneo**. Nessun Critico; 2 Alti (passo 4: «Salta» e «Verifica» attivi durante
  il salvataggio di «Avanti», con condivisione attivata dopo «resta spenta»; risposta vecchia che ripresenta una
  proposta approvata), 1 Medio (regola e fonte delle ore formative non sorvegliate dai test). Sintesi:
  `LAVORI/AUDIT/giro30/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 30:** D-064 (operazioni incompatibili serializzate al passo 4 e in Condivisione; letture
  delle proposte ordinate; matrice delle ore formative nei test). Tabella in `LAVORI/AUDIT/giro30/RIMEDIAZIONE.md`.
  Test rossi in `LAVORI/AUDIT/giro30/ROSSO_SU_d2b4bce.txt` (3 falliti; G30-03 riguarda la sorveglianza).
- Suite: 1180 test verdi su Linux. Prove di discriminazione: 410/410 (4 nuove, 1 riposizionata). Contratto v26.
- Invariante «I13»: risposta del committente ancora in attesa.
- **CI rev37 (331d029):** 1180/1180 su ubuntu, macOS (secondo tentativo, il primo annullato senza runner) e windows;
  eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 31 preparato
  su questo codice.
- **Audit giro 31 inviato** a ChatGPT (sforzo Alto) alle ~23:25 del 01/12 sul commit 278a0f5 (codice 331d029 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro31/` (codice.zip 1 926 970 byte, sha256 f254cc22…; CONTESTO.md a74cfb61…).
  Conversazione https://chatgpt.com/c/6b0f4864-e5b0-83ed-ac78-6d20429fcd9f. Prompt verificato nel compositore (una
  sola occorrenza, «n. 31», contratto v26) e allegati presenti prima dell'invio.

## Audit giro 31 (ChatGPT, commit 278a0f5) — esito

- Verdetto 8/10 (giro 30: 8), **non idoneo**. Nessun Critico, nessun Medio o Basso; 2 Alti (chiave eliminata che può
  ricomparire per un salvataggio precedente; `ricarica()` che applica una risposta vecchia allo stato globale).
  Sintesi: `LAVORI/AUDIT/giro31/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 31:** D-065 (chiavi serializzate nel modulo e nell'interfaccia; riletture dello stato e
  dei compiti ordinate; selettore dello stato bloccato fino alla rilettura). Tabella in
  `LAVORI/AUDIT/giro31/RIMEDIAZIONE.md`. Test rossi in `LAVORI/AUDIT/giro31/ROSSO_SU_e8038d2.txt` (4 falliti).
- Suite: 1184 test verdi su Linux. Prove di discriminazione: 414/414 (4 nuove, 2 riposizionate). Contratto v26.
- Incidente di processo: modifica di `app.js` durante la suite; suite fermata prima delle prove, nessuna
  perturbazione rimasta, tutto rieseguito (dettaglio nella rimediazione).
- Invariante «I13»: risposta del committente ancora in attesa.
- **CI rev38 (3524a2a):** 1184/1184 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS.
  Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 32 preparato su questo codice.
- **Audit giro 32 inviato** a ChatGPT (sforzo Alto) alle ~00:15 del 02/12 sul commit 4521eff (codice 3524a2a +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro32/` (codice.zip 1 936 707 byte, sha256 6c231c15…; CONTESTO.md 113d302f…).
  Conversazione https://chatgpt.com/c/6b0f5457-7820-83ed-8c98-a44093cdd5fe. Prompt verificato nel compositore (una
  sola occorrenza, «n. 32», contratto v26) e allegati presenti prima dell'invio.

## Audit giro 32 (ChatGPT, commit 4521eff) — esito

- Verdetto 8/10 (giro 31: 8), **non idoneo**. Nessun Critico, nessun Medio o Basso; 2 Alti (il filtro ridisegna lo
  scadenzario e sblocca il selettore dello stato durante il salvataggio; «Salva la scelta» del servizio non bloccato,
  due salvataggi in ordine inverso). Sintesi: `LAVORI/AUDIT/giro32/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 32 — strutturale:** D-066. Le operazioni hanno una chiave logica (la risorsa modificata);
  finché sono in corso, una seconda operazione sulla stessa chiave non parte e ogni controllo legato nasce bloccato
  anche dopo un ridisegno. Applicato a stato dei compiti, impostazioni dell'assistente, proposte, voci della
  checklist, punti, viste della cartella, chiave API. Tabella in `LAVORI/AUDIT/giro32/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro32/ROSSO_SU_7cf45a2.txt` (3 falliti).
- Suite: 1187 test verdi su Linux. Prove di discriminazione: 417/417 (3 nuove, 6 riposizionate; 2 riposizionate dopo
  l'esecuzione completa e rieseguite). Contratto v26.
- Invariante «I13»: risposta del committente ancora in attesa. Da proporgli insieme, come opzione più forte, la
  precondizione di revisione nel server.
- **CI rev39 (2876cc6):** 1187/1187 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS.
  Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 33 preparato su questo codice.
- **Audit giro 33 inviato** a ChatGPT (sforzo Alto) alle ~01:15 del 02/12 sul commit 7a9ccfa (codice 2876cc6 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro33/` (codice.zip 1 946 179 byte, sha256 9fb49074…; CONTESTO.md 06dd6272…).
  Conversazione https://chatgpt.com/c/6b0f6255-53cc-83ea-b3b0-c6f0883b73c1. Prompt verificato nel compositore (una
  sola occorrenza, «n. 33», contratto v26) e allegati presenti prima dell'invio.

## Audit giro 33 (ChatGPT, commit 7a9ccfa) — esito

- Verdetto 8/10 (giro 32: 8), **non idoneo**. 2 Alti, entrambi nel mio meccanismo per chiave del giro 32 (registro
  che perdeva i controlli non ancora montati; `legaVista` che spostava i comandi fuori dalla pagina), 1 Basso
  oggettivo (funzione senza chiamanti). Sintesi: `LAVORI/AUDIT/giro33/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 33:** D-067 (nessun registro: chiave nell'attributo `data-chiave-op` e ricerca nella pagina;
  legare non sposta mai un controllo; rifiuto esplicito). Tabella in `LAVORI/AUDIT/giro33/RIMEDIAZIONE.md`. Test rossi
  in `LAVORI/AUDIT/giro33/ROSSO_SU_4dacdbe.txt` (2 falliti). I test nuovi verificano anche disabilitazione e presenza
  dei comandi, non solo il numero di richieste (lacuna che aveva lasciato passare i difetti).
- Suite: 1189 test verdi su Linux. Prove di discriminazione: 419/419 (2 nuove, 3 riposizionate). Contratto v26.
- **CI rev40 (e5615a3):** 1189/1189 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS.
  Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 34 preparato su questo codice.
- **Audit giro 34 inviato** a ChatGPT (sforzo Alto) alle ~02:10 del 02/12 sul commit 99d55b0 (codice e5615a3 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro34/` (codice.zip 1 953 600 byte, sha256 5d0d3241…; CONTESTO.md 2635ae26…).
  Conversazione https://chatgpt.com/c/6b0f6eef-7804-83ed-bb1e-de436c5d2c49. Prompt verificato nel compositore (una
  sola occorrenza, «n. 34», contratto v26) e allegati presenti prima dell'invio.

## Audit giro 34 (ChatGPT, commit 99d55b0) — esito

- Verdetto 8,5/10 (giro 33: 8), **non idoneo**. Nessun Critico; 1 Alto (una vista ricostruita durante un
  salvataggio torna operativa con il valore vecchio, e un secondo salvataggio lo rimette), 1 Medio (test G33-02 senza
  controllo del valore mostrato). Sintesi: `LAVORI/AUDIT/giro34/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 34:** D-068 (rilettura della vista superata della stessa sezione al termine della scrittura,
  sia in `aggiornaDopoScrittura` sia alla fine delle operazioni con chiave; test G33-02 rafforzato). Tabella in
  `LAVORI/AUDIT/giro34/RIMEDIAZIONE.md`. Test rossi in `LAVORI/AUDIT/giro34/ROSSO_SU_2f5a3de.txt` (2 falliti).
- Suite: 1190 test verdi su Linux. Prove di discriminazione: 421/421 (2 nuove). Contratto v26.
- Incidenti: una prima versione del test G34-01 era verde anche sul codice congelato (corretta prima dell'esito); la
  prima esecuzione delle prove è stata interrotta da un riavvio dell'ambiente (nessuna perturbazione rimasta, prove
  rieseguite da capo).
- **CI rev41 (ca9b2c4):** 1190/1190 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS.
  Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 35 preparato su questo codice.
- **Audit giro 35 inviato** a ChatGPT (sforzo Alto) alle ~03:25 del 02/12 sul commit e92ba9f (codice ca9b2c4 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro35/` (codice.zip 1 960 275 byte, sha256 6c069b13…; CONTESTO.md 858efb2e…).
  Conversazione https://chatgpt.com/c/6b0f8010-5c0c-83eb-8cfe-4ae9c7e8ef1b. Prompt verificato nel compositore (una
  sola occorrenza, «n. 35», contratto v26) e allegati presenti prima dell'invio.

## Audit giro 35 (ChatGPT, commit e92ba9f) — esito

- Verdetto 8,5/10 (giro 34: 8,5), **non idoneo**. Nessun Critico; 1 Alto («Annulla» nell'avviso sulla privacy dopo
  «Continua» non fermava la richiesta all'assistente), 1 Medio («Salvataggio completato» dopo una scrittura fallita).
  Sintesi: `LAVORI/AUDIT/giro35/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 35:** D-069 (conferma e annullamento esclusivi, Esc intercettato nelle due finestre; rilettura
  della vista solo dopo un successo; errori mai scritti solo in un riquadro fuori dalla pagina). Tabella in
  `LAVORI/AUDIT/giro35/RIMEDIAZIONE.md`. Test rossi in `LAVORI/AUDIT/giro35/ROSSO_SU_e032207.txt` (3 falliti).
- Suite: 1193 test verdi su Linux. Prove di discriminazione: 425/425 (4 nuove). Contratto v26.
- Incidente: una prima asserzione di G35-02 passava anche sul codice congelato; corretta prima dell'esito.
- **CI rev42 (0894693):** 1193/1193 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS.
  Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 36 preparato su questo codice.
- **Audit giro 36 inviato** a ChatGPT (sforzo Alto) alle ~04:20 del 02/12 sul commit 8bbf6e5 (codice 0894693 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro36/` (codice.zip 1 968 406 byte, sha256 0fba8169…; CONTESTO.md 26fc3f16…).
  Conversazione https://chatgpt.com/c/6b0f8d70-5c0c-83eb-bdb3-4330e805bdf2. Prompt verificato nel compositore (una
  sola occorrenza, «n. 36», contratto v26) e allegati presenti prima dell'invio.

## Audit giro 36 (ChatGPT, commit 8bbf6e5) — esito

- Verdetto 8,5/10 (giro 35: 8,5), **non idoneo**. Nessun Critico; 1 Alto (ponte: una preparazione vecchia arrivata
  dopo sostituisce il messaggio più recente da copiare), 1 Medio (errore dell'assistente perso cambiando sezione).
  Sintesi: `LAVORI/AUDIT/giro36/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 36:** D-070 (richiesta diretta una per volta, esito ed errori visibili anche dopo un cambio
  di sezione; preparazione del ponte bloccata e ordinata). Tabella in `LAVORI/AUDIT/giro36/RIMEDIAZIONE.md`. Test
  rossi in `LAVORI/AUDIT/giro36/ROSSO_SU_bff08fa.txt` (2 falliti).
- Suite: 1195 test verdi su Linux. Prove di discriminazione: 427/427 (2 nuove). Contratto v26.
- **CI rev43 (d66dbd1):** 1195/1195 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS.
  Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 37 preparato su questo codice.
- **Audit giro 37 inviato** a ChatGPT (sforzo Alto) alle ~05:15 del 02/12 sul commit a0260cd (codice d66dbd1 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro37/` (codice.zip 1 978 856 byte, sha256 81bfaed5…; CONTESTO.md 7e8253a3…).
  Conversazione https://chatgpt.com/c/6b0f9af6-ea24-83eb-9329-2e3d1525fd48. Prompt verificato nel compositore (una
  sola occorrenza, «n. 37», contratto v26) e allegati presenti prima dell'invio.

## Audit giro 37 (ChatGPT, commit a0260cd) — esito

- Verdetto 8,5/10 (giro 36: 8,5), **non idoneo**. Nessun Critico; 2 Alti (richiesta diretta ripetibile dopo un cambio
  di sezione; preparazione e importazione del ponte sovrapposte, con il selettore lasciato disabilitato senza
  spiegazione), 1 Medio (proposta creata non visibile nella vista ridisegnata). Sintesi:
  `LAVORI/AUDIT/giro37/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 37:** D-071 (chiave comune `assistente:<pid>` per le richieste all'assistente, con schede
  legate e rilettura della vista superata; conteggio dei blocchi per controllo in `bloccaDurante`). Tabella in
  `LAVORI/AUDIT/giro37/RIMEDIAZIONE.md`. Test rossi in `LAVORI/AUDIT/giro37/ROSSO_SU_d982e61.txt` (5 falliti).
- Suite: 1200 test verdi su Linux. Prove di discriminazione: 433/433 (6 nuove). Contratto v26.
- Incidente: una prima esecuzione della suite è stata fermata dall'autore prima delle prove di discriminazione, per
  aggiungere il conteggio dei blocchi. Suite e prove sono state rieseguite da capo sul codice finale.
- **CI rev44 (06b2bb3):** 1200/1200 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS.
  Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 38 preparato su questo codice.
- **Audit giro 38 inviato** a ChatGPT (sforzo Alto) alle ~06:25 del 02/12 sul commit 991a428 (codice 06b2bb3 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro38/` (codice.zip 1 990 455 byte, sha256 07d69102…; CONTESTO.md 8155f4eb…).
  Conversazione https://chatgpt.com/c/6b0faace-1658-83eb-8966-79ff1705828d. Prompt verificato nel compositore (una
  sola occorrenza, «n. 38», contratto v26) e allegati presenti prima dell'invio.

## Audit giro 38 (ChatGPT, commit 991a428) — esito

- Verdetto 8,0/10 (giro 37: 8,5), **non idoneo**. Nessun Critico; 1 Alto («Concludi» riattivato dal ridisegno della
  checklist durante la conclusione del primo avvio: seconda conclusione possibile), 1 Medio (messaggio del ponte perso
  se la vista viene ridisegnata durante la preparazione). Sintesi: `LAVORI/AUDIT/giro38/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 38:** D-072 (chiave della conclusione portata da tutte le voci, controlli con più chiavi,
  `impostaDisabilitato` per chi decide se un controllo è attivo; messaggio del ponte conservato per percorso, solo in
  memoria). Tabella in `LAVORI/AUDIT/giro38/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro38/ROSSO_SU_efa51da.txt` (3 falliti).
- Suite: 1203 test verdi su Linux. Prove di discriminazione: 442/442 (9 nuove). Contratto v26.
- Incidenti:
  - la rimediazione del giro 37 conteneva un'affermazione non provata su «Concludi» (vedi la sintesi);
  - una prima esecuzione della suite è stata fermata prima delle prove, per completare la correzione G38-01;
  - un nuovo test era instabile perché leggeva `S.pid` prima del caricamento della pagina. È stato corretto prima
    dell'esecuzione completa e verificato 10 volte su 10.
- **CI rev45 (4d93a43):** 1203/1203 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS.
  Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 39 preparato su questo codice.
- **Audit giro 39 inviato** a ChatGPT (sforzo Alto) alle ~07:35 del 02/12 sul commit cc9de9c (codice 4d93a43 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro39/` (codice.zip 2 001 774 byte, sha256 ed059109…; CONTESTO.md 71b32a87…).
  Conversazione https://chatgpt.com/c/6b0fbc19-0f50-83ed-bb0d-f569a95454eb. Prompt verificato nel compositore (una
  sola occorrenza, «n. 39», contratto v26) e allegati presenti prima dell'invio.

## Audit giro 39 (ChatGPT, commit cc9de9c) — esito

- Verdetto 8,5/10 (giro 38: 8,0), **non idoneo**. Nessun Critico; 1 Alto (una preparazione del ponte arrivata dopo lo
  spegnimento dell'assistente riportava il messaggio cancellato), 1 Medio (messaggio conservato senza il suo subagente:
  importazione con lo schema sbagliato). Sintesi: `LAVORI/AUDIT/giro39/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 39:** D-073 (epoca del ponte e `dimenticaMessaggiPonte`; subagente conservato con il
  messaggio e riproposto; test sulle date annuali nei testi del modello). Tabella in
  `LAVORI/AUDIT/giro39/RIMEDIAZIONE.md`. Test rossi in `LAVORI/AUDIT/giro39/ROSSO_SU_86c7ebc.txt` (2 falliti).
- Suite: 1206 test verdi su Linux. Prove di discriminazione: 447/447 (5 nuove). Contratto v26.
- Incidente: una prima esecuzione della suite è stata fermata prima delle prove, per aggiungere il test sulle date
  annuali. Suite e prove sono state rieseguite da capo.
- **CI rev46 (c09391d):** 1206/1206 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS.
  Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 40 preparato su questo codice.
- **Audit giro 40 inviato** a ChatGPT (sforzo Alto) alle ~08:45 del 02/12 sul commit 96ede29 (codice c09391d +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro40/` (codice.zip 2 010 089 byte, sha256 18f65920…; CONTESTO.md f0b3693f…).
  Conversazione https://chatgpt.com/c/6b0fcc80-e4a4-83eb-95de-881a4a00493b. Prompt verificato nel compositore (una
  sola occorrenza, «n. 40», contratto v26) e allegati presenti prima dell'invio.

## Audit giro 40 (ChatGPT, commit 96ede29) — esito

- Verdetto 8,5/10 provvisorio (giro 39: 8,5), **non ancora idoneo**. **Nessun Critico e nessun Alto** (primo giro
  senza Alti). 1 Medio (preparazione del ponte che cade se un documento viene eliminato durante la lettura), 2 Bassi
  oggettivi (titolo di N15; formati del test delle date annuali). Il revisore non ha potuto eseguire la suite né i test
  dell'interfaccia: l'assenza di Alti vale nel suo perimetro. Raccomanda un giro 41 circoscritto ai tre rilievi.
  Sintesi: `LAVORI/AUDIT/giro40/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 40:** D-074. Tabella in `LAVORI/AUDIT/giro40/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro40/ROSSO_SU_564ef98.txt` (3 falliti).
- Suite: 1209 test verdi su Linux. Prove di discriminazione: 450/450 (3 nuove). Contratto v26.
- **CI rev47 (875fde2):** 1209/1209 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS.
  Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 41 preparato su questo codice.
- **Audit giro 41 inviato** a ChatGPT (sforzo Alto) alle ~09:50 del 02/12 sul commit c10a7cb (codice 875fde2 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro41/` (codice.zip 2 018 707 byte, sha256 6ff1ebd5…; CONTESTO.md b36abd4e…).
  Conversazione https://chatgpt.com/c/6b0fdbe6-8cec-83eb-abef-6ed6725907b5. Prompt verificato nel compositore (una
  sola occorrenza, «n. 41», contratto v26) e allegati presenti prima dell'invio.

## Audit giro 41 (ChatGPT, commit c10a7cb) — esito

- Verdetto 8/10 (giro 40: 8,5 provvisorio), **non idoneo**. Regressioni del giro 40 superate. 1 Alto (ore di altri
  anni scolastici contate nelle soglie), 1 Medio («non trovato» dell'estrattore non mostrato), 1 Basso (guida contro
  D-058). Sintesi: `LAVORI/AUDIT/giro41/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 41:** D-075. Tabella in `LAVORI/AUDIT/giro41/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro41/ROSSO_SU_4006416.txt` (10 falliti).
- **Decisione aperta del committente:** rifiutare o no i nuovi inserimenti di ore fuori anno (contratto v27).
- Suite: 1219 test verdi su Linux. Prove di discriminazione: 458/458 (8 nuove). Contratto v26.
- **CI rev48 (eaf5884):** 1219/1219 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS.
  Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 42 preparato su questo codice.
- **Audit giro 42 inviato** a ChatGPT (sforzo Alto) alle ~10:55 del 02/12 sul commit e13e3b5 (codice eaf5884 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro42/` (codice.zip 2 031 769 byte, sha256 63a12b68…; CONTESTO.md ca03c13b…).
  Conversazione https://chatgpt.com/c/6b0fea37-8318-83ed-ba88-c5003c44eb56. Prompt verificato nel compositore (una
  sola occorrenza, «n. 42», contratto v26) e allegati presenti prima dell'invio.

## Audit giro 42 (ChatGPT, commit e13e3b5) — esito

- Verdetto 8,5/10 (giro 41: 8), **non idoneo**. 1 Alto (procedura di apertura su Mac superata da macOS Sequoia),
  1 Medio (elenco e contatore delle ore letti in istanti diversi), 3 Bassi oggettivi (ore minime scritte «0», avviso
  con un'azione inesistente, valori ARIA fuori intervallo). Sintesi: `LAVORI/AUDIT/giro42/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 42:** D-076. Tabella in `LAVORI/AUDIT/giro42/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro42/ROSSO_SU_dfa3f49.txt` (5 falliti).
- Suite: 1224 test verdi su Linux. Prove di discriminazione: 465/465 (7 nuove). Contratto v26.
- **CI rev49 (c014e77):** 1224/1224 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS.
  Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 43 preparato su questo codice.
- **Audit giro 43 inviato** a ChatGPT (sforzo Alto) alle ~12:00 del 02/12 sul commit 6d2b307 (codice c014e77 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro43/` (codice.zip 2 042 950 byte, sha256 1262faa8…; CONTESTO.md 63d2297a…).
  Conversazione https://chatgpt.com/c/6b0ff9f2-3824-83eb-8fb5-6f74f3fdc5dd. Prompt verificato nel compositore (una
  sola occorrenza, «n. 43», contratto v26) e allegati presenti prima dell'invio.

## Audit giro 43 (ChatGPT, commit 6d2b307) — esito

- Verdetto 8,7/10 (giro 42: 8,5), **non ancora deliberabile**. **Nessun Critico e nessun Alto** (secondo giro così,
  dopo il 40). 2 Medi (procedura del Mac ancora superata nel README di packaging; ore minime azzerate nel contatore),
  1 Basso (intero di migliaia di cifre: errore 500). Sintesi: `LAVORI/AUDIT/giro43/RISPOSTA_CHATGPT_SINTESI.md`.
- **Decisioni del committente (02/12, in chat):** D-077 (I13 nel contratto, opzione 1) e D-078 (rifiuto all'inserimento
  delle ore fuori anno, opzione B raccomandata). Contratto dei dati **v27**.
- **Rimediazione del giro 43:** D-079. Tabella in `LAVORI/AUDIT/giro43/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro43/ROSSO_SU_9c28250.txt` (8 falliti).
- Suite: 1232 test verdi su Linux. Prove di discriminazione: 470/470 (5 nuove). Contratto v27.
- **CI rev50 (875626f):** 1232/1232 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS.
  Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 44 preparato su questo codice.
- **Audit giro 44 inviato** a ChatGPT (sforzo Alto) alle ~13:05 del 02/12 sul commit b5b7192 (codice 875626f +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro44/` (codice.zip 2 054 941 byte, sha256 3b3d9842…; CONTESTO.md c235b101…).
  Conversazione https://chatgpt.com/c/6b100950-9870-83ed-811d-ab985d05e0b4. Prompt verificato nel compositore (una
  sola occorrenza, «n. 44», **contratto v27, I1–I13**: unica differenza voluta rispetto ai prompt precedenti) e
  allegati presenti prima dell'invio.

## Audit giro 44 (ChatGPT, commit b5b7192, contratto v27) — esito

- Verdetto 9,3/10 (giro 43: 8,7), **idoneità condizionata** alla chiusura dei tre rilievi. **Nessun Critico e nessun
  Alto** (terzo giro così). 2 Medi (Excel delle ore non additivo; runner delle prove che può eseguire bytecode
  vecchio), 1 Basso (ore mancanti calcolate sul valore arrotondato). Sintesi:
  `LAVORI/AUDIT/giro44/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 44:** D-080. Tabella in `LAVORI/AUDIT/giro44/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro44/ROSSO_SU_d4d28a0.txt` (4 falliti).
- Suite: 1236 test verdi su Linux. Prove di discriminazione: 476/476 (prima esecuzione 474/476: 2 prove sul test G42 da aggiornare dopo G44-02, rieseguite) (6 nuove, con il runner corretto).
  Contratto v27.
- Incidente: la prima suite completa del giro 44 aveva 1 test rosso (test G42 dell'interfaccia: la riga dell'attività,
  ora mostrata al millesimo per G44-02). L'ho scoperto dalla suite, non prima. Ho aspettato la fine delle prove
  senza interromperle, poi ho corretto l'attesa del test e rieseguito le 2 prove che lo usano e la suite: 1236
  verdi.
- **CI rev51 (decb613):** 1236/1236 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS
  (macOS al terzo tentativo: i primi due annullati senza runner assegnato). Evidenze in `LAVORI/CI_EVIDENZE.md`.
  Audit giro 45 preparato su questo codice.
- **Audit giro 45 inviato** a ChatGPT (sforzo Alto) alle ~15:05 del 02/12 sul commit 8be176a (codice decb613 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro45/` (codice.zip 2 070 916 byte, sha256 f27ef5f1…; CONTESTO.md 61b9d238…).
  Conversazione https://chatgpt.com/c/6b102592-f29c-83eb-bb89-fb9abcd79e03. Prompt verificato nel compositore (una
  sola occorrenza, «n. 45», contratto v27) e allegati presenti prima dell'invio.

## Audit giro 45 (ChatGPT, commit 8be176a, contratto v27) — esito

- Verdetto 8,5/10 provvisorio (giro 44: 9,3), **non ancora idoneo**. 1 Alto (somma binaria delle ore: 12 ore esatte
  date come «sotto la soglia», 6 come «oltre il limite»), 1 Basso (secondo arrotondamento nell'interfaccia). Sintesi:
  `LAVORI/AUDIT/giro45/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 45:** D-081. Tabella in `LAVORI/AUDIT/giro45/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro45/ROSSO_SU_d59f942.txt` (2 falliti).
- Suite: 1238 test verdi su Linux (eseguita prima delle prove). Prove di discriminazione: 479/479 (3 nuove,
  7 riposizionate). Contratto v27.
- **CI rev52 (e20c595):** 1238/1238 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS
  (macOS al secondo tentativo, il primo annullato senza runner). Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 46
  preparato su questo codice.
- **Audit giro 46 inviato** a ChatGPT (sforzo Alto) alle ~16:45 del 02/12 sul commit 0b07e72 (codice e20c595 +
  evidenze CI). Pacchetto `LAVORI/AUDIT/giro46/` (codice.zip 2 076 956 byte, sha256 8aca17b8…; CONTESTO.md 2a1b679a…).
  Conversazione https://chatgpt.com/c/6b103cfe-87d4-83ed-afbf-2c71c7b9a1b6. Prompt verificato nel compositore (una
  sola occorrenza, «n. 46», contratto v27) e allegati presenti prima dell'invio.

## Audit giro 46 (ChatGPT, commit 0b07e72, contratto v27) — esito

- Verdetto 8,7/10 (giro 45: 8,5), **non ancora idoneo**. 1 Alto (JSON incollato e troncato importato prendendo un
  oggetto annidato), 1 Medio (precisione del contesto decimale nelle somme delle ore), 1 Basso (valore esatto non
  ricostruibile nell'Excel). Sintesi: `LAVORI/AUDIT/giro46/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 46:** D-082. Tabella in `LAVORI/AUDIT/giro46/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro46/ROSSO_SU_bffa791.txt` (5 falliti).
- Suite: 1244 test verdi su Linux (eseguita prima delle prove). Prove di discriminazione: 482/482 (3 nuove,
  2 riposizionate). Contratto v27.
- **CI rev53 (5ac86a2):** 1244/1244 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS.
  Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 47 preparato su questo codice.
- **Audit giro 47 inviato** a ChatGPT il 2026-12-02 alle 18:15 circa.
  Allegati `codice.zip` (sha256 168b61975f13a3af…) e `CONTESTO.md` (sha256 6bdb54d052c3a819…). Conversazione https://chatgpt.com/c/6b105209-755c-83eb-ba51-38d8db3d9d19.
  Prompt identico al giro 46 tranne il numero del giro (contratto v27, I1–I13).
- **2026-12-02, 18:32: istruzione di Massimo.** «continua fino a domani mattina alle 9:00 poi fermati fammi un recap e decidiamo se continuare».
  Scadenza: 2026-12-03 alle 09:00 ora italiana. Alla scadenza scatta un promemoria programmato per fermarsi e fare il recap.

## Audit giro 47 (ChatGPT, commit ecf037b, contratto v27) — esito

- Verdetto 8,7/10 (come il giro 46), **non ancora idoneo**. 1 Alto (estrazione del JSON: elenchi, elenchi troncati,
  più oggetti e più recinti accettati, cioè la classe di G46-03 non chiusa), 1 Medio (gli adattatori dei servizi
  ignorano il motivo di conclusione della risposta). Sintesi: `LAVORI/AUDIT/giro47/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 47:** D-083. Tabella in `LAVORI/AUDIT/giro47/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro47/ROSSO_SU_ecf037b.txt` (41 falliti, 11 verdi di controllo).
- Suite: 1296 test verdi su Linux (eseguita prima delle prove). Prove di discriminazione: 501/501 (19 nuove,
  G46-03 riposizionata). Contratto v27.
- Non eseguito: riscontro di persona dei campi di conclusione sulla documentazione delle quattro API (valori citati
  dal revisore).
- **CI rev54 (a41a983):** 1296/1296 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS,
  al primo tentativo. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 48 preparato su questo codice.
- **Audit giro 48 inviato** a ChatGPT il 2026-12-02 alle 19:52 circa, sul commit 118b5ab (codice a41a983 + evidenze CI).
  Allegati `codice.zip` (2 098 652 byte, sha256 53061f6aba566c46…) e `CONTESTO.md` (sha256 4d54d78d5234f38e…).
  Conversazione https://chatgpt.com/c/6b1068a7-b428-83ed-84de-f95cbfc14206. Prompt identico al giro 47 tranne il numero.

## Audit giro 48 (ChatGPT, commit 118b5ab, contratto v27) — esito

- Verdetto 8,0/10 (giro 47: 8,7), **non ancora idoneo**. 3 Alti (contenitore aperto senza chiave ignorato dal parser;
  chiavi ripetute e costanti non JSON accettate; ripristino del primo avvio che cancella il testo scritto nel frattempo,
  violazione di I13), 1 Medio (annidamento eccessivo → RecursionError), 1 Basso (testo del ripristino). Sintesi:
  `LAVORI/AUDIT/giro48/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 48:** D-084. Tabella in `LAVORI/AUDIT/giro48/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro48/ROSSO_SU_118b5ab.txt` (38 falliti, 4 verdi: 3 di controllo e il passo 5, già protetto da D-072).
- Suite: 1339 test verdi su Linux (1338 prima delle prove, 1339 dopo il test aggiunto per G38-02-piu-chiavi). Prove
  di discriminazione: 519/519 (18 nuove, 4 riposizionate; G38-02-piu-chiavi rieseguita sul test nuovo), esito in
  `LAVORI/DISCRIMINAZIONE.md`. Contratto v27.
- **CI rev55 (5131b25):** 1339/1339 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS,
  al primo tentativo. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 49 preparato su questo codice.
- **Audit giro 49 inviato** a ChatGPT il 2026-12-02 alle 21:35 circa, sul commit 8211b30 (codice 5131b25 + evidenze CI).
  Allegati `codice.zip` (2 113 894 byte, sha256 05c84e03bf806433…) e `CONTESTO.md` (sha256 7631e2a90747b89a…).
  Conversazione https://chatgpt.com/c/6b1080c6-0ff4-83ed-bec1-7504ff1e5872. Prompt identico al giro 48 tranne il numero.

## Audit giro 49 (ChatGPT, commit 8211b30, contratto v27) — esito

- Verdetto 8,0/10 (come il giro 48), **non ancora idoneo**. 2 Alti (frammenti JSON malformati senza chiavi, virgolette
  non chiuse e interi troppo lunghi accettati dal parser; richieste HTTP decodificate da Flask senza le regole di
  G48), 1 Medio (impostazioni non oggetto). Sintesi: `LAVORI/AUDIT/giro49/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 49:** D-085. Tabella in `LAVORI/AUDIT/giro49/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro49/ROSSO_SU_8211b30.txt` (29 falliti, 7 verdi di controllo).
- Suite: 1375 test verdi su Linux (eseguita prima delle prove). Prove di discriminazione: 529/529 (10 nuove,
  5 riposizionate). Contratto v27.
- **Quesito aperto per il committente (da presentare alla scadenza delle 9:00):** i rilievi Alti dei giri 46–49
  vengono tutti dalla tolleranza del ponte per la prosa intorno al JSON incollato. Il revisore propone in alternativa
  di accettare solo un oggetto JSON completo, al più in un unico blocco ```json, senza testo intorno. Cambia una
  tolleranza voluta: decide il committente.
- **CI rev56 (eb6b083):** 1375/1375 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS
  (macOS al terzo tentativo: i primi due annullati senza runner, 0 passi). Sul commit 6ff334b (solo documenti, codice di
  rev55) il job di test macOS è stato annullato allo stesso modo, senza runner: non è un fallimento dei test.
  Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 50 preparato su questo codice.
- **Audit giro 50 inviato** a ChatGPT il 2026-12-02 alle 23:31 circa, sul commit d129a1d (codice eb6b083 + evidenze CI).
  Allegati `codice.zip` (2 123 809 byte, sha256 1e520fff282002c8…) e `CONTESTO.md` (sha256 bc77485865aa89a3…).
  Conversazione https://chatgpt.com/c/6b109bc4-f88c-83eb-94ff-bbe1ee7c2f60. Prompt identico al giro 49 tranne il numero.

## Audit giro 50 (ChatGPT, commit d129a1d, contratto v27) — esito

- Verdetto 8,7/10 (giro 49: 8,0). **Nessun Critico e nessun Alto** (primo giro così dal 44). 3 Medi: impostazioni
  con campi del tipo sbagliato; JSON valido con ``` nelle stringhe rifiutato; avviso «citazione NON trovata nel
  documento» più forte di quanto verificato. La risposta si era interrotta nel §11: completata su richiesta, con lo
  stesso bilancio. Sintesi: `LAVORI/AUDIT/giro50/RISPOSTA_CHATGPT_SINTESI.md`.
- **Decisione del committente D-086** (02/12, 23:56): opzione C, il ponte accetta solo il JSON o un unico blocco
  ```json con testo intorno senza parentesi. Applicata con le correzioni del giro (D-087). Tabella in
  `LAVORI/AUDIT/giro50/RIMEDIAZIONE.md`; test rossi in `LAVORI/AUDIT/giro50/ROSSO_SU_d129a1d.txt` (39 falliti).
- Suite: 1413 test verdi su Linux. Prove di discriminazione: 547/547 (18 nuove, 21 riposizionate), eseguite a
  lotti per due riavvii dell'ambiente (al secondo `app.js` era rimasto perturbato ed è stato ripristinato dalla copia
  verificata con le impronte; dettagli in `LAVORI/DISCRIMINAZIONE.md`). Contratto v27.
- **CI rev57 (78e47e7):** 1413/1413 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS,
  al primo tentativo. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 51 preparato su questo codice.
- **Audit giro 51 inviato** a ChatGPT il 2026-12-03 alle 02:28 circa, sul commit 499b841 (codice 78e47e7 + evidenze CI).
  Allegati `codice.zip` (2 135 597 byte, sha256 454e9236e78de368…) e `CONTESTO.md` (sha256 622ecdbae5111dc6…).
  Conversazione https://chatgpt.com/c/6b10c557-7050-83eb-87fe-168d36b4a12f. Prompt identico al giro 50 tranne il numero.

## Audit giro 51 (ChatGPT, commit 499b841, contratto v27) — esito

- Verdetto 8,7/10 (come il giro 50). **Secondo giro consecutivo senza Critici e senza Alti.** 3 Medi (nome del modello
  vuoto accettato in lettura; risposta HTTP interrotta come errore imprevisto; copertura «inclusa» quando passava solo
  l'intestazione) e 1 Basso (PDF con pagine sconosciute indicato come «testo unico»). Sintesi:
  `LAVORI/AUDIT/giro51/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 51:** D-088. Tabella in `LAVORI/AUDIT/giro51/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro51/ROSSO_SU_499b841.txt` (10 falliti, 7 verdi protettivi).
- Suite: 1430 test verdi su Linux (eseguita prima delle prove). Prove di discriminazione: 556/556 (9 nuove,
  3 riposizionate). Contratto v27.
- Proposta del revisore che spetta al committente: revocare il consenso a Ollama e spegnere l'assistente quando
  l'indirizzo salvato non è valido (oggi la richiesta si rifiuta all'uso, con il motivo).
- **CI rev58 (cbd9bfb):** 1430/1430 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS,
  al primo tentativo. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 52 preparato su questo codice.
- **Audit giro 52 inviato** a ChatGPT il 2026-12-03 alle 04:05 circa, sul commit f9c53f7 (codice cbd9bfb + evidenze CI).
  Allegati `codice.zip` (2 145 580 byte, sha256 91e380f9afcad175…) e `CONTESTO.md` (sha256 f684edc8ccc18bda…).
  Conversazione https://chatgpt.com/c/6b10dc45-cfc8-83eb-bca7-0fd5a4973f80. Prompt identico al giro 51 tranne il numero.

## Audit giro 52 (ChatGPT, commit f9c53f7, contratto v27) — esito

- Verdetto 8,8/10 (giro 51: 8,7). **Terzo giro consecutivo senza Critici e senza Alti.** 2 Medi (copertura mostrata
  dall'interfaccia diversa da quella inviata all'assistente; indirizzo Ollama con porta, query o frammento non validi
  accettato) e 2 Bassi (limite di caratteri superato dagli a capo fra le pagine; istruzione impossibile nella
  dichiarazione del limite troppo basso). G52-01 e G52-04 erano difetti introdotti dalla mia rimediazione del giro 51.
  Sintesi: `LAVORI/AUDIT/giro52/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 52:** D-089. Tabella in `LAVORI/AUDIT/giro52/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro52/ROSSO_SU_f9c53f7.txt` (12 falliti, 10 verdi di controllo).
- Scelta funzionale lasciata dal revisore al committente: rendere il limite di caratteri per documento modificabile
  dall'interfaccia (non fatto; oggi si cambia solo nel file delle impostazioni).
- Trovato dall'autore durante la rimediazione: i test che non chiedevano la fixture `cartella_dati` scrivevano le
  impostazioni nella cartella reale; un valore lasciato da `test_g52_04` faceva fallire `test_g40_01`. Corretto con
  l'isolamento automatico in `tests/conftest.py`. Le prove complete già avviate sono state fermate e rifatte da capo.
- Suite: 1453 test verdi su Linux. Prove di discriminazione: 567, di cui 11 nuove e 1 riposizionata (esito in
  `LAVORI/DISCRIMINAZIONE.md`).
- **CI rev59 (5982d6b):** 1453/1453 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS,
  al primo tentativo. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 53 preparato su questo codice.
- **Audit giro 53 inviato** a ChatGPT il 2026-12-03 alle 05:45 circa, sul commit 91e77d8 (codice 5982d6b + evidenze CI).
  Allegati `codice.zip` (2 156 481 byte, sha256 0d5f6f13e384c6c0…) e `CONTESTO.md` (sha256 24da773a1331b350…).
  Conversazione https://chatgpt.com/c/6b10f2f7-47c0-83ed-832c-15edefe0d9d7. Prompt identico al giro 52 tranne il numero.

## Audit giro 53 (ChatGPT, commit 91e77d8, contratto v27) — esito

- Verdetto 8,5/10 (giro 52: 8,8). **Quarto giro consecutivo senza Critici e senza Alti.** 3 Medi (percorso
  dell'indirizzo Ollama non controllato; servizio locale estraneo preso per un'istanza del programma; file di blocco
  con porta non valida che blocca l'avvio) e 2 Bassi (messaggio di Ollama non raggiungibile costruito su impostazioni
  rilette; modello del ponte accettato in scrittura e scartato in lettura). Sintesi:
  `LAVORI/AUDIT/giro53/RISPOSTA_CHATGPT_SINTESI.md`.
- Il revisore raccomanda un giro 54, e osserva che dopo 53 iterazioni l'audit statico non sostituisce il collaudo
  operativo (livello C, misure dell'interfaccia, suite eseguita in modo indipendente).
- **Rimediazione del giro 53:** D-090. Tabella in `LAVORI/AUDIT/giro53/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro53/ROSSO_SU_91e77d8.txt` (25 falliti, 12 verdi di controllo).
- Suite: 1491 test verdi su Linux (1453 + 38), eseguita su una copia dell'albero di lavoro con i file perturbabili
  verificati con le impronte, mentre le prove giravano sull'albero. Ora che i test sono isolati, le due esecuzioni
  non si toccano. Prove di discriminazione: 577 (10 nuove, 1 riposizionata, 1 scartata perché non discriminava, con
  il controllo ridondante tolto).
- **CI rev60 (a530f25):** 1491/1491 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS,
  al primo tentativo (l'autotest ora richiede anche nome e versione esatti del programma). Evidenze in
  `LAVORI/CI_EVIDENZE.md`. Audit giro 54 preparato su questo codice.
- **Audit giro 54 inviato** a ChatGPT il 2026-12-03 alle 07:18 circa, sul commit 20d9a10 (codice a530f25 + evidenze CI).
  Allegati `codice.zip` (2 188 419 byte, sha256 93d9f880a113a096…) e `CONTESTO.md` (sha256 237a442f48d2bf0b…).
  Conversazione https://chatgpt.com/c/6b1109a2-5ed0-83eb-85e9-7add84c39f8c. Prompt identico al giro 53 tranne il numero.

## Audit giro 54 (ChatGPT, commit 20d9a10, contratto v27) — esito

- Verdetto 9,3/10 (giro 53: 8,5). **Quinto giro consecutivo senza Critici e senza Alti.** 1 Medio (browser non aperto
  senza alcun messaggio) e 2 Bassi (pulizia mancante se la scrittura del blocco fallisce; 404 di Ollama sempre
  attribuito al modello). Sintesi: `LAVORI/AUDIT/giro54/RISPOSTA_CHATGPT_SINTESI.md`. Il testo integrale della
  risposta non è salvato nel repository: resta nella conversazione.
- Il revisore raccomanda un giro 55 mirato ai tre rilievi e poi il collaudo operativo, non altri giri generalisti.
- **Rimediazione del giro 54:** D-091. Tabella in `LAVORI/AUDIT/giro54/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro54/ROSSO_SU_20d9a10.txt` (7 falliti, 1 verde di controllo).
- Suite: 1499 test verdi su Linux (1491 + 8), su una copia verificata dell'albero. Prove di discriminazione: 583/583
  (6 nuove), esecuzione completa senza il passaggio delle mirate.
- **CI rev61 (0db6dc4):** 1499/1499 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS,
  al primo tentativo. Evidenze in `LAVORI/CI_EVIDENZE.md`.
- **Fermo alle 9:00 come richiesto dal committente** («continua fino a domani mattina alle 9:00 poi fermati»). Il giro
  55 non è stato preparato né inviato: si decide con il committente se continuare.
- **Ripresa alle 9:56** su indicazione del committente («Procedi fino alle 14»). Lettura dell'esecutore, dichiarata:
  si riprende il ciclo dal giro 55 fino alle 14:00, poi fermo e recap; ci si ferma prima se il revisore conferma il
  criterio di arresto.
- **Audit giro 55 inviato** a ChatGPT il 2026-12-03 alle 09:57 circa, sul commit 68456c6 (codice 0db6dc4 + evidenze CI).
  Allegati `codice.zip` (2 198 375 byte, sha256 66d7b8b5e7e99b2a…) e `CONTESTO.md` (sha256 9a796a7fb3039798…).
  Conversazione https://chatgpt.com/c/6b112ee1-c9f8-83eb-9d07-f447d930e4ae. Prompt identico al giro 54 tranne il numero.

## Audit giro 55 (ChatGPT, commit 68456c6, contratto v27) — esito

- Verdetto 8,0/10 provvisorio (giro 54: 9,3), **non ancora idoneo**. **1 Alto** (COMMIT fallito: la transazione
  resta aperta e le operazioni successive sembrano riuscire senza essere salvate; riguarda ogni scrittura) e 1 Basso
  (archivio non chiuso se la costruzione del server fallisce). Il revisore chiede un giro 56. Sintesi:
  `LAVORI/AUDIT/giro55/RISPOSTA_CHATGPT_SINTESI.md`; testo integrale nella conversazione.
- **Rimediazione del giro 55:** D-092. Tabella in `LAVORI/AUDIT/giro55/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro55/ROSSO_SU_68456c6.txt` (4 falliti, 2 verdi: uno protettivo, uno spiegato nella rimediazione).
- Errore di metodo, corretto: avevo modificato il codice durante l'esecuzione completa delle prove. L'esecuzione è
  stata fermata, un file perturbato è stato ripristinato dalla copia verificata, e l'esecuzione è ripartita da capo.
- Suite: 1505 test verdi su Linux (1499 + 6), su una copia verificata dell'albero.
- Prove di discriminazione: 589/589 (6 nuove).
- **CI rev62 (a2701c0):** 1505/1505 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS,
  al primo tentativo. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 56 preparato su questo codice.
- **Audit giro 56 inviato** a ChatGPT il 2026-12-03 alle 11:21 circa, sul commit bdca96c (codice a2701c0 + evidenze CI).
  Allegati `codice.zip` (2 208 180 byte, sha256 fa305a32f897f9f9…) e `CONTESTO.md` (sha256 e98fdb009045c7ff…).
  Conversazione https://chatgpt.com/c/6b11425e-81f0-83eb-914d-87ad3ef8acf1. Prompt identico al giro 55 tranne il numero.

## Audit giro 56 (ChatGPT, commit bdca96c, contratto v27) — esito

- Verdetto 8,7/10 provvisorio (giro 55: 8,0), **non ancora idoneo**. **1 Alto** (transazione orfana leggibile se
  falliscono sia il COMMIT sia il ROLLBACK) e 1 Medio (RELEASE fallito: la parte interna dichiarata fallita veniva
  salvata dal COMMIT esterno). Il revisore chiede di verificare in modo sistematico la macchina a stati delle
  transazioni e un giro 57. Sintesi: `LAVORI/AUDIT/giro56/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 56:** D-093. Tabella in `LAVORI/AUDIT/giro56/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro56/ROSSO_SU_bdca96c.txt` (4 falliti, 4 verdi). G56-02 smentisce una mia affermazione della
  rimediazione del giro 55.
- Suite: 1513 test verdi su Linux (1505 + 8), su una copia verificata dell'albero.
- Riavvio dell'ambiente alle 12:24 durante le prove complete del giro 56: `tutorprova/static/app.js` era rimasto
  perturbato e l'ho ripristinato dalla copia verificata con le impronte (identico a git). Le prove sono riprese dal
  lotto interrotto; i lotti già conclusi restano validi.
- Prove di discriminazione: 594/594 (5 nuove, 1 riposizionata).
- **CI rev63 (f38ab53):** 1513/1513 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS,
  al primo tentativo. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 57 preparato su questo codice.
- **Audit giro 57 inviato** a ChatGPT il 2026-12-03 alle 12:53 circa, sul commit 39cab23 (codice f38ab53 + evidenze CI).
  Allegati `codice.zip` (2 216 047 byte, sha256 9a0d00ce5e8b7e66…) e `CONTESTO.md` (sha256 04e73c23815388d5…).
  Conversazione https://chatgpt.com/c/6b115819-d0ec-83ed-b28a-db627c83dfea. Prompt identico al giro 56 tranne il numero.

## Audit giro 57 (ChatGPT, commit 39cab23, contratto v27) — esito, NON ancora rimediato

- Verdetto 9,0/10 (giro 56: 8,7). **Zero Critici e zero Alti.** 2 Medi:
  - G57-01: transazione annullata da SQLite stesso (database pieno, I/O) mentre il programma la crede attiva; le
    scritture successive restano salvate. Riprodotto dall'autore a mano.
  - G57-02: il messaggio di recupero dell'archivio non arriva all'utente.
  Sintesi: `LAVORI/AUDIT/giro57/RISPOSTA_CHATGPT_SINTESI.md`.
- **Fermo alle 14:00** come richiesto dal committente («Procedi fino alle 14»). La rimediazione del giro 57 non è
  iniziata nel codice: nessun commit o prova lasciati a metà. Correzione prevista descritta nella sintesi.
- **Ripresa alle 14:11** su indicazione del committente («Vai avanti fino alle 18. Tutti i cicli che entrano»):
  rimediazione del giro 57 e cicli successivi fino alle 18:00, poi fermo e recap.
- **Rimediazione del giro 57** (ripresa alle 14:11): D-094. Tabella in `LAVORI/AUDIT/giro57/RIMEDIAZIONE.md`. Test
  rossi in `LAVORI/AUDIT/giro57/ROSSO_SU_39cab23.txt` (6 falliti, 2 verdi; per tre test la ragione sul congelato
  comprende la classe mancante, e la discriminazione è nelle prove).
- Suite: 1521 test verdi su Linux (1513 + 8), su una copia verificata dell'albero.
- Prove di discriminazione: 599/599 (6 nuove, 4 riposizionate, 1 tolta perché resa equivalente dalla regola unica).
- **CI rev64 (41c337b):** 1521/1521 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS,
  al primo tentativo. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 58 preparato su questo codice.
- **Audit giro 58 inviato** a ChatGPT il 2026-12-03 alle 15:11 circa, sul commit 0cf3767 (codice 41c337b + evidenze CI).
  Allegati `codice.zip` (2 226 184 byte, sha256 17b8ab7a8d1da715…) e `CONTESTO.md` (sha256 8e6334cbc2315670…).
  Conversazione https://chatgpt.com/c/6b117874-7058-83eb-8bfe-085285585fb7. Prompt identico al giro 57 tranne il numero.

## Audit giro 58 (ChatGPT, commit 0cf3767, contratto v27) — esito

- Verdetto 9,0/10 (come il giro 57). **Zero Critici e zero Alti** (secondo giro consecutivo). 2 Medi (errore del
  database attribuito al file di scambio; chiave API precedente che torna al riavvio) e 1 Basso (registro dichiarato
  scritto senza esserlo). Sintesi: `LAVORI/AUDIT/giro58/RISPOSTA_CHATGPT_SINTESI.md`.
- **Rimediazione del giro 58:** D-095. Tabella in `LAVORI/AUDIT/giro58/RIMEDIAZIONE.md`. Test rossi in
  `LAVORI/AUDIT/giro58/ROSSO_SU_0cf3767.txt` (9 falliti, 3 verdi di controllo).
- Suite: 1533 test verdi su Linux (1521 + 12), su una copia verificata dell'albero.
- Prove di discriminazione: 606/606 (7 nuove, 1 riposizionata, 2 corrette nella ragione attesa).
- **CI rev65 (423a5fa):** 1533/1533 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS.
  Job macOS annullati senza passi (nessun runner) e rilanciati: test al terzo tentativo, eseguibile al secondo.
  Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 59 preparato su questo codice.
- **Audit giro 59 inviato** a ChatGPT il 2026-12-03 alle 17:05 circa, sul commit b63f72d (codice 423a5fa + evidenze CI).
  Allegati `codice.zip` (2 238 242 byte, sha256 5d705f339d3ab47d…) e `CONTESTO.md` (sha256 48692da2b067aa4b…).
  Conversazione https://chatgpt.com/c/6b119316-67c4-83ed-af3f-7258ef07b20e. Prompt identico al giro 58 tranne il numero.

## Audit giro 59 (ChatGPT, commit b63f72d, contratto v27) — esito, NON ancora rimediato

- Verdetto 8,0/10 (giro 58: 9,0). 1 Alto condizionato (backend di `keyring` non sicuro accettato senza controllo),
  1 Medio (salvataggio della chiave dichiarato persistente con un backend che non conserva nulla: riprodotto
  dall'autore con il backend nullo) e 1 Basso (chiave precedente dichiarata rimasta senza poterlo accertare). Sintesi:
  `LAVORI/AUDIT/giro59/RISPOSTA_CHATGPT_SINTESI.md`.
- **Fermo alle 18:00** come richiesto dal committente. La rimediazione del giro 59 non è iniziata nel codice: nessun
  commit o prova lasciati a metà. Correzione prevista descritta nella sintesi.
- **Ripresa alle 17:40**: il committente sceglie l'opzione A (correggere il giro 59 e fare un giro 60 di conferma,
  blocco di circa 2 ore). Il promemoria delle 18:00 è superato da questa scelta.
- **Rimediazione del giro 59** (ripresa alle 17:40, opzione A): D-096. Tabella in
  `LAVORI/AUDIT/giro59/RIMEDIAZIONE.md`. Test rossi in `LAVORI/AUDIT/giro59/ROSSO_SU_b63f72d.txt` (6 su 6 falliti;
  per tre la ragione sul congelato comprende la funzione mancante, e la discriminazione è nelle prove). G59-03 era un
  difetto della mia correzione G58-02.
- Suite: 1539 test verdi su Linux (1533 + 6), su una copia verificata dell'albero.
- Prove di discriminazione: 612/612 (6 nuove, 2 riposizionate).
- **CI rev66 (64acd3c):** 1539/1539 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS
  (macOS al secondo tentativo, primo annullato senza runner). Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 60
  preparato su questo codice.
- **Audit giro 60 inviato** a ChatGPT il 2026-12-03 alle 18:52 circa, sul commit 5b5f478 (codice 64acd3c + evidenze CI).
  Allegati `codice.zip` (2 247 497 byte, sha256 0692935839fadee3…) e `CONTESTO.md` (sha256 12dd08af90ca714e…).
  Conversazione https://chatgpt.com/c/6b11ac40-23b8-83eb-ada4-4d5424aae6eb. Prompt identico al giro 59 tranne il numero.

## Audit giro 60 (ChatGPT, commit 5b5f478, contratto v27) — esito, NON ancora rimediato

- Verdetto 8,5/10 (giro 59: 8,0). 1 Alto condizionato (con il portachiavi non raggiungibile, la chiave precedente non
  è verificata né eliminata e l'eliminazione risulta riuscita) e 1 Basso (chiave di sola sessione mostrata come
  salvata). Sintesi: `LAVORI/AUDIT/giro60/RISPOSTA_CHATGPT_SINTESI.md`.
- **Fine del blocco** scelto alle 17:40 (opzione A). La rimediazione del giro 60 non è iniziata nel codice: nessun
  commit o prova lasciati a metà.
- **Ripresa alle 22:58 del 3 dicembre** su indicazione del committente («vai avanti con i giri fino a domani alle 14
  orario di Roma»): rimediazione del giro 60 e giri successivi fino alle 14:00 del 4 dicembre, poi fermo e recap.

## Rimediazione del giro 60 (rev67) — 2026-12-03, dalle 22:58

- G60-01 (Alto condizionato) e G60-02 (Basso) corretti: D-097, `LAVORI/AUDIT/giro60/RIMEDIAZIONE.md`.
- Test nuovi: 8 in `tests/test_giro60.py`, 3 in `tests/test_ui.py`; 9 rossi su 5b5f478 per la ragione attesa, 2
  protettivi verdi (`LAVORI/AUDIT/giro60/ROSSO_SU_5b5f478.txt`). 3 test dell'interfaccia esistenti aggiornati:
  confermavano la frase inesatta di G60-02.
- Suite: 1550/1550 verdi su Linux (1539 + 11), su una copia verificata dell'albero.
- Prove di discriminazione: 619/619 (7 nuove, 2 riposizionate), dalle 23:08 alle 23:57; impronte dei 22 file
  perturbabili coincidenti prima e dopo.
- **CI rev67 (2bc5ca8):** 1550/1550 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS,
  tutti al primo tentativo. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 61 preparato su questo codice.
- **Audit giro 61 inviato** a ChatGPT il 2026-12-04 alle 00:13 circa, sul commit 351b5af (codice 2bc5ca8 + evidenze CI).
  Allegati `codice.zip` (2 258 955 byte, sha256 13f2b0f84247103d…) e `CONTESTO.md` (sha256 97233b2573f6c9d1…).
  Conversazione https://chatgpt.com/c/6b11f750-5bbc-83ed-a0f7-27997816875b. Prompt identico al giro 60 tranne il numero.

## Audit giro 61 (ChatGPT, commit 351b5af) — esito e rimediazione (rev68)

- Verdetto 8,5/10 (giro 60: 8,5). 2 Alti condizionati, 0 Medi, 0 Bassi. Sintesi:
  `LAVORI/AUDIT/giro61/RISPOSTA_CHATGPT_SINTESI.md`.
- Rimediazione: D-098, `LAVORI/AUDIT/giro61/RIMEDIAZIONE.md`. Test nuovi: 8 in `tests/test_giro61.py`, 3 in
  `tests/test_ui.py`; su 351b5af 9 rossi per la ragione attesa e 2 protettivi verdi. Aggiornato il test
  d'interfaccia G60-01 (si aspettava la forma di G61-02), anch'esso rosso su 351b5af.
- Suite: 1561/1561 verdi su Linux (1550 + 11), su una copia verificata dell'albero.
- Prove di discriminazione: 626/626 (7 nuove, 4 riposizionate), dalle 00:35 alle 01:26; impronte dei 22 file
  perturbabili coincidenti prima e dopo.
- **CI rev68 (0d68e25):** 1561/1561 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS,
  tutti al primo tentativo. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 62 preparato su questo codice.
- **Audit giro 62 inviato** a ChatGPT il 2026-12-04 alle 01:50 circa, sul commit 2728a7a (codice 0d68e25 + evidenze CI).
  Allegati `codice.zip` (2 270 384 byte, sha256 b96a0ca18c5bbddd…) e `CONTESTO.md` (sha256 f9b99960c924982d…).
  Conversazione https://chatgpt.com/c/6b120e38-baa4-83eb-92b9-c29b99b32bac. Prompt identico al giro 61 tranne il numero.

## Audit giro 62 (ChatGPT, commit 2728a7a) — esito e rimediazione (rev69)

- Verdetto 8,5/10. 1 Alto condizionato (eliminazione fallita: la chiave salvata in precedenza diventava quella in
  uso; interfaccia non riletta). Sintesi: `LAVORI/AUDIT/giro62/RISPOSTA_CHATGPT_SINTESI.md`.
- Rimediazione: D-099, `LAVORI/AUDIT/giro62/RIMEDIAZIONE.md`. Test nuovi: 5 in `tests/test_giro62.py` (4
  funzioni, una su due casi), 1 in `tests/test_ui.py`; su 2728a7a 4 rossi per la ragione attesa, 2 protettivi verdi.
- Suite: 1567/1567 verdi su Linux (1561 + 6), su una copia verificata dell'albero.
- Prove di discriminazione: 631/631 (5 nuove), dalle 02:11 alle 02:52; impronte dei 22 file perturbabili coincidenti
  prima e dopo.
- **CI rev69 (633756b):** 1567/1567 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS,
  tutti al primo tentativo. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 63 preparato su questo codice.
- **Audit giro 63 inviato** a ChatGPT il 2026-12-04 alle 03:07 circa, sul commit 369d47b (codice 633756b + evidenze CI).
  Allegati `codice.zip` (2 279 159 byte, sha256 9edc087c7ee3e630…) e `CONTESTO.md` (sha256 59398aa734740fbe…).
  Conversazione https://chatgpt.com/c/6b122027-5e38-83ed-b604-79258643f6d7. Prompt identico al giro 62 tranne il numero.

## Audit giro 63 (ChatGPT, commit 369d47b) — esito e rimediazione (rev70)

- Verdetto 9,0/10 (giro 62: 8,5). 1 Alto condizionato (eliminazione da un portachiavi composto). Sintesi:
  `LAVORI/AUDIT/giro63/RISPOSTA_CHATGPT_SINTESI.md`.
- Rimediazione: D-100, `LAVORI/AUDIT/giro63/RIMEDIAZIONE.md`. Test nuovi: 5 in `tests/test_giro63.py`; su 369d47b
  4 rossi per la ragione attesa, 1 protettivo verde.
- Suite: 1572/1572 verdi su Linux (1567 + 5), su una copia verificata dell'albero.
- Prove di discriminazione: 635/635 (4 nuove), dalle 03:26 alle 04:08; impronte dei 22 file perturbabili coincidenti
  prima e dopo.
- **CI rev70 (0092699):** 1572/1572 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS,
  tutti al primo tentativo. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 64 preparato su questo codice.
- **Audit giro 64 inviato** a ChatGPT il 2026-12-04 alle 04:27 circa, sul commit 87697b7 (codice 0092699 + evidenze CI).
  Allegati `codice.zip` (2 286 645 byte, sha256 c35d6a309d8e7f8a…) e `CONTESTO.md` (sha256 f4c86d92fd31b8d4…).
  Conversazione https://chatgpt.com/c/6b1232ef-83ac-83ea-aafd-f3e079113b61. Prompt identico al giro 63 tranne il numero.

## Audit giro 64 (ChatGPT, commit 87697b7) — esito e rimediazione (rev71)

- Verdetto 8,5/10 (giro 63: 9,0). 1 Alto condizionato: la correzione del giro 63 era inattiva in produzione (`_kr()`
  restituiva il modulo keyring); errore mio di strato di test. Sintesi: `LAVORI/AUDIT/giro64/RISPOSTA_CHATGPT_SINTESI.md`.
- Rimediazione: D-101, `LAVORI/AUDIT/giro64/RIMEDIAZIONE.md`. Test nuovi: 4 in `tests/test_giro63.py` (sezione
  G64-01, percorso reale); su 87697b7 3 rossi per la ragione attesa, 1 protettivo verde.
- Suite: 1576/1576 verdi su Linux (1572 + 4), su una copia verificata dell'albero.
- Alle 05:08 circa l'ambiente si è riavviato durante il lotto 5 delle prove: una prova ha lasciato perturbato
  `tutorprova/scambio.py`. Ripristinato dalla copia verificata (`sha256sum -c` di nuovo coincidente), lotto 5
  rieseguito da capo; i lotti 0–4 erano completi.
- Prove di discriminazione: 638/638 (3 nuove), dalle 04:46 alle 05:45 (con la ripresa descritta sopra); impronte dei
  22 file perturbabili coincidenti prima e dopo.
- **CI rev71 (297ef97):** 1576/1576 su ubuntu, macOS e windows (secondo tentativo: al primo il job ubuntu era fermo
  nell'installazione di Chromium, annullato e rilanciato); eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS al
  primo tentativo. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 65 preparato su questo codice.
- **Audit giro 65 inviato** a ChatGPT il 2026-12-04 alle 06:12 circa, sul commit d6e1314 (codice 297ef97 + evidenze CI).
  Allegati `codice.zip` (2 292 910 byte, sha256 e75b3769fa307293…) e `CONTESTO.md` (sha256 bb2aaab3aefbd129…).
  Conversazione https://chatgpt.com/c/6b124bbb-9db8-83ed-93af-a177828e9d3e. Prompt identico al giro 64 tranne il numero.

## Audit giro 65 (ChatGPT, commit d6e1314) — esito e rimediazione (rev72)

- Verdetto 8,5/10. 1 Alto condizionato (salvataggio riuscito con una chiave precedente in un altro componente del
  portachiavi composto). Sintesi: `LAVORI/AUDIT/giro65/RISPOSTA_CHATGPT_SINTESI.md`.
- Rimediazione: D-102, `LAVORI/AUDIT/giro65/RIMEDIAZIONE.md`. Test nuovi: 4 in `tests/test_giro63.py` (sezione
  G65-01, percorso reale); su d6e1314 3 rossi per la ragione attesa, 1 protettivo verde.
- Suite: 1580/1580 verdi su Linux (1576 + 4), su una copia verificata dell'albero.
- Prove di discriminazione: 642/642 (4 nuove, 1 riposizionata), dalle 06:33 alle 07:28; impronte dei 22 file
  perturbabili coincidenti prima e dopo.
- **CI rev72 (57f2998):** 1580/1580 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS,
  tutti al primo tentativo. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 66 preparato su questo codice.
- **Audit giro 66 inviato** a ChatGPT il 2026-12-04 alle 07:45 circa, sul commit 1aabaf8 (codice 57f2998 + evidenze CI).
  Allegati `codice.zip` (2 297 981 byte, sha256 1a05817c8f72fde4…) e `CONTESTO.md` (sha256 9a00c53f61eb3c13…).
  Conversazione https://chatgpt.com/c/6b12612d-d154-83eb-969d-610f73fafc68. Prompt identico al giro 65 tranne il numero.
  Nota: la finestra del browser era più bassa e il primo clic non ha inviato; dopo il secondo la scheda è finita per un
  momento sulla pagina «Utilizzo» delle impostazioni di ChatGPT (solo lettura, nulla modificato); tornando alla
  conversazione il messaggio risultava inviato una sola volta, con gli allegati.

## Audit giro 66 (ChatGPT, commit 1aabaf8) — esito e rimediazione (rev73)

- Verdetto 9,0/10. 1 Alto condizionato (salvataggio fallito: uscite anticipate sull'aggregato nel portachiavi
  composto). Sintesi: `LAVORI/AUDIT/giro66/RISPOSTA_CHATGPT_SINTESI.md`.
- Rimediazione: D-103, `LAVORI/AUDIT/giro66/RIMEDIAZIONE.md`. Test nuovi: 4 in `tests/test_giro63.py` (sezione
  G66-01, percorso reale); su 1aabaf8 3 rossi per la ragione attesa, 1 protettivo verde.
- Suite: 1584/1584 verdi su Linux (1580 + 4), su una copia verificata dell'albero.
- Prove di discriminazione: 645/645 (3 nuove, 4 riposizionate), dalle 08:05 alle 08:59; impronte dei 22 file
  perturbabili coincidenti prima e dopo.
- **CI rev73 (73122e8):** 1584/1584 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS,
  tutti al primo tentativo. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 67 preparato su questo codice.
- **Audit giro 67 inviato** a ChatGPT il 2026-12-04 alle 09:11 circa, sul commit b98abfa (codice 73122e8 + evidenze CI).
  Allegati `codice.zip` (2 302 776 byte, sha256 b4301d0f819a39df…) e `CONTESTO.md` (sha256 f834f3d49178c501…).
  Conversazione https://chatgpt.com/c/6b127587-35f4-83eb-81cd-b2f4a3699c78. Prompt identico al giro 66 tranne il numero.
  Da questo giro il pulsante di invio si individua per nome («Invia») e non per coordinate.

## Audit giro 67 (ChatGPT, commit b98abfa) — esito e rimediazione (rev74)

- Verdetto 8,5/10. 1 Alto condizionato (verifica finale dell'eliminazione sull'aggregato) e 1 Medio (due prove del
  collaudo di livello C contro D-054/D-058/D-078). Sintesi: `LAVORI/AUDIT/giro67/RISPOSTA_CHATGPT_SINTESI.md`.
- Rimediazione: D-104, `LAVORI/AUDIT/giro67/RIMEDIAZIONE.md`. Test nuovi: 4 in `tests/test_giro67.py`; su b98abfa 3
  rossi per la ragione attesa, 1 protettivo verde.
- Suite: 1588/1588 verdi su Linux (1584 + 4), su una copia verificata dell'albero.
- Prove di discriminazione: 648/648 (3 nuove, 1 riposizionata), dalle 09:31 alle 10:26; impronte dei 23 file
  perturbabili coincidenti prima e dopo.
- **CI rev74 (2e0ac2e):** 1588/1588 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS,
  tutti al primo tentativo. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro 68 preparato su questo codice.
- **Audit giro 68 inviato** a ChatGPT il 2026-12-04 alle 10:39 circa, sul commit 713d0b5 (codice 2e0ac2e + evidenze CI).
  Allegati `codice.zip` (2 308 980 byte, sha256 aefe232bc5a5268b…) e `CONTESTO.md` (sha256 5fc35f5631b4a4a7…).
  Conversazione https://chatgpt.com/c/6b128a2f-7430-83eb-b55b-b825c13e7ddb. Prompt identico al giro 67 tranne il numero.

## Audit giro 68 (ChatGPT, commit 713d0b5) — esito e rimediazione (rev75)

- Verdetto 8,5/10. 1 Alto condizionato (stato «assente» con una chiave in un altro componente), 2 Medi
  (impostazioni: errore di scrittura grezzo; collaudo G4 con Gemini gratuito), 1 Basso (collaudo H33). Sintesi:
  `LAVORI/AUDIT/giro68/RISPOSTA_CHATGPT_SINTESI.md`.
- Rimediazione: D-105, `LAVORI/AUDIT/giro68/RIMEDIAZIONE.md`. Test nuovi: 7 in `tests/test_giro68.py`, 1 in
  `tests/test_ui.py`; su 713d0b5 5 rossi per la ragione attesa, 2 protettivi verdi (il test del portachiavi neutro
  è stato aggiunto dopo l'esecuzione sul commit congelato). Trovato da me: test dell'interfaccia dipendenti
  dall'ordine di esecuzione (portachiavi attivo casuale) → portachiavi neutro in `conftest.py`.
- Suite: 1596/1596 verdi su Linux (1588 + 8), su una copia verificata dell'albero.
- Prove di discriminazione: 655/655 (7 nuove, 4 riposizionate), dalle 11:04 alle 12:06; impronte dei 23 file
  perturbabili coincidenti prima e dopo.
- **CI rev75 (4e774c3):** 1596/1596 su ubuntu, macOS e windows al secondo tentativo. Al primo, 1 test fallito su
  windows (`test_g8_02…`: server di prova locale «non raggiungibile»), causa non indagata, verde rilanciando con lo
  stesso commit. Eseguibili con `AUTOTEST OK 0.1.0` al primo tentativo. Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit giro
  69 preparato su questo codice.
- **Audit giro 69 inviato** a ChatGPT il 2026-12-04 alle 12:25 circa, sul commit 7d79d8c (codice 4e774c3 + evidenze CI).
  Allegati `codice.zip` (2 320 779 byte, sha256 266a31e865cbec48…) e `CONTESTO.md` (sha256 f4366f4d8dcee8e5…).
  Conversazione https://chatgpt.com/c/6b12a31f-0aec-83ed-8e8b-07a46c236c71. Prompt identico al giro 68 tranne il numero.

## Audit giro 69 (ChatGPT, commit 7d79d8c) — esito, NON ancora rimediato

- Verdetto 8,8/10. **0 Critici, 0 Alti**, 2 Medi (G69-01 stato della chiave con caratteri non ammessi; G69-02
  preparazione della cartella dei dati fuori dalla gestione degli errori), 1 Basso (G69-03 avviso privacy di Ollama).
  Rilievi verificati sul codice; controllo E1 fatto. Sintesi e arbitrato: `LAVORI/AUDIT/giro69/RISPOSTA_CHATGPT_SINTESI.md`.
- **Fine del blocco** iniziato alle 22:58 del 3 dicembre: alle 12:45 un altro ciclo completo non entrava prima delle
  14:00. Nessun commit o prova lasciati a metà; codice fermo a rev75 (4e774c3).

## Decisione del committente — 2026-12-04, 14:16

- Massimo sceglie l'**opzione A**: correggere i 3 rilievi del giro 69 (G69-01, G69-02, G69-03) e fare un giro 70 di
  conferma.

## Rimediazione del giro 69 (rev76) — 2026-12-04, dalle 14:16

- G69-01, G69-02, G69-03 corretti: D-106, `LAVORI/AUDIT/giro69/RIMEDIAZIONE.md`. Test nuovi: 5 in
  `tests/test_giro69.py`, 2 in `tests/test_ui.py`; su 7d79d8c 6 rossi (4 per il comportamento, 2 per il campo nuovo
  del contratto), 1 protettivo verde.
- Durante le prove complete ho trovato un errore mio (registro e file del blocco d'avvio intercettavano solo `OSError`,
  ora la cartella rotta dà `ErroreDominio`): prove fermate, file ripristinati e verificati, correzione e 2 test in più,
  prove rifatte da capo. Dettagli nella rimediazione.
- Suite sulla copia, in parallelo alle prove complete (che eseguono anch'esse test dell'interfaccia): **non verde**.
  Primo passaggio: 1602 verdi, 1 fallito e 1 errore (`test_g27_03…`, timeout di 30 s su un pulsante). Secondo
  passaggio: 1604 verdi, 1 fallito (`test_g48_04…`). I due test passano da soli (`test_g48_04` una volta è fallito
  anche da solo, poi è passato 7 volte di fila) e l'intero `test_ui.py` è passato (113/113). Ipotesi, non provata: il
  carico delle prove in parallelo. La suite completa la rieseguo a prove finite, senza nulla in parallelo, prima del
  commit.
- Prove di discriminazione: 662/662 (7 nuove, 3 riposizionate), dalle 14:23 alle 15:22. G61-02-sessione non ha
  discriminato nell'esecuzione completa (ancora finita sul ramo nuovo): riposizionata e rieseguita da sola, discrimina.
  Impronte dei 23 file perturbabili coincidenti prima e dopo.
- Suite completa a prove finite, senza nulla in parallelo: **1605/1605 verdi** (1596 + 9).
- **CI rev76 (eb8595e):** 1605/1605 su ubuntu, macOS e windows al primo tentativo; eseguibili con `AUTOTEST OK 0.1.0`
  (macOS al secondo tentativo: job annullato senza runner, rilanciato). Evidenze in `LAVORI/CI_EVIDENZE.md`. Audit
  giro 70 (conferma) preparato su questo codice.
- **Audit giro 70 (conferma) inviato** a ChatGPT il 2026-12-04 alle 15:57 circa, sul commit 6eb703c (codice eb8595e +
  evidenze CI). Allegati `codice.zip` (2 332 356 byte, sha256 933d8311229a6247…) e `CONTESTO.md` (sha256
  83f49e090704a374…). Conversazione https://chatgpt.com/c/6b12d4c5-a378-83ed-9f60-776b958bb2ca. Prompt identico al giro 69
  tranne il numero.

## Audit giro 70 (conferma; ChatGPT, commit 6eb703c) — esito e chiusura (rev77)

- Verdetto 9,0/10. **0 Critici, 0 Alti, 0 Medi**, 2 Bassi oggettivi (G70-01 spiegazione dell'errore di cartella;
  G70-02 test della privacy di Ollama debole). Sintesi: `LAVORI/AUDIT/giro70/RISPOSTA_CHATGPT_SINTESI.md`.
- Chiusi entrambi: D-107, `LAVORI/AUDIT/giro70/RIMEDIAZIONE.md`. Test: 3 nuovi (parametrici) in `tests/test_giro69.py`,
  due test rafforzati. Prove: 2 nuove, 1 riposizionata, 664 in tutto. Nessun altro giro di audit dopo questa correzione.
- Prove di discriminazione: 664/664, dalle 16:16 alle 17:17; impronte coincidenti. Suite completa a prove finite,
  senza nulla in parallelo: **1608/1608 verdi** (1605 + 3).
- **CI rev77 (aa9b4f4):** 1608/1608 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS,
  tutti al primo tentativo. Evidenze in `LAVORI/CI_EVIDENZE.md`.
- **Criterio di arresto raggiunto:** zero Critici e zero Alti nei giri 69 e 70; i Medi (2) e i Bassi (3) dei due giri
  chiusi. Nessun giro di audit dopo la correzione dei due Bassi del giro 70. Restano: collaudo di livello C e le
  decisioni del committente (merge su main e release, nome, licenza, Gemini, firma degli eseguibili).

## Decisione del committente — 2026-12-04, 18:27

- Massimo non è al PC e chiede se hanno senso altri giri; se sì, ottimizzati. Regola che ho proposto e applico:
  un giro 71 di conferma su rev77. Se non trova Critici né Alti: correggo eventuali Medi e Bassi, nessun altro giro,
  stop (collaudo di livello C domani). Se trova un Alto: correzione e un solo giro 72. Limite: entro le 8:00 del
  5 dicembre, senza lasciare nulla a metà.
- **Audit giro 71 inviato** a ChatGPT il 2026-12-04 alle 18:29 circa, sul commit 03ae03c (codice aa9b4f4 + evidenze CI).
  Allegati `codice.zip` (2 337 460 byte, sha256 974ea63b558359e6…) e `CONTESTO.md` (sha256 01ca04e8050de55e…).
  Conversazione https://chatgpt.com/c/6b12f853-1f4c-83ed-8f64-3b7a99ac71ba. Prompt identico al giro 70 tranne il numero.

## Audit giro 71 (ChatGPT, commit 03ae03c) — esito e chiusura (rev78)

- Verdetto 9,0/10. **0 Critici, 0 Alti**, 1 Medio (G71-03), 2 Bassi (G71-01, G71-02). Terzo giro consecutivo senza
  Alti. Sintesi: `LAVORI/AUDIT/giro71/RISPOSTA_CHATGPT_SINTESI.md`.
- Per la regola delle 18:27: corretti tutti e tre, senza altri giri. D-108, `LAVORI/AUDIT/giro71/RIMEDIAZIONE.md`.
  Test nuovi: 7 esecuzioni in `tests/test_giro71.py` (6 rosse su 03ae03c, 1 protettiva verde). Trovato da me: stessa
  forma nelle esportazioni Excel e calendario, corretta.
- Prove di discriminazione: 670/670 (6 nuove), dalle 18:49 alle 19:46; impronte coincidenti. Suite completa a prove finite,
  senza nulla in parallelo: **1615/1615 verdi** (1608 + 7).
- **CI rev78 (10f06eb): fallita su Windows** (1 test su 1615: `test_g71_02_file_piu_a_monte_del_percorso`). Su
  Windows il file nel percorso dà `EEXIST`, non `ENOTDIR`: la mia correzione di G71-02 valeva solo su Linux e macOS.
  Rifatta senza dipendere dal codice d'errore (si cerca l'elemento che è un file), con un test che simula Windows.
  Prove complete rifatte da capo (dalle 20:02) per rev79. Eseguibili di rev78 verdi (Windows e macOS).
- Prove di discriminazione: 671/671, dalle 20:02 alle 21:03; impronte coincidenti. Suite completa a prove finite,
  senza nulla in parallelo: **1617/1617 verdi** (1615 + 2).
- **CI rev79 (2f0d828):** 1617/1617 su ubuntu, macOS e windows; eseguibili con `AUTOTEST OK 0.1.0` su Windows e macOS,
  tutti al primo tentativo. Evidenze in `LAVORI/CI_EVIDENZE.md`.
- **Fine dei giri (regola delle 18:27).** Criterio di arresto: zero Critici e zero Alti nei giri 69, 70 e 71; tutti i
  Medi e i Bassi dei tre giri chiusi. Nessun audit dopo la correzione del giro 71. Prossimo passo: collaudo di livello C
  (Massimo, 5 dicembre).

## Decisione del committente — 2026-12-05, 12:05

- Massimo sceglie l'opzione A per il collaudo: dividere la lista. Le righe meccaniche le esegue Codex sul suo PC
  Windows come **livello B** (esito registrato, non vale come occhio umano); le righe di giudizio restano a lui
  (**livello C**). Classificazione e mandato per Codex preparati da me.
- Preparati: `docs/COLLAUDO_RIPARTIZIONE.md` (69 righe a Codex su Windows, 8 righe + un giudizio a Massimo,
  colonna macOS a Massimo o aperta), `LAVORI/COLLAUDO_B_CODEX/INCARICO.md` (mandato autosufficiente) e la
  sezione K del protocollo (K1–K6: portachiavi reale, portachiavi bloccato su Mac, avviso Ollama, cartella
  `documenti` sostituita da un file, chiave con spazio). **Il collaudo non è ancora stato eseguito**: né la
  parte B né la parte C.

## Collaudo B — 5/12/2026, pomeriggio

- Codex ha eseguito 47 righe su 69 (A1–H16) sull'eseguibile del run 47513198121 (commit 73a22d2, SHA-256 coincidente),
  poi si è fermato per il limite del suo piano. Riprende da H17 dopo le 17:16.
- Arbitrato delle righe dubbie: `LAVORI/COLLAUDO_B_CODEX/ARBITRATO_PARZIALE.md`. Nessun difetto con rischio per i dati;
  una lacuna funzionale (G7), corretta con D-109; sei righe del protocollo da aggiornare, in attesa di decisione.
- Dopo D-109 vanno ripetute G7 e K4 sul nuovo eseguibile.

## Collaudo B — chiuso il 6/12/2026 (controllo delle 03:00)

- Codex ha finito alle 01:14: 69/69 righe eseguite più G7 e K4 ripetute su 2222aec. Esito di Codex: 55 superate,
  9 non superate, 5 parziali; ripetizioni 2/2. Consegna copiata in `LAVORI/COLLAUDO_B_CODEX/consegna_codex/`.
- Arbitrato finale in `LAVORI/COLLAUDO_B_CODEX/ARBITRATO.md`: **nessun difetto del programma** oltre a G7, già corretto
  con D-109. Le altre righe fallite dipendono da esiti attesi non aggiornati nel protocollo o da limiti del collaudo.
- **Non verificate a livello B:** A3 (scheda del browser), H30 (stato intermedio, solo livello A), K5 (finestra del
  messaggio), H10 (causa del primo esito diverso).
- In attesa di Massimo: 4 quesiti (H9; etichetta di C5; testi attesi del protocollo; A3 e K5 nella sua lista) e la parte C
  (8 righe più il giudizio d'insieme, sull'eseguibile 2222aec). Colonna macOS aperta.
- 6/12, 11:36 — Quesito 1 (H9): Massimo sceglie di riscriverla (D-110). Nuova riga nel protocollo, test di livello A
  `test_collaudo_h9_…` con prova di discriminazione CH9-anno-attuale (discrimina); suite 1620 passed. **La nuova H9 non è
  ancora stata eseguita** sul programma vero.
- 6/12, 11:51 — Quesito 2 (C5): filtro rinominato «Solo quelli che aggiorno io» (D-111). Test nuovo e 3 test allineati,
  prove CC5-etichetta e CC5-scuola (discriminano), suite 1621 passed. Da ripetere sul nuovo eseguibile: C5, H27, H9.
- 6/12, 12:22 — Quesito 3: aggiornati gli esiti attesi di C1, C5, D5, E3-bis, H12 e H17, ciascuno con una nota (D-112).
- 6/12, 12:24 — Quesito 4: A3 (scheda del browser) e K5 (finestra di errore) passano alla lista di livello C di Massimo,
  con i passi scritti in `docs/COLLAUDO_RIPARTIZIONE.md`.
- 6/12, 12:39 — Ripetizioni H9, C5, H27 sull'eseguibile 752b7c3: **non eseguite**. Windows ha bloccato l'eseguibile non
  firmato (WinError 4551, CodeIntegrity 3033/3077; probabilmente Smart App Control). Le versioni precedenti erano partite.
  Emerge un tema di firma del codice per la distribuzione su Windows, da decidere.
- 6/12, 13:30 — H9, C5, H27 ripetute **dai sorgenti** (codice identico a 752b7c3): tutte conformi. Non provati
  l'eseguibile compilato (bloccato perché non firmato) e il cambio d'anno dall'interfaccia. Collaudo B: nessuna riga
  aperta per difetti del programma. Restano la parte C di Massimo, la colonna macOS e la decisione sulla firma del codice.
- 6–7/12 — Collaudo C di Massimo su Windows, eseguibile 2222aec (differisce da 752b7c3 solo per il nome del filtro),
  nell'installazione normale (`%APPDATA%\TutorProva`, da mettere in quarantena prima dell'uso reale). Superate B3 (cartella
  Google Drive), F1, F2, H19; giudizio d'insieme: testi chiari. L'eseguibile 2222aec si avvia, il 752b7c3 no: Windows decide
  file per file. Restano da fare G2, G4, G5, A3-scheda, K5 (A2 rinviata alla versione distribuita).
- 7/12, 01:12 — Collaudo C: G2 superata. Nel collaudo è emerso che una scadenza fuori dall'anno scolastico (modulo del
  2025/26 riusato dalla scuola) entrava senza segnali. Corretto con D-113: avviso, non blocco, in proposta, modulo e
  Scadenzario. 2 test, 5 prove (CG2-*, tutte discriminano), suite 1623 passed. Nuova riga K7 nel protocollo, da eseguire
  sul nuovo eseguibile o dai sorgenti.

## Osservazioni di Massimo da controllare (8/12/2026, 09:29)

1. **Nessun riferimento al Mattei nella versione generale del programma.** Primo controllo (8/12): `grep` di «mattei»,
   «rosignano», «tramontani» su tutto il repository (codice, pacchetto, guida, test, documenti): l'unica occorrenza
   è in `docs/DECISIONI.md`, riga D-006 («Programma generico senza dati del Mattei»), quindi non nel programma. **Non controllato:**
   l'eseguibile compilato, i testi generati a runtime e i dati che restano nell'installazione usata per il collaudo
   (il Patto e il decreto caricati, da mettere in quarantena).
2. **Riaprire dopo aver chiuso il browser senza ricominciare da capo.** Da chiarire con Massimo: browser del programma
   oppure sessione di sviluppo. Non ancora controllato.
- 8/12 — Collaudo C: A4 superata (osservazione 2 di Massimo: si riapre senza ricominciare). G4 non eseguita a vista
  per mancanza di chiavi API, coperta da K1/K2 (livello B); G5 si fa con Ollama locale (decisione di Massimo, 8/12).
- 8/12, 10:45 — Collaudo C, G5 con Ollama (llama3.1, 100% GPU, ~60 token/s): primo invio scaduto a 120 s (caricamento
  del modello); secondo invio: 0 proposte, tre passi scartati per schema. Registro di Ollama: messaggi di 4333 e 4802
  token **tagliati a 2050** (finestra di serie 4096). Difetto corretto con D-114 (finestra per messaggio, rifiuto se
  troppo lungo, attesa 300 s). 5 test, 5 prove (CG5-*, tutte discriminano), suite 1628 passed. **G5 resta da ripetere**
  sui sorgenti o sul nuovo eseguibile: l'eseguibile 2222aec non contiene la correzione.
- Osservazione da valutare a fine collaudo: dopo «Salva la scelta» del servizio la sezione non si è ridisegnata finché
  Massimo non ha ricaricato la pagina (testo ancora presente nel riquadro del ponte; stessa protezione delle bozze di H22).
- 8/12 — A3-scheda superata (Massimo: seconda scheda, nessun secondo programma). Si procede con K5; poi G5, K7 e le
  ripetizioni dai sorgenti passano a Claude Code sul PC di Massimo (decisione dell'8/12, opzione A).
- Osservazione di Massimo (8/12, 11:06): **non si possono caricare più documenti insieme**. Confermato nel codice:
  il campo file dei documenti (app.js, sezione Documenti, `file-${tipo}`) non ha l'attributo `multiple`, quindi un
  file per volta. Da valutare a fine collaudo (miglioria, non difetto: il comportamento è coerente, ma scomodo).
- 8/12, 11:13 — K5 superata; installazione di prova ripristinata e programma ripartito. Preparato
  `LAVORI/COLLAUDO_SORGENTI_CLAUDE_CODE/INCARICO.md` per G5 (Ollama, dopo D-114) e K7 (D-113), dai sorgenti, con Claude
  Code sul PC di Massimo. **Non ancora eseguito.**

## Collaudo C dai sorgenti con Claude Code — 8/12/2026, 18:10–18:35

- Esito copiato in `LAVORI/COLLAUDO_SORGENTI_CLAUDE_CODE/consegna/` (con `SHA256SUMS.txt`). Commit collaudato: 4f48cd0.
- **G5 superata** con Ollama `llama3.1`. Verificato sul registro di Ollama: dopo D-114 nessun «truncating input prompt»,
  finestre 5120–11264 chieste per messaggio, il messaggio da 4330 token entra intero, chiamate da 10 a 27 s. Un passo
  scartato per schema: limite del modello, non difetto.
- **K7 superata** (D-113 a vista: proposta, correzione della data, Scadenzario).
- Osservazione «Salva la scelta»: caratterizzata come protezione delle bozze (H22), non un difetto del ridisegno.
- **Stato del collaudo C su Windows:** superate B3, F1, F2, H19, G2, A4, A3, K5, G5 (sorgenti), K7 (sorgenti), giudizio
  d'insieme; G4 coperta da K1/K2; A2 rinviata alla versione distribuita. Colonna macOS aperta.
- **Non provato:** l'eseguibile compilato con D-113 e D-114 (Windows lo blocca perché non firmato); i servizi a chiave;
  il rifiuto di un messaggio troppo lungo per Ollama; l'attesa di 300 s al primo caricamento; l'avviso di D-113 nel
  modulo del compito a mano a vista.

### Osservazioni raccolte per le migliorie (da sottoporre a Massimo una per volta)
1. Un documento per volta nel caricamento (Massimo, 8/12).
2. Nel primo avvio non si può eliminare un documento caricato per sbaglio (Massimo, 8/12).
3. Le proposte dell'assistente si vedono una per volta, la più vecchia per prima (Massimo, 8/12).
4. Dopo «Salva la scelta» con testo non salvato, la sezione resta sul servizio vecchio; il messaggio dura 5 s.
5. «Chiudi il programma» senza conferma e senza messaggio di chiusura avvenuta (Massimo, 8/12).
6. Ollama ricarica il modello a ogni cambio di finestra (circa 3,5 s per richiesta).
7. Riferimenti al Mattei: verificato il repository; da verificare l'eseguibile compilato.
8. Firma del codice o Microsoft Store per Windows (quesito già aperto).
- 8/12, 18:51 — Quesito 1 (distribuzione Windows): Microsoft Store con prova di fattibilità prima (D-115). Preparato
  `LAVORI/FATTIBILITA_MSIX/INCARICO.md` per Claude Code sul PC di Massimo. **Non ancora eseguito.**

## Prova di fattibilità MSIX (D-115) — 8/12/2026, 19:00–20:10, Claude Code presidiato

- Esito copiato in `LAVORI/FATTIBILITA_MSIX/consegna/` (ESITO.md, AppxManifest.xml di prova, SHA256SUMS.txt).
- **Il programma funziona dentro un pacchetto MSIX desktop a fiducia piena: M1–M9 superate** (avvio, riapertura,
  secondo avvio, portachiavi reale di Windows, esportazioni, PDF, cartella di scambio, messaggio d'errore). WACK:
  WARNING (un test facoltativo «Eseguibili bloccati» dovuto probabilmente a PyInstaller a file unico; DPI non
  dichiarato).
- Dati: nel pacchetto `%APPDATA%` è reindirizzato in `%LOCALAPPDATA%\Packages\<famiglia>\LocalCache\Roaming\…`; i file
  già esistenti in AppData verrebbero invece modificati sul posto, con il rischio di dati divisi. Non provato senza `--dati`.
- **Non provato:** Smart App Control con un pacchetto firmato dallo Store; la pubblicazione; un `.msix` vero; il
  comportamento senza `--dati`; l'assistente nel pacchetto.
- Sistema di Massimo riportato com'era (pacchetto disinstallato, Modalità sviluppatore spenta, nessun certificato);
  restano installati, per sua scelta, Windows App Certification Kit e Application Verifier.
- Da decidere o fare per il pacchetto dello Store: cartella dei dati e migrazione per chi ha la versione non
  impacchettata (quesito); mostrare dove stanno i dati, con il percorso reale, anche nei messaggi; dichiarazione DPI;
  valutare PyInstaller «a cartella»; identità, editore e loghi da Partner Center (registrazione: azione di Massimo).
- 9/12, 04:43 — Quesito sul passaggio alla versione dello Store: opzione A (D-116). Implementato: cartella dati
  `TutorProvaStore` nel pacchetto (rilevato con GetCurrentPackageFamilyName), percorso reale in Impostazioni →
  Informazioni e nei messaggi d'errore, guida aggiornata. 7 test, 5 prove (D116-*, tutte discriminano), suite 1635
  passed. **Non provato in un pacchetto vero**: lo sarà al prossimo pacchetto (rilevamento del pacchetto e percorso reale
  dipendono da Windows; nei test sono simulati).
- Massimo (9/12): l'unico utente è lui; **Pierotti ha un Mac e farà il collaudo della versione per macOS** (colonna
  macOS del protocollo).
- Restano per il pacchetto dello Store: dichiarazione DPI, compilazione PyInstaller «a cartella», nuovo WACK, identità
  e loghi da Partner Center (registrazione: azione di Massimo).

## Collaudo su Mac con Pierotti e collaudo Windows di una seconda tutor (decisione del 9/12, 05:25)

- Piano in `LAVORI/COLLAUDO_MAC_PIEROTTI/PIANO.md`: 59 righe in tre parti; 20 righe escluse con il motivo. Parte 1 (20
  righe in 17 prove): file Word pronti in `LAVORI/COLLAUDO_MAC_PIEROTTI/parte1/`, generati da `strumenti/genera.js`.
  Pierotti compila la scheda, Massimo la porta qui, si fa il debug. **Parte 1 non ancora eseguita.**
- Dopo il collaudo su Mac: collaudo su Windows di un'altra collega, tutor in un'altra scuola, con lo stesso metodo
  (istruzioni e scheda di riscontro). Da preparare.
- CI: il commit c7d2c32 ha il job dei test su macOS **annullato** (runner), non fallito; i commit successivi sono verdi.
  La CI di 3bb597c è verde: test e eseguibili.
