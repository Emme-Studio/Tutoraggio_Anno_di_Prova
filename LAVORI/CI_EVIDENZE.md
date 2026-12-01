# Evidenze della CI (GitHub Actions) — commit 9760116 (rev29)

Commit del codice verificato dalla CI: `9760116` (ramo `sviluppo`), hash completo con `git rev-parse 9760116`.
Esecuzioni: Test automatici run 46648132599, Eseguibili run 46648132773 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 01/12/2026 (orari UTC).
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati. Tutti i job verdi al primo tentativo; nessun test saltato.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1132 passed in 85.59s (0:01:25) |
| Test (windows-latest) | 1132 passed in 328.76s (0:05:28) |
| Test (macos-latest) | 1132 passed in 157.91s (0:02:37) |
| Windows (.exe) | 2026-12-01T12:39:41 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T12:40:38 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-9760116-windows (22318842 byte) |
| artefatto | TutorProva-0.1.0-9760116-macos (21021692 byte) |

Il commit del pacchetto di audit differisce da 9760116 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 9760116 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
