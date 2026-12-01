# Evidenze della CI (GitHub Actions) — commit 2e98314 (rev18)

Commit del codice verificato dalla CI: `2e98314` (ramo `sviluppo`), hash completo con `git rev-parse 2e98314`.
Esecuzioni: Test automatici run 46560096392, Eseguibili run 46560096402 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 01/12/2026 (orari UTC).
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati. Tutti i job verdi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 584 passed in 77.48s (0:01:17) |
| Test (windows-latest) | 584 passed in 244.03s (0:04:04) |
| Test (macos-latest) | 584 passed in 124.24s (0:02:04) |
| Windows (.exe) | 2026-12-01T02:19:44 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T02:20:43 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-2e98314-windows (22300854 byte) |
| artefatto | TutorProva-0.1.0-2e98314-macos (21000771 byte) |

Il commit del pacchetto di audit differisce da 2e98314 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 2e98314 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
