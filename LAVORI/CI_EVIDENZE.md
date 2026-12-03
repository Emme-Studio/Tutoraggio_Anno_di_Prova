# Evidenze della CI (GitHub Actions) — commit 64acd3c (rev66)

Commit del codice verificato dalla CI: `64acd3c` (ramo `sviluppo`), hash completo con `git rev-parse 64acd3c`.
Esecuzioni: Test automatici run 47163663291, Eseguibili run 47163663277 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 03/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi. I job macOS sono stati annullati senza alcun passo eseguito (nessun runner
disponibile su GitHub) e rilanciati: eseguibile macOS al secondo tentativo. Test su tutti e tre i sistemi ed eseguibile Windows al primo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1539 passed in 181.67s (0:03:01) |
| Test (macos-latest) | 1539 passed in 310.65s (0:05:10) |
| Test (windows-latest) | 1539 passed in 429.58s (0:07:09) |
| Windows (.exe) | 2026-12-03T17:34:06 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-03T17:50:34 AUTOTEST OK 0.1.0 (secondo tentativo) |
| artefatto | TutorProva-0.1.0-64acd3c-windows (22346079 byte) |
| artefatto | TutorProva-0.1.0-64acd3c-macos (21049773 byte) |

Il commit del pacchetto di audit differisce da 64acd3c **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 64acd3c -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
