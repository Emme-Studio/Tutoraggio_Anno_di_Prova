# Evidenze della CI (GitHub Actions) — commit 297ef97 (rev71)

Commit del codice verificato dalla CI: `297ef97` (ramo `sviluppo`), hash completo con `git rev-parse 297ef97`.
Esecuzioni: Test automatici run 47268908181, Eseguibili run 47268908249 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 04/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi. Test automatici: al primo tentativo il job ubuntu è rimasto fermo per oltre
30 minuti nell'installazione di Chromium di Playwright, prima di eseguire la suite (windows e macOS verdi); l'esecuzione è
stata annullata e rilanciata, e i valori qui sotto sono quelli del secondo tentativo, per tutti e tre i job. Eseguibili
al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1576 passed in 210.17s (0:03:30) |
| Test (macos-latest) | 1576 passed in 306.23s (0:05:06) |
| Test (windows-latest) | 1576 passed in 413.66s (0:06:53) |
| Windows (.exe) | 2026-12-04T04:46:46 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-04T04:47:21 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-297ef97-windows (22349855 byte) |
| artefatto | TutorProva-0.1.0-297ef97-macos (21052154 byte) |

Il commit del pacchetto di audit differisce da 297ef97 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 297ef97 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
