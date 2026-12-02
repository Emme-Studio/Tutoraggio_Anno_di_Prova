# Evidenze della CI (GitHub Actions) — commit eaf5884 (rev48)

Commit del codice verificato dalla CI: `eaf5884` (ramo `sviluppo`), hash completo con `git rev-parse eaf5884`.
Esecuzioni: Test automatici run 46853812285, Eseguibili run 46853812470 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 02/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1219 passed in 187.22s (0:03:07) |
| Test (macos-latest) | 1219 passed in 244.42s (0:04:04) |
| Test (windows-latest) | 1219 passed in 380.59s (0:06:20) |
| Windows (.exe) | 2026-12-02T09:44:14 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-02T09:50:18 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-eaf5884-windows (22331269 byte) |
| artefatto | TutorProva-0.1.0-eaf5884-macos (21033582 byte) |

Il commit del pacchetto di audit differisce da eaf5884 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only eaf5884 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
