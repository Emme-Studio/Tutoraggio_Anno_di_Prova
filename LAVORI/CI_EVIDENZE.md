# Evidenze della CI (GitHub Actions) — commit 423a5fa (rev65)

Commit del codice verificato dalla CI: `423a5fa` (ramo `sviluppo`), hash completo con `git rev-parse 423a5fa`.
Esecuzioni: Test automatici run 47137303958, Eseguibili run 47137303864 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 03/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi. I job macOS sono stati annullati senza alcun passo eseguito (nessun runner
disponibile su GitHub) e rilanciati: test macOS al terzo tentativo, eseguibile macOS al secondo. Linux e Windows al primo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1533 passed in 205.78s (0:03:25) |
| Test (macos-latest) | 1533 passed in 290.97s (0:04:50) (terzo tentativo) |
| Test (windows-latest) | 1533 passed in 433.74s (0:07:13) |
| Windows (.exe) | 2026-12-03T15:21:17 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-03T15:37:58 AUTOTEST OK 0.1.0 (secondo tentativo) |
| artefatto | TutorProva-0.1.0-423a5fa-windows (22344119 byte) |
| artefatto | TutorProva-0.1.0-423a5fa-macos (21047943 byte) |

Il commit del pacchetto di audit differisce da 423a5fa **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 423a5fa -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
