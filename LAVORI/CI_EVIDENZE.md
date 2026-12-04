# Evidenze della CI (GitHub Actions) — commit 2e0ac2e (rev74)

Commit del codice verificato dalla CI: `2e0ac2e` (ramo `sviluppo`), hash completo con `git rev-parse 2e0ac2e`.
Esecuzioni: Test automatici run 47306597129, Eseguibili run 47306596738 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 04/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi. Tutti i job al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1588 passed in 190.52s (0:03:10) |
| Test (macos-latest) | 1588 passed in 330.29s (0:05:30) |
| Test (windows-latest) | 1588 passed in 590.49s (0:09:50) |
| Windows (.exe) | 2026-12-04T09:27:50 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-04T09:28:43 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-2e0ac2e-windows (22350166 byte) |
| artefatto | TutorProva-0.1.0-2e0ac2e-macos (21054292 byte) |

Il commit del pacchetto di audit differisce da 2e0ac2e **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 2e0ac2e -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
