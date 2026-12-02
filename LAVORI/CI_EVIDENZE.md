# Evidenze della CI (GitHub Actions) — commit decb613 (rev51)

Commit del codice verificato dalla CI: `decb613` (ramo `sviluppo`), hash completo con `git rev-parse decb613`.
Esecuzioni: Test automatici run 46891132420, Eseguibili run 46891132403 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 02/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi (macOS al terzo tentativo, vedi tabella).

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1236 passed in 191.04s (0:03:11) |
| Test (macos-latest) | 1236 passed in 280.15s (0:04:40) |
| Test (windows-latest) | 1236 passed in 360.77s (0:06:00) |
| Windows (.exe) | 2026-12-02T13:25:40 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-02T14:03:18 AUTOTEST OK 0.1.0 (terzo tentativo: i primi due annullati senza che un runner macOS venisse assegnato, 0 passi eseguiti) |
| artefatto | TutorProva-0.1.0-decb613-windows (22332257 byte) |
| artefatto | TutorProva-0.1.0-decb613-macos (21034083 byte) |

Il commit del pacchetto di audit differisce da decb613 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only decb613 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
