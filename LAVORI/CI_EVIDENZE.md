# Evidenze della CI (GitHub Actions) — commit e20c595 (rev52)

Commit del codice verificato dalla CI: `e20c595` (ramo `sviluppo`), hash completo con `git rev-parse e20c595`.
Esecuzioni: Test automatici run 46913429289, Eseguibili run 46913429612 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 02/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi (macOS al secondo tentativo, vedi tabella).

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1238 passed in 170.80s (0:02:50) |
| Test (macos-latest) | 1238 passed in 283.89s (0:04:43) |
| Test (windows-latest) | 1238 passed in 411.24s (0:06:51) |
| Windows (.exe) | 2026-12-02T15:21:44 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-02T15:43:30 AUTOTEST OK 0.1.0 (secondo tentativo: il primo annullato senza che un runner macOS venisse assegnato, 0 passi eseguiti) |
| artefatto | TutorProva-0.1.0-e20c595-windows (22333782 byte) |
| artefatto | TutorProva-0.1.0-e20c595-macos (21035781 byte) |

Il commit del pacchetto di audit differisce da e20c595 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only e20c595 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
