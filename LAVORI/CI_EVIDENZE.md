# Evidenze della CI (GitHub Actions) — commit 875fde2 (rev47)

Commit del codice verificato dalla CI: `875fde2` (ramo `sviluppo`), hash completo con `git rev-parse 875fde2`.
Esecuzioni: Test automatici run 46842628627, Eseguibili run 46842628341 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 02/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1209 passed in 201.07s (0:03:21) |
| Test (macos-latest) | 1209 passed in 232.69s (0:03:52) |
| Test (windows-latest) | 1209 passed in 356.22s (0:05:56) |
| Windows (.exe) | 2026-12-02T08:35:54 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-02T08:36:48 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-875fde2-windows (22330103 byte) |
| artefatto | TutorProva-0.1.0-875fde2-macos (21032445 byte) |

Il commit del pacchetto di audit differisce da 875fde2 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 875fde2 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
