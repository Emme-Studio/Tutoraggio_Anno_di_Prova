# Evidenze della CI (GitHub Actions) — commit a530f25 (rev60)

Commit del codice verificato dalla CI: `a530f25` (ramo `sviluppo`), hash completo con `git rev-parse a530f25`.
Esecuzioni: Test automatici run 47047539590, Eseguibili run 47047539586 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 03/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1491 passed in 200.38s (0:03:20) |
| Test (macos-latest) | 1491 passed in 288.02s (0:04:48) |
| Test (windows-latest) | 1491 passed in 560.09s (0:09:20) |
| Windows (.exe) | 2026-12-03T06:08:06 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-03T06:09:08 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-a530f25-windows (22341309 byte) |
| artefatto | TutorProva-0.1.0-a530f25-macos (21045171 byte) |

Il commit del pacchetto di audit differisce da a530f25 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only a530f25 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
