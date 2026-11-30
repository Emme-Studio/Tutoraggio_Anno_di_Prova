# Evidenze della CI (GitHub Actions) — commit 5e2ef0b (rev12)

Commit del codice verificato dalla CI: `5e2ef0b` (ramo `sviluppo`), hash completo con `git rev-parse 5e2ef0b`.
Esecuzioni: Test automatici run 46497875743, Eseguibili run 46497875778 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 30/11/2026.
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati. Tutti i job verdi al primo tentativo (circa 6 minuti in coda prima di partire).

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 301 passed in 52.97s |
| Test (windows-latest) | 301 passed in 146.58s (0:02:26) |
| Test (macos-latest) | 301 passed in 112.75s (0:01:52) |
| Windows (.exe) | 2026-11-30T19:41:58 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-11-30T19:48:07 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-5e2ef0b-windows (22285031 byte) |
| artefatto | TutorProva-0.1.0-5e2ef0b-macos (20990002 byte) |

Il commit del pacchetto di audit differisce da 5e2ef0b **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 5e2ef0b -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
