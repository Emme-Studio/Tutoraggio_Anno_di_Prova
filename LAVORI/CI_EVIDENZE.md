# Evidenze della CI (GitHub Actions) — commit 5982d6b (rev59)

Commit del codice verificato dalla CI: `5982d6b` (ramo `sviluppo`), hash completo con `git rev-parse 5982d6b`.
Esecuzioni: Test automatici run 47035879432, Eseguibili run 47035879263 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 03/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1453 passed in 202.97s (0:03:22) |
| Test (macos-latest) | 1453 passed in 264.80s (0:04:24) |
| Test (windows-latest) | 1453 passed in 455.53s (0:07:35) |
| Windows (.exe) | 2026-12-03T04:32:35 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-03T04:33:38 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-5982d6b-windows (22337989 byte) |
| artefatto | TutorProva-0.1.0-5982d6b-macos (21043992 byte) |

Il commit del pacchetto di audit differisce da 5982d6b **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 5982d6b -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
