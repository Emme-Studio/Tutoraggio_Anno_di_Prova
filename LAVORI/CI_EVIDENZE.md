# Evidenze della CI (GitHub Actions) — commit f650bf1 (rev25)

Commit del codice verificato dalla CI: `f650bf1` (ramo `sviluppo`), hash completo con `git rev-parse f650bf1`.
Esecuzioni: Test automatici run 46611143414, Eseguibili run 46611143422 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 01/12/2026 (orari UTC).
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati. Tutti i job verdi al primo tentativo; nessun test saltato.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1029 passed in 84.66s (0:01:24) |
| Test (windows-latest) | 1029 passed in 353.37s (0:05:53) |
| Test (macos-latest) | 1029 passed in 118.27s (0:01:58) |
| Windows (.exe) | 2026-12-01T08:54:25 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T08:55:20 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-f650bf1-windows (22313494 byte) |
| artefatto | TutorProva-0.1.0-f650bf1-macos (21016491 byte) |

Il commit del pacchetto di audit differisce da f650bf1 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only f650bf1 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
