# Evidenze della CI (GitHub Actions) — commit f38ab53 (rev63)

Commit del codice verificato dalla CI: `f38ab53` (ramo `sviluppo`), hash completo con `git rev-parse f38ab53`.
Esecuzioni: Test automatici run 47098491872, Eseguibili run 47098491792 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 03/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1513 passed in 182.47s (0:03:02) |
| Test (macos-latest) | 1513 passed in 290.51s (0:04:50) |
| Test (windows-latest) | 1513 passed in 509.36s (0:08:29) |
| Windows (.exe) | 2026-12-03T11:43:20 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-03T11:44:00 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-f38ab53-windows (22343248 byte) |
| artefatto | TutorProva-0.1.0-f38ab53-macos (21044716 byte) |

Il commit del pacchetto di audit differisce da f38ab53 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only f38ab53 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
