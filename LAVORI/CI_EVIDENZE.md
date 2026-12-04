# Evidenze della CI (GitHub Actions) — commit 57f2998 (rev72)

Commit del codice verificato dalla CI: `57f2998` (ramo `sviluppo`), hash completo con `git rev-parse 57f2998`.
Esecuzioni: Test automatici run 47282044585, Eseguibili run 47282044656 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 04/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi. Tutti i job al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1580 passed in 204.46s (0:03:24) |
| Test (macos-latest) | 1580 passed in 314.56s (0:05:14) |
| Test (windows-latest) | 1580 passed in 586.75s (0:09:46) |
| Windows (.exe) | 2026-12-04T06:32:46 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-04T06:33:48 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-57f2998-windows (22350620 byte) |
| artefatto | TutorProva-0.1.0-57f2998-macos (21051810 byte) |

Il commit del pacchetto di audit differisce da 57f2998 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 57f2998 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
