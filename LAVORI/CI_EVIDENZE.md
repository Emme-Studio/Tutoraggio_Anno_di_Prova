# Evidenze della CI (GitHub Actions) — commit 3524a2a (rev38)

Commit del codice verificato dalla CI: `3524a2a` (ramo `sviluppo`), hash completo con `git rev-parse 3524a2a`.
Esecuzioni: Test automatici run 46766079453, Eseguibili run 46766079368 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 02/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1184 passed in 126.94s (0:02:06) |
| Test (macos-latest) | 1184 passed in 193.72s (0:03:13) |
| Test (windows-latest) | 1184 passed in 276.88s (0:04:36) |
| Windows (.exe) | 2026-12-01T23:04:48 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T23:10:45 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-3524a2a-windows (22324766 byte) |
| artefatto | TutorProva-0.1.0-3524a2a-macos (21026277 byte) |

Il commit del pacchetto di audit differisce da 3524a2a **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 3524a2a -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
