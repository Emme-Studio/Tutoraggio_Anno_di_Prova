# Evidenze della CI (GitHub Actions) — commit 180f47b (rev34)

Commit del codice verificato dalla CI: `180f47b` (ramo `sviluppo`), hash completo con `git rev-parse 180f47b`.
Esecuzioni: Test automatici run 46721222575, Eseguibili run 46721222676 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 01/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Questa volta la suite è stata eseguita su tutti e tre i sistemi, macOS compreso. La costruzione dell'eseguibile per
macOS era stata annullata da GitHub al primo tentativo (nessun runner disponibile); rilanciata con
`gh run rerun --failed`, è riuscita.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1164 passed in 103.31s (0:01:43) |
| Test (macos-latest) | 1164 passed in 153.28s (0:02:33) |
| Test (windows-latest) | 1164 passed in 315.92s (0:05:15) |
| Windows (.exe) | 2026-12-01T19:01:56 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T19:18:23 AUTOTEST OK 0.1.0 (secondo tentativo) |
| artefatto | TutorProva-0.1.0-180f47b-windows (22322090 byte) |
| artefatto | TutorProva-0.1.0-180f47b-macos (21025901 byte) |

Il commit del pacchetto di audit differisce da 180f47b **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 180f47b -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
