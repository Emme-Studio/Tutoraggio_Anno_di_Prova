# Evidenze della CI (GitHub Actions) — commit 0d68e25 (rev68)

Commit del codice verificato dalla CI: `0d68e25` (ramo `sviluppo`), hash completo con `git rev-parse 0d68e25`.
Esecuzioni: Test automatici run 47236565016, Eseguibili run 47236565010 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 04/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi. Tutti i job al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1561 passed in 203.15s (0:03:23) |
| Test (macos-latest) | 1561 passed in 265.50s (0:04:25) |
| Test (windows-latest) | 1561 passed in 500.59s (0:08:20) |
| Windows (.exe) | 2026-12-04T00:30:27 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-04T00:31:59 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-0d68e25-windows (22348177 byte) |
| artefatto | TutorProva-0.1.0-0d68e25-macos (21050939 byte) |

Il commit del pacchetto di audit differisce da 0d68e25 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 0d68e25 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
