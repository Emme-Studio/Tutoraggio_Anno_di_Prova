# Evidenze della CI (GitHub Actions) — commit 3c9cc53 (rev26)

Commit del codice verificato dalla CI: `3c9cc53` (ramo `sviluppo`), hash completo con `git rev-parse 3c9cc53`.
Esecuzioni: Test automatici run 46618989005, Eseguibili run 46618988952 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 01/12/2026 (orari UTC).
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati. Tutti i job verdi al primo tentativo; nessun test saltato.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1048 passed in 79.26s (0:01:19) |
| Test (windows-latest) | 1048 passed in 218.25s (0:03:38) |
| Test (macos-latest) | 1048 passed in 115.51s (0:01:55) |
| Windows (.exe) | 2026-12-01T09:42:24 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T09:48:18 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-3c9cc53-windows (22313918 byte) |
| artefatto | TutorProva-0.1.0-3c9cc53-macos (21016450 byte) |

Il commit del pacchetto di audit differisce da 3c9cc53 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 3c9cc53 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
