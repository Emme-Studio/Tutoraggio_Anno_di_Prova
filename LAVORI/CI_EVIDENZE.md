# Evidenze della CI (GitHub Actions) — commit 0f07474 (rev35)

Commit del codice verificato dalla CI: `0f07474` (ramo `sviluppo`), hash completo con `git rev-parse 0f07474`.
Esecuzioni: Test automatici run 46734068910, Eseguibili run 46734068894 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 01/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1170 passed in 138.50s (0:02:18) |
| Test (macos-latest) | 1170 passed in 178.58s (0:02:58) |
| Test (windows-latest) | 1170 passed in 254.87s (0:04:14) |
| Windows (.exe) | 2026-12-01T20:08:52 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T20:19:45 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-0f07474-windows (22322679 byte) |
| artefatto | TutorProva-0.1.0-0f07474-macos (21026696 byte) |

Il commit del pacchetto di audit differisce da 0f07474 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 0f07474 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
