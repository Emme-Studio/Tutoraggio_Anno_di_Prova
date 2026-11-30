# Evidenze della CI (GitHub Actions) — commit 6c66ce8 (rev13)

Commit del codice verificato dalla CI: `6c66ce8` (ramo `sviluppo`), hash completo con `git rev-parse 6c66ce8`.
Esecuzioni: Test automatici run 46509159737, Eseguibili run 46509159808 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 30/11/2026.
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati. Tutti i job verdi al primo tentativo (il job macOS degli eseguibili è rimasto in coda circa 10 minuti
prima di partire).

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 363 passed in 70.24s (0:01:10) |
| Test (windows-latest) | 363 passed in 220.18s (0:03:40) |
| Test (macos-latest) | 363 passed in 194.35s (0:03:14) |
| Windows (.exe) | 2026-11-30T20:44:37 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-11-30T20:55:49 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-6c66ce8-windows (22289622 byte) |
| artefatto | TutorProva-0.1.0-6c66ce8-macos (20992034 byte) |

Il commit del pacchetto di audit differisce da 6c66ce8 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 6c66ce8 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
