# Evidenze della CI (GitHub Actions) — commit d66dbd1 (rev43)

Commit del codice verificato dalla CI: `d66dbd1` (ramo `sviluppo`), hash completo con `git rev-parse d66dbd1`.
Esecuzioni: Test automatici run 46807076753, Eseguibili run 46807076744 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 02/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1195 passed in 149.94s (0:02:29) |
| Test (macos-latest) | 1195 passed in 245.36s (0:04:05) |
| Test (windows-latest) | 1195 passed in 457.53s (0:07:37) |
| Windows (.exe) | 2026-12-02T04:04:38 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-02T04:05:19 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-d66dbd1-windows (22328033 byte) |
| artefatto | TutorProva-0.1.0-d66dbd1-macos (21029515 byte) |

Il commit del pacchetto di audit differisce da d66dbd1 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only d66dbd1 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
