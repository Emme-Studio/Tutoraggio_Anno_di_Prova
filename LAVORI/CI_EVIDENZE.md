# Evidenze della CI (GitHub Actions) — commit c5fe807 (rev15)

Commit del codice verificato dalla CI: `c5fe807` (ramo `sviluppo`), hash completo con `git rev-parse c5fe807`.
Esecuzioni: Test automatici run 46535660709, Eseguibili run 46535660903 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 01/12/2026 (orari UTC del
30/11/2026).
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati. Tutti i job verdi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 437 passed in 60.85s (0:01:00) |
| Test (windows-latest) | 437 passed in 274.31s (0:04:34) |
| Test (macos-latest) | 437 passed in 120.55s (0:02:00) |
| Windows (.exe) | 2026-11-30T23:21:14 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-11-30T23:22:16 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-c5fe807-windows (22295185 byte) |
| artefatto | TutorProva-0.1.0-c5fe807-macos (20996534 byte) |

Il commit del pacchetto di audit differisce da c5fe807 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only c5fe807 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
