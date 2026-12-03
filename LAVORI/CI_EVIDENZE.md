# Evidenze della CI (GitHub Actions) — commit 2bc5ca8 (rev67)

Commit del codice verificato dalla CI: `2bc5ca8` (ramo `sviluppo`), hash completo con `git rev-parse 2bc5ca8`.
Esecuzioni: Test automatici run 47223001470, Eseguibili run 47223001563 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 04/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi. Tutti i job al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1550 passed in 184.41s (0:03:04) |
| Test (macos-latest) | 1550 passed in 313.83s (0:05:13) |
| Test (windows-latest) | 1550 passed in 503.75s (0:08:23) |
| Windows (.exe) | 2026-12-03T23:00:09 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-03T23:01:01 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-2bc5ca8-windows (22346349 byte) |
| artefatto | TutorProva-0.1.0-2bc5ca8-macos (21049183 byte) |

Il commit del pacchetto di audit differisce da 2bc5ca8 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 2bc5ca8 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
