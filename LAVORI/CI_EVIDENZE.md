# Evidenze della CI (GitHub Actions) — commit c014e77 (rev49)

Commit del codice verificato dalla CI: `c014e77` (ramo `sviluppo`), hash completo con `git rev-parse c014e77`.
Esecuzioni: Test automatici run 46864391222, Eseguibili run 46864391317 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 02/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1224 passed in 199.60s (0:03:19) |
| Test (macos-latest) | 1224 passed in 274.99s (0:04:34) |
| Test (windows-latest) | 1224 passed in 364.08s (0:06:04) |
| Windows (.exe) | 2026-12-02T10:46:39 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-02T10:47:49 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-c014e77-windows (22331516 byte) |
| artefatto | TutorProva-0.1.0-c014e77-macos (21036385 byte) |

Il commit del pacchetto di audit differisce da c014e77 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only c014e77 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
