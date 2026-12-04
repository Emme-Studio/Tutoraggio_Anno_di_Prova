# Evidenze della CI (GitHub Actions) — commit 633756b (rev69)

Commit del codice verificato dalla CI: `633756b` (ramo `sviluppo`), hash completo con `git rev-parse 633756b`.
Esecuzioni: Test automatici run 47247570956, Eseguibili run 47247570925 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 04/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi. Tutti i job al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1567 passed in 187.40s (0:03:07) |
| Test (macos-latest) | 1567 passed in 262.44s (0:04:22) |
| Test (windows-latest) | 1567 passed in 408.45s (0:06:48) |
| Windows (.exe) | 2026-12-04T01:56:45 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-04T01:57:22 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-633756b-windows (22348546 byte) |
| artefatto | TutorProva-0.1.0-633756b-macos (21049764 byte) |

Il commit del pacchetto di audit differisce da 633756b **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 633756b -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
