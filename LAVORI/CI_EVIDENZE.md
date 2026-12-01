# Evidenze della CI (GitHub Actions) — commit 51ace55 (rev22)

Commit del codice verificato dalla CI: `51ace55` (ramo `sviluppo`), hash completo con `git rev-parse 51ace55`.
Esecuzioni: Test automatici run 46586631938, Eseguibili run 46586632104 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 01/12/2026 (orari UTC).
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati. Tutti i job verdi al primo tentativo; nessun test saltato.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 980 passed in 84.23s (0:01:24) |
| Test (windows-latest) | 980 passed in 224.37s (0:03:44) |
| Test (macos-latest) | 980 passed in 129.26s (0:02:09) |
| Windows (.exe) | 2026-12-01T05:57:40 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T05:58:47 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-51ace55-windows (22306520 byte) |
| artefatto | TutorProva-0.1.0-51ace55-macos (21010635 byte) |

Il commit del pacchetto di audit differisce da 51ace55 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 51ace55 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
