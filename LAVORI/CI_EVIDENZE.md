# Evidenze della CI (GitHub Actions) — commit f5a6630 (rev24)

Commit del codice verificato dalla CI: `f5a6630` (ramo `sviluppo`), hash completo con `git rev-parse f5a6630`.
Esecuzioni: Test automatici run 46601539560, Eseguibili run 46601539602 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 01/12/2026 (orari UTC).
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati. Tutti i job verdi al primo tentativo; nessun test saltato.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1013 passed in 71.76s (0:01:11) |
| Test (windows-latest) | 1013 passed in 229.02s (0:03:49) |
| Test (macos-latest) | 1013 passed in 108.78s (0:01:48) |
| Windows (.exe) | 2026-12-01T07:50:21 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T07:56:08 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-f5a6630-windows (22310783 byte) |
| artefatto | TutorProva-0.1.0-f5a6630-macos (21013216 byte) |

Il commit del pacchetto di audit differisce da f5a6630 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only f5a6630 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
