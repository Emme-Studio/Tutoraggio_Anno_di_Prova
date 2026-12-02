# Evidenze della CI (GitHub Actions) — commit 4d93a43 (rev45)

Commit del codice verificato dalla CI: `4d93a43` (ramo `sviluppo`), hash completo con `git rev-parse 4d93a43`.
Esecuzioni: Test automatici run 46824216296, Eseguibili run 46824216355 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 02/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1203 passed in 199.03s (0:03:19) |
| Test (macos-latest) | 1203 passed in 262.21s (0:04:22) |
| Test (windows-latest) | 1203 passed in 422.57s (0:07:02) |
| Windows (.exe) | 2026-12-02T06:24:11 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-02T06:30:02 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-4d93a43-windows (22328053 byte) |
| artefatto | TutorProva-0.1.0-4d93a43-macos (21031981 byte) |

Il commit del pacchetto di audit differisce da 4d93a43 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 4d93a43 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
