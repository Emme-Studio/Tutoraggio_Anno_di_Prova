# Evidenze della CI (GitHub Actions) — commit 3068759 (rev20)

Commit del codice verificato dalla CI: `3068759` (ramo `sviluppo`), hash completo con `git rev-parse 3068759`.
Esecuzioni: Test automatici run 46575701467, Eseguibili run 46575701520 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 01/12/2026 (orari UTC).
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati. Tutti i job verdi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 667 passed in 65.81s (0:01:05) |
| Test (windows-latest) | 667 passed in 260.81s (0:04:20) |
| Test (macos-latest) | 667 passed in 116.01s (0:01:56) |
| Windows (.exe) | 2026-12-01T04:27:15 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T04:28:17 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-3068759-windows (22304145 byte) |
| artefatto | TutorProva-0.1.0-3068759-macos (21008301 byte) |

Il commit del pacchetto di audit differisce da 3068759 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 3068759 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
