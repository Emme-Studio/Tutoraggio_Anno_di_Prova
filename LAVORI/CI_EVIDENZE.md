# Evidenze della CI (GitHub Actions) — commit 6c412d8 (rev11)

Commit del codice verificato dalla CI: `6c412d8` (ramo `sviluppo`), hash completo con `git rev-parse 6c412d8`.
Esecuzioni: Test automatici run 46487959542, Eseguibili run 46487959567 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 30/11/2026.
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati. Tutti i job verdi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 278 passed in 59.31s |
| Test (windows-latest) | 278 passed in 198.43s (0:03:18) |
| Test (macos-latest) | 278 passed in 105.25s (0:01:45) |
| Windows (.exe) | 2026-11-30T18:47:34 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-11-30T18:48:33 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-6c412d8-windows (22283014 byte) |
| artefatto | TutorProva-0.1.0-6c412d8-macos (20985067 byte) |

Il commit del pacchetto di audit differisce da 6c412d8 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 6c412d8 -- tutorprova tests packaging .github strumenti` (uscita vuota).
