# Evidenze della CI (GitHub Actions) — commit 41c337b (rev64)

Commit del codice verificato dalla CI: `41c337b` (ramo `sviluppo`), hash completo con `git rev-parse 41c337b`.
Esecuzioni: Test automatici run 47122060992, Eseguibili run 47122061113 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 03/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1521 passed in 215.22s (0:03:35) |
| Test (macos-latest) | 1521 passed in 263.13s (0:04:23) |
| Test (windows-latest) | 1521 passed in 415.80s (0:06:55) |
| Windows (.exe) | 2026-12-03T14:02:54 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-03T14:03:59 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-41c337b-windows (22342886 byte) |
| artefatto | TutorProva-0.1.0-41c337b-macos (21047766 byte) |

Il commit del pacchetto di audit differisce da 41c337b **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 41c337b -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
