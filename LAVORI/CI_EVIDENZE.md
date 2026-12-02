# Evidenze della CI (GitHub Actions) — commit a41a983 (rev54)

Commit del codice verificato dalla CI: `a41a983` (ramo `sviluppo`), hash completo con `git rev-parse a41a983`.
Esecuzioni: Test automatici run 46942335657, Eseguibili run 46942335599 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 02/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1296 passed in 168.40s (0:02:48) |
| Test (macos-latest) | 1296 passed in 261.04s (0:04:21) |
| Test (windows-latest) | 1296 passed in 495.24s (0:08:15) |
| Windows (.exe) | 2026-12-02T18:38:25 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-02T18:44:26 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-a41a983-windows (22337581 byte) |
| artefatto | TutorProva-0.1.0-a41a983-macos (21040289 byte) |

Il commit del pacchetto di audit differisce da a41a983 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only a41a983 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
