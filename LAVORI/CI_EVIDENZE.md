# Evidenze della CI (GitHub Actions) — commit 78e47e7 (rev57)

Commit del codice verificato dalla CI: `78e47e7` (ramo `sviluppo`), hash completo con `git rev-parse 78e47e7`.
Esecuzioni: Test automatici run 47010283183, Eseguibili run 47010282928 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 02/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1413 passed in 187.33s (0:03:07) |
| Test (macos-latest) | 1413 passed in 253.68s (0:04:13) |
| Test (windows-latest) | 1413 passed in 428.24s (0:07:08) |
| Windows (.exe) | 2026-12-03T01:18:24 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-03T01:19:12 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-78e47e7-windows (22338042 byte) |
| artefatto | TutorProva-0.1.0-78e47e7-macos (21042014 byte) |

Il commit del pacchetto di audit differisce da 78e47e7 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 78e47e7 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
