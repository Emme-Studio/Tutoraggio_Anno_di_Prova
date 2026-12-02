# Evidenze della CI (GitHub Actions) — commit 875626f (rev50)

Commit del codice verificato dalla CI: `875626f` (ramo `sviluppo`), hash completo con `git rev-parse 875626f`.
Esecuzioni: Test automatici run 46875416048, Eseguibili run 46875416073 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 02/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1232 passed in 178.95s (0:02:58) |
| Test (macos-latest) | 1232 passed in 233.79s (0:03:53) |
| Test (windows-latest) | 1232 passed in 623.16s (0:10:23) |
| Windows (.exe) | 2026-12-02T11:53:23 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-02T11:54:21 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-875626f-windows (22332000 byte) |
| artefatto | TutorProva-0.1.0-875626f-macos (21034791 byte) |

Il commit del pacchetto di audit differisce da 875626f **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 875626f -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
