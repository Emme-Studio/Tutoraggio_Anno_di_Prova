# Evidenze della CI (GitHub Actions) — commit cbd9bfb (rev58)

Commit del codice verificato dalla CI: `cbd9bfb` (ramo `sviluppo`), hash completo con `git rev-parse cbd9bfb`.
Esecuzioni: Test automatici run 47023483296, Eseguibili run 47023483171 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 02/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1430 passed in 200.73s (0:03:20) |
| Test (macos-latest) | 1430 passed in 255.49s (0:04:15) |
| Test (windows-latest) | 1430 passed in 452.74s (0:07:32) |
| Windows (.exe) | 2026-12-03T02:55:56 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-03T02:56:48 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-cbd9bfb-windows (22338711 byte) |
| artefatto | TutorProva-0.1.0-cbd9bfb-macos (21043712 byte) |

Il commit del pacchetto di audit differisce da cbd9bfb **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only cbd9bfb -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
