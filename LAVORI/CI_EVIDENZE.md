# Evidenze della CI (GitHub Actions) — commit 0092699 (rev70)

Commit del codice verificato dalla CI: `0092699` (ramo `sviluppo`), hash completo con `git rev-parse 0092699`.
Esecuzioni: Test automatici run 47257097779, Eseguibili run 47257097871 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 04/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi. Tutti i job al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1572 passed in 193.17s (0:03:13) |
| Test (macos-latest) | 1572 passed in 310.19s (0:05:10) |
| Test (windows-latest) | 1572 passed in 462.48s (0:07:42) |
| Windows (.exe) | 2026-12-04T03:11:03 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-04T03:12:03 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-0092699-windows (22349509 byte) |
| artefatto | TutorProva-0.1.0-0092699-macos (21052686 byte) |

Il commit del pacchetto di audit differisce da 0092699 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 0092699 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
