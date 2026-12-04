# Evidenze della CI (GitHub Actions) — commit aa9b4f4 (rev77)

Commit del codice verificato dalla CI: `aa9b4f4` (ramo `sviluppo`), hash completo con `git rev-parse aa9b4f4`.
Esecuzioni: Test automatici run 47375038166, Eseguibili run 47375038277 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 04/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi. Tutti i job al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1608 passed in 203.56s (0:03:23) |
| Test (macos-latest) | 1608 passed in 319.65s (0:05:19) |
| Test (windows-latest) | 1608 passed in 538.31s (0:08:58) |
| Windows (.exe) | 2026-12-04T16:22:36 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-04T16:23:18 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-aa9b4f4-windows (22350136 byte) |
| artefatto | TutorProva-0.1.0-aa9b4f4-macos (21054801 byte) |

Il commit del pacchetto di audit differisce da aa9b4f4 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only aa9b4f4 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
