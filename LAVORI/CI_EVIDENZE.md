# Evidenze della CI (GitHub Actions) — commit a2701c0 (rev62)

Commit del codice verificato dalla CI: `a2701c0` (ramo `sviluppo`), hash completo con `git rev-parse a2701c0`.
Esecuzioni: Test automatici run 47083491515, Eseguibili run 47083519486 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 03/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1505 passed in 204.79s (0:03:24) |
| Test (macos-latest) | 1505 passed in 256.40s (0:04:16) |
| Test (windows-latest) | 1505 passed in 417.94s (0:06:57) |
| Windows (.exe) | 2026-12-03T10:12:28 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-03T10:13:33 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-a2701c0-windows (22341939 byte) |
| artefatto | TutorProva-0.1.0-a2701c0-macos (21046702 byte) |

Il commit del pacchetto di audit differisce da a2701c0 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only a2701c0 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
