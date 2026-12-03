# Evidenze della CI (GitHub Actions) — commit 0db6dc4 (rev61)

Commit del codice verificato dalla CI: `0db6dc4` (ramo `sviluppo`), hash completo con `git rev-parse 0db6dc4`.
Esecuzioni: Test automatici run 47058939029, Eseguibili run 47058939014 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 03/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1499 passed in 202.56s (0:03:22) |
| Test (macos-latest) | 1499 passed in 300.74s (0:05:00) |
| Test (windows-latest) | 1499 passed in 448.17s (0:07:28) |
| Windows (.exe) | 2026-12-03T07:34:55 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-03T07:35:48 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-0db6dc4-windows (22339761 byte) |
| artefatto | TutorProva-0.1.0-0db6dc4-macos (21045243 byte) |

Il commit del pacchetto di audit differisce da 0db6dc4 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 0db6dc4 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
