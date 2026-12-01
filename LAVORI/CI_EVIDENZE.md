# Evidenze della CI (GitHub Actions) — commit 9eb2936 (rev36)

Commit del codice verificato dalla CI: `9eb2936` (ramo `sviluppo`), hash completo con `git rev-parse 9eb2936`.
Esecuzioni: Test automatici run 46743424462, Eseguibili run 46743425338 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 01/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1176 passed in 126.36s (0:02:06) |
| Test (macos-latest) | 1176 passed in 199.77s (0:03:19) |
| Test (windows-latest) | 1176 passed in 379.51s (0:06:19) |
| Windows (.exe) | 2026-12-01T20:58:09 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T20:59:04 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-9eb2936-windows (22324499 byte) |
| artefatto | TutorProva-0.1.0-9eb2936-macos (21025027 byte) |

Il commit del pacchetto di audit differisce da 9eb2936 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 9eb2936 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
