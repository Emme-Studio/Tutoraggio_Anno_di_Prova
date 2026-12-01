# Evidenze della CI (GitHub Actions) — commit 650e938 (rev17)

Commit del codice verificato dalla CI: `650e938` (ramo `sviluppo`), hash completo con `git rev-parse 650e938`.
Esecuzioni: Test automatici run 46553421112, Eseguibili run 46553421188 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 01/12/2026 (orari UTC).
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati. Tutti i job verdi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 555 passed in 76.10s (0:01:16) |
| Test (windows-latest) | 555 passed in 250.87s (0:04:10) |
| Test (macos-latest) | 555 passed in 116.13s (0:01:56) |
| Windows (.exe) | 2026-12-01T01:28:22 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T01:29:12 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-650e938-windows (22300075 byte) |
| artefatto | TutorProva-0.1.0-650e938-macos (21003739 byte) |

Il commit del pacchetto di audit differisce da 650e938 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 650e938 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
