# Evidenze della CI (GitHub Actions) — commit 5131b25 (rev55)

Commit del codice verificato dalla CI: `5131b25` (ramo `sviluppo`), hash completo con `git rev-parse 5131b25`.
Esecuzioni: Test automatici run 46962993994, Eseguibili run 46962994030 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 02/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1339 passed in 212.64s (0:03:32) |
| Test (macos-latest) | 1339 passed in 268.66s (0:04:28) |
| Test (windows-latest) | 1339 passed in 436.28s (0:07:16) |
| Windows (.exe) | 2026-12-02T20:25:42 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-02T20:26:42 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-5131b25-windows (22338043 byte) |
| artefatto | TutorProva-0.1.0-5131b25-macos (21043060 byte) |

Il commit del pacchetto di audit differisce da 5131b25 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 5131b25 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
