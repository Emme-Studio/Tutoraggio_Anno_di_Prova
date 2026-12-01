# Evidenze della CI (GitHub Actions) — commit c683050 (rev16)

Commit del codice verificato dalla CI: `c683050` (ramo `sviluppo`), hash completo con `git rev-parse c683050`.
Esecuzioni: Test automatici run 46544882201, Eseguibili run 46544882190 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 01/12/2026 (orari UTC).
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati. Tutti i job verdi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 539 passed in 78.08s (0:01:18) |
| Test (windows-latest) | 539 passed in 291.44s (0:04:51) |
| Test (macos-latest) | 539 passed in 131.51s (0:02:11) |
| Windows (.exe) | 2026-12-01T00:25:03 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T00:25:47 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-c683050-windows (22299230 byte) |
| artefatto | TutorProva-0.1.0-c683050-macos (21001590 byte) |

Il commit del pacchetto di audit differisce da c683050 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only c683050 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
