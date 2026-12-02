# Evidenze della CI (GitHub Actions) — commit eb6b083 (rev56)

Commit del codice verificato dalla CI: `eb6b083` (ramo `sviluppo`), hash completo con `git rev-parse eb6b083`.
Esecuzioni: Test automatici run 46979441848, Eseguibili run 46979441862 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 02/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi (macOS al terzo tentativo, vedi tabella).

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1375 passed in 189.30s (0:03:09) |
| Test (macos-latest) | 1375 passed in 251.87s (0:04:11) |
| Test (windows-latest) | 1375 passed in 374.14s (0:06:14) |
| Windows (.exe) | 2026-12-02T21:55:58 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-02T22:28:11 AUTOTEST OK 0.1.0 (terzo tentativo: i primi due annullati senza che un runner macOS venisse assegnato, 0 passi eseguiti) |
| artefatto | TutorProva-0.1.0-eb6b083-windows (22339785 byte) |
| artefatto | TutorProva-0.1.0-eb6b083-macos (21043268 byte) |

Il commit del pacchetto di audit differisce da eb6b083 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only eb6b083 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
