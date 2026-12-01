# Evidenze della CI (GitHub Actions) — commit fb3c64a (rev27)

Commit del codice verificato dalla CI: `fb3c64a` (ramo `sviluppo`), hash completo con `git rev-parse fb3c64a`.
Esecuzioni: Test automatici run 46627651046, Eseguibili run 46627651072 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 01/12/2026 (orari UTC).
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati. Tutti i job verdi al primo tentativo; nessun test saltato.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1078 passed in 68.02s (0:01:08) |
| Test (windows-latest) | 1078 passed in 327.67s (0:05:27) |
| Test (macos-latest) | 1078 passed in 124.91s (0:02:04) |
| Windows (.exe) | 2026-12-01T10:34:09 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T10:45:03 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-fb3c64a-windows (22316730 byte) |
| artefatto | TutorProva-0.1.0-fb3c64a-macos (21016873 byte) |

Il commit del pacchetto di audit differisce da fb3c64a **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only fb3c64a -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
