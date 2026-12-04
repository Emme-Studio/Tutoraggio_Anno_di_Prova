# Evidenze della CI (GitHub Actions) — commit 73122e8 (rev73)

Commit del codice verificato dalla CI: `73122e8` (ramo `sviluppo`), hash completo con `git rev-parse 73122e8`.
Esecuzioni: Test automatici run 47293711576, Eseguibili run 47293711613 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 04/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi. Tutti i job al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1584 passed in 207.88s (0:03:27) |
| Test (macos-latest) | 1584 passed in 276.97s (0:04:36) |
| Test (windows-latest) | 1584 passed in 515.55s (0:08:35) |
| Windows (.exe) | 2026-12-04T08:00:45 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-04T08:01:24 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-73122e8-windows (22349722 byte) |
| artefatto | TutorProva-0.1.0-73122e8-macos (21053210 byte) |

Il commit del pacchetto di audit differisce da 73122e8 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 73122e8 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
