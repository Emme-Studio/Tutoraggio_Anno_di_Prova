# Evidenze della CI (GitHub Actions) — commit 81d0b6b (rev19)

Commit del codice verificato dalla CI: `81d0b6b` (ramo `sviluppo`), hash completo con `git rev-parse 81d0b6b`.
Esecuzioni: Test automatici run 46568641493, Eseguibili run 46568641480 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 01/12/2026 (orari UTC).
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati. Tutti i job verdi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 613 passed in 96.45s (0:01:36) |
| Test (windows-latest) | 613 passed in 213.33s (0:03:33) |
| Test (macos-latest) | 613 passed in 132.41s (0:02:12) |
| Windows (.exe) | 2026-12-01T03:28:28 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T03:29:12 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-81d0b6b-windows (22302049 byte) |
| artefatto | TutorProva-0.1.0-81d0b6b-macos (21005185 byte) |

Il commit del pacchetto di audit differisce da 81d0b6b **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 81d0b6b -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
