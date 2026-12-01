# Evidenze della CI (GitHub Actions) — commit 6d81526 (rev28)

Commit del codice verificato dalla CI: `6d81526` (ramo `sviluppo`), hash completo con `git rev-parse 6d81526`.
Esecuzioni: Test automatici run 46637620291, Eseguibili run 46637620181 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 01/12/2026 (orari UTC).
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati. Tutti i job verdi al primo tentativo; nessun test saltato.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1112 passed in 77.94s (0:01:17) |
| Test (windows-latest) | 1112 passed in 257.68s (0:04:17) |
| Test (macos-latest) | 1112 passed in 128.53s (0:02:08) |
| Windows (.exe) | 2026-12-01T11:34:40 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T11:35:41 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-6d81526-windows (22316814 byte) |
| artefatto | TutorProva-0.1.0-6d81526-macos (21020489 byte) |

Il commit del pacchetto di audit differisce da 6d81526 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 6d81526 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
