# ESITO W1D

## Fatto
- `tutorprova/avvio.py` + `__main__.py`: istanza unica (file `istanza.lock` con porta e pid in `cartella_dati()`;
  blocco orfano o corrotto = ignorato e sovrascritto; istanza viva = si apre solo il browser), porta libera su
  127.0.0.1 (qualunque altro host -> `ErroreDominio`), server `waitress` in thread, `webbrowser.open`,
  `registro.log` con rotazione a 1 MB, finestra `tkinter` per gli errori se disponibile, opzioni `--autotest`,
  `--dati`, `--porta`, `--senza-browser`, `richiedi_arresto()` registrata in `app.config["ARRESTO"]`
  (la chiusura parte in un thread dopo 0,2 s, così la risposta HTTP che l'ha chiesta può uscire).
- `packaging/tutorprova.spec`: Windows onefile `.exe`; macOS `EXE` onedir + `COLLECT` + `BUNDLE` `.app`
  (info_plist con nome, versione, `LSUIElement` False); Linux onefile (solo prova). Nome da `APP_NAME`/`APP_SLUG`.
- `packaging/lancia.py` (non elencato nell'incarico, ma dentro `packaging/`): punto d'ingresso con import
  assoluto, perché `__main__.py` usa import relativi e PyInstaller non lo può usare come script. Vedi BIVIO 1.
- `packaging/README_BUILD.md`, `.github/workflows/ci.yml`, `.github/workflows/build.yml`, `tests/test_avvio.py` (19 test).

## File scritti (con sha256)
```
21939cbe43d976a785df3628508752feff90450151699e64e8f6f7aa2fb41bed  tutorprova/__main__.py
d75fa6d4ab37a3d931c990855476074b9f5b757e510e1845baa30b70446493c2  tutorprova/avvio.py
3b4f9bc1257394206469b94c0f124c4c24e7bdbf30a3662425dd081da6348f38  packaging/README_BUILD.md
3b0d99fcff02bcbd2e17346cea5ebb85952518d82506b89a99dded1b6a2875bc  packaging/lancia.py
163504c0edc45ef52a756731dcf5b729a7b70fecd0edc2351874f39ee5ca9336  packaging/tutorprova.spec
4d24d42c45b08fc3f2323746da8b2046db1db00aaf72695af19ab1d6a666e158  .github/workflows/build.yml
be8b6452842cf0b52f7cfe1b6ec9bed445418594724c378175d3054749ddee69  .github/workflows/ci.yml
d4441e8ade06cb74828c920c99223ff5e60e24a758ade06f6ddde6a92764c799  tests/test_avvio.py
```

## Criteri e prove di discriminazione
Metodo: perturbazione di un file di produzione con `sed`, esecuzione del test, ripristino da copia, confronto
`sha256sum` prima/dopo (sempre identico, valori sopra), riesecuzione verde. Script: `/tmp/w1d_disc.sh`
(fuori dal repository). Svuotando `__pycache__` a ogni passo (vedi nota sotto).

| Criterio | Test | Perturbazione | Rosso (messaggio) |
|---|---|---|---|
| C30 host solo loopback | `test_host_diverso_da_loopback_rifiutato[0.0.0.0]` (+ altri host) | `HOST = "0.0.0.0"` in avvio.py | `Failed: DID NOT RAISE ErroreDominio` |
| C30 server non risponde fuori da loopback | `test_server_avviato_non_risponde_fuori_da_loopback` | idem | nella prima esecuzione la perturbazione ha fatto fallire solo il test host (`-x` ha fermato); la prova di rete NON è stata discriminata separatamente (vedi limiti) |
| Istanza unica, blocco orfano | `test_blocco_orfano_ignorato_e_sovrascritto` | `istanza_attiva` non verifica `/api/salute` | `assert 50707 is None` |
| Istanza unica, blocco valido | `test_blocco_valido_apre_solo_il_browser` | `istanza_attiva` sempre None | `assert 1 == 0` (avviava una seconda istanza e falliva) |
| Autotest riga | `test_autotest_processo` | `AUTOTEST OK` -> `AUTOTEST KO` | `assert 'AUTOTEST OK 0.1.0' in 'AUTOTEST KO 0.1.0\n'` |
| Autotest codice 1 | `test_autotest_fallisce_con_codice_1` | `return 1` -> `return 0` | `assert 0 == 1` |
| Arresto pulito | `test_arresto_registrato_e_chiude_server` | `richiedi_arresto` no-op | `richiedi_arresto non ha fermato l'istanza` |
| ARRESTO registrato | `test_arresto_in_app_config` | rimossa la registrazione | `KeyError: 'ARRESTO'` |
| Workflow D-003 | `test_build_yml_struttura` | tolto `needs: windows` | `KeyError: 'needs'` |
| Matrice CI | `test_ci_yml_struttura` | tolto macos-latest | insiemi diversi, `'macos-latest'` mancante |
| Nome non a mano nello spec | `test_spec_senza_nome_scritto_a_mano` | aggiunto `Tutor & Prova` | `'Tutor & Prova' is contained here` |
| Rotazione registro | `test_registro_ruota_oltre_1mb` | rotazione disattivata | `assert 1048617 < 1000` |

Nota di metodo: la prima passata ha dato un falso verde su "Autotest codice 1" perché la perturbazione manteneva
la stessa dimensione del file e nello stesso secondo, e Python ha riusato il `.pyc` vecchio. Ripetuta con
`PYTHONDONTWRITEBYTECODE=1` e `__pycache__` svuotato: rosso corretto. Lo stesso rischio vale per qualunque
perturbazione a pari lunghezza: svuotare `__pycache__`.

Build e autotest dell'eseguibile Linux (C34 in locale):
```
pyinstaller --noconfirm --distpath /tmp/w1d_dist --workpath /tmp/w1d_build packaging/tutorprova.spec   -> Build complete
/tmp/w1d_dist/TutorProva --autotest --dati /tmp/w1d_ex   -> stdout "AUTOTEST OK 0.1.0", codice 0
registro.log: 2026-11-30T09:44:06 AUTOTEST OK 0.1.0
```
Eseguibile da 56 MB, file unico. Avviso di build atteso: `tutorprova.rotte` mancante (modulo non ancora esistente;
è tra gli hidden import e verrà raccolto quando c'è).

Workflow: parsati con PyYAML (installato): `ci.yml` job `test`, `build.yml` job `windows`, `macos`; la struttura
è verificata da `test_ci_yml_struttura` e `test_build_yml_struttura`.

## Suite completa (comando e riga finale di pytest)
`cd /home/claude/tutoraggio_anno_di_prova && python3 -m pytest -q` -> `81 passed in 3.45s`
(includeva già i file di test degli altri subagenti presenti in quel momento: test_documenti, test_esporta,
test_scambio). I miei: `python3 -m pytest -q tests/test_avvio.py tests/test_dominio.py tests/test_modello.py`
-> `40 passed in 1.66s`.

## NON provato / limiti
- C33 e C34 su Windows e macOS: NON provabili qui. I due workflow non sono mai stati eseguiti da GitHub:
  sono stati solo validati come YAML e nella struttura. Probabili punti di attrito al primo push, da guardare:
  `Start-Process ... -Wait -PassThru` e `Select-String` in PowerShell, `cache: pip` di `setup-python`,
  `playwright install` su macOS, nome dell'artefatto.
- Spec su Windows/macOS: mai compilato. In particolare mai provati il `BUNDLE` macOS (onedir + COLLECT) e
  gli hidden import `keyring.backends.Windows` / `macOS` (su Linux PyInstaller li ha ignorati senza errore, ma non
  è la prova che esistano e vengano raccolti sulle altre piattaforme).
- `console=False` su Linux: l'eseguibile Linux stampa comunque su stdout (verificato), su Windows invece
  stdout può essere None: il codice lo gestisce (`_stampa`) ma non è provato su Windows; per questo il
  workflow Windows controlla `registro.log` e il codice di uscita, non lo stdout.
- Finestra `tkinter` di errore: `tkinter` non è installato in questo ambiente, quindi il ramo con finestra
  non è mai stato eseguito; è testato solo il ramo di ripiego (stderr).
- Apertura reale del browser predefinito: non provata (nei test `webbrowser.open` è sostituito).
- Ciclo completo di avvio normale (`_esegui` con attesa e arresto via `POST /api/esci`): l'endpoint non esiste
  ancora; provato solo `richiedi_arresto()` chiamata direttamente. Il test `test_seconda_istanza_vera_non_parte`
  usa un server vero ma avviato da `avvia_server`, non da un secondo processo.
- C30, prova di rete non loopback: la macchina ha un indirizzo non di loopback (192.0.2.2) e il test la esegue
  (non è saltato), e la connessione è rifiutata. Non ho eseguito una perturbazione che isolasse proprio questo
  test (bind su 0.0.0.0 con `HOST` perturbato ha fatto fermare `-x` sul test host): la sua capacità di
  discriminare resta quindi da confermare. Corsa critica e Origin/Host sono in `server.py`, non miei.
- Corsa tra due avvii simultanei: il blocco non è atomico (lettura poi scrittura); due lanci nello stesso istante
  possono avviare due istanze. Non coperto, non richiesto dall'incarico.
- Un avviso pytest (1 warning) è comparso una sola volta, nella corsa di ripristino dopo la perturbazione
  C30; non riprodotto in 8 esecuzioni successive né con `-W error` sul warning di thread. Causa non identificata.

## Bivi incontrati (rimando a BLOCCHI.md)
BIVIO 1: PyInstaller non può usare `tutorprova/__main__.py` (import relativo) come script di ingresso. Scelta
conservativa: aggiunto `packaging/lancia.py` (dentro la cartella `packaging/` che è mia), invece di modificare
altro. Non ho creato BLOCCHI.md perché l'incarico chiede che `LAVORI/W1D_avvio_pacchetti/` contenga
`BLOCCHI.md` solo se servito, e il bivio è risolto dentro il mio perimetro; lo dichiaro qui.
Nessuna modifica richiesta a file altrui.
