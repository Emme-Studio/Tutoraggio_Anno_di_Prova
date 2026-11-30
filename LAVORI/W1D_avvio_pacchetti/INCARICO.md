# Incarico W1D — Avvio del programma, pacchettizzazione, CI Windows/macOS

Leggi prima `LAVORI/REGOLE_COMUNI.md`, poi i criteri C30, C33, C34 e le decisioni D-002, D-003, D-009, D-011.

## File tuoi (esclusivi)
- `tutorprova/__main__.py`, `tutorprova/avvio.py`
- `packaging/tutorprova.spec`, `packaging/README_BUILD.md`, eventuali icone segnaposto in `packaging/`
- `.github/workflows/ci.yml`, `.github/workflows/build.yml`
- `tests/test_avvio.py`
- `LAVORI/W1D_avvio_pacchetti/`

## Mandato

### avvio.py / __main__.py
`python -m tutorprova` e l'eseguibile impacchettato fanno:
1. **Istanza unica**: file di blocco in `config.cartella_dati()` con la porta in uso; se un'altra
   istanza risponde a `/api/salute`, apre solo il browser su quella e termina. Blocco robusto a un
   crash precedente (blocco orfano: porta che non risponde → si ignora e si sovrascrive).
2. Apre l'archivio `config.percorso_archivio()` (`db.Archivio`), crea l'app con
   `server.create_app(archivio, porta)`, sceglie una porta libera su **127.0.0.1** (mai 0.0.0.0, C30),
   la serve con `waitress` in un thread, apre il browser predefinito (`webbrowser.open`) su
   `http://127.0.0.1:<porta>/`.
3. Su Windows nessuna finestra di console nell'eseguibile (`console=False` nello spec); quindi gli
   errori di avvio vanno scritti in `cartella_dati()/registro.log` (rotazione semplice, max 1 MB) e
   mostrati con una finestra di messaggio di `tkinter` se disponibile.
4. Opzioni: `--autotest` (avvia il server su porta libera, chiama `/api/salute` con `urllib`,
   verifica `ok: true`, stampa una riga `AUTOTEST OK <versione>` su stdout e su `registro.log`,
   esce con codice 0; altrimenti codice 1) — usata dalla CI per provare l'eseguibile vero (C34);
   `--dati <cartella>` (imposta `TUTORPROVA_DATI`); `--porta <n>`; `--senza-browser`.
5. Uscita pulita: endpoint `POST /api/esci` **non** è tuo (lo farà chi scrive le rotte): tu esponi in
   `avvio.py` una funzione `richiedi_arresto()` che chiude il server waitress e l'archivio, e la
   registri in `app.config["ARRESTO"]` dopo `create_app`.

### packaging/tutorprova.spec (PyInstaller ≥ 6)
- Un solo spec per Windows e macOS: su Windows `onefile` `.exe` (`TutorProva.exe`), su macOS
  `BUNDLE` `.app` (`TutorProva.app`) con `info_plist` minimo (nome, versione da `tutorprova.APP_VERSION`,
  `LSUIElement` False).
- Includere `tutorprova/static/**` come dati; hidden import per `waitress`, i backend di `keyring`
  per Windows (`keyring.backends.Windows`) e macOS (`keyring.backends.macOS`), `pypdf`, `docx`, `openpyxl`.
- Il nome visualizzato viene da `tutorprova.APP_NAME`/`APP_SLUG`: non scrivere il nome a mano.
- Prova la build **qui su Linux** (`pyinstaller packaging/tutorprova.spec`) e poi l'autotest
  dell'eseguibile Linux prodotto (`dist/TutorProva --autotest --dati <tmp>`): non è il prodotto
  finale ma dimostra che lo spec raccoglie le dipendenze. Riporta l'esito in ESITO. La build lascia
  `build/` e `dist/` (sono in `.gitignore`).
- `README_BUILD.md`: come compilare a mano su Windows e macOS, e che gli eseguibili non sono firmati
  (avvisi SmartScreen / Gatekeeper e come aprirli lo stesso).

### .github/workflows/ci.yml — test automatici (C33, Livello B)
Su `push` e `pull_request` ai rami `sviluppo` e `main`: matrice `ubuntu-latest`, `windows-latest`,
`macos-latest`, Python `3.12`; installa `requirements-dev.txt`; installa Chromium di Playwright
(`python -m playwright install --with-deps chromium` su Linux, senza `--with-deps` altrove);
esegue `python -m pytest -q` dalla radice; carica il rapporto JUnit (`--junitxml`) come artefatto.

### .github/workflows/build.yml — eseguibili (C34, Livello B)
Su `push` a `sviluppo` e su `workflow_dispatch`: job `windows` (windows-latest) che compila con lo
spec, esegue `dist\TutorProva.exe --autotest --dati <runner temp>` e **fallisce se l'autotest
fallisce**, poi carica `TutorProva.exe` come artefatto (nome con versione e sha breve del commit) e
il file `SHA256SUMS.txt`. Job `macos` analogo con `TutorProva.app` (autotest con
`dist/TutorProva.app/Contents/MacOS/TutorProva --autotest ...`), artefatto `.app` compresso in zip con
`ditto -c -k --keepParent`. D-003: il job macos ha `needs: windows` (si compila dopo Windows).
Nessun rilascio pubblico, nessuna etichetta: solo artefatti (D-009).

## Criteri da soddisfare
C30 (bind solo su 127.0.0.1: test che `avvio` non accetti host diversi e che il server avviato non
risponda su un indirizzo non di loopback se la macchina ne ha uno — se non ne ha, dichiaralo), C34
in locale su Linux (autotest dell'eseguibile Linux), struttura dei workflow valida (verificala con
un parser YAML: `python -c "import yaml"` — se PyYAML non è installato, verifica con un parser
minimale o dichiaralo). C33/C34 su Windows/macOS **non sono provabili qui**: dichiaralo; li proverà
la CI al primo push.

`tests/test_avvio.py`: istanza unica (blocco orfano e blocco valido), autotest in processo
(`python -m tutorprova --autotest --dati <tmp> --senza-browser` con `subprocess`, codice 0 e riga
`AUTOTEST OK`), scelta della porta su 127.0.0.1.

## Criterio di completamento
- File esistenti; suite completa verde dalla radice.
- Build PyInstaller su Linux eseguita e autotest dell'eseguibile riportato in ESITO (comando, codice di uscita, riga stampata).
- `LAVORI/W1D_avvio_pacchetti/` contiene esattamente `INCARICO.md`, `ESITO.md` e, solo se servito, `BLOCCHI.md`.
