# Evidenze della CI (GitHub Actions) — commit 5ac86a2 (rev53)

Commit del codice verificato dalla CI: `5ac86a2` (ramo `sviluppo`), hash completo con `git rev-parse 5ac86a2`.
Esecuzioni: Test automatici run 46930754491, Eseguibili run 46930754291 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 02/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1244 passed in 191.16s (0:03:11) |
| Test (macos-latest) | 1244 passed in 272.90s (0:04:32) |
| Test (windows-latest) | 1244 passed in 530.08s (0:08:50) |
| Windows (.exe) | 2026-12-02T17:02:55 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-02T17:08:58 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-5ac86a2-windows (22333768 byte) |
| artefatto | TutorProva-0.1.0-5ac86a2-macos (21038377 byte) |

Il commit del pacchetto di audit differisce da 5ac86a2 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 5ac86a2 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
