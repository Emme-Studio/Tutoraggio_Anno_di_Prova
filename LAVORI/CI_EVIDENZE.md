# Evidenze della CI (GitHub Actions) — commit 331d029 (rev37)

Commit del codice verificato dalla CI: `331d029` (ramo `sviluppo`), hash completo con `git rev-parse 331d029`.
Esecuzioni: Test automatici run 46753357742, Eseguibili run 46753357354 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 01/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi. Su macOS il primo tentativo è stato annullato da GitHub (nessun runner);
rilanciato con `gh run rerun --failed`, al secondo tentativo il job è stato eseguito (ubuntu e windows sono stati
rieseguiti con esito uguale). Eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1180 passed in 142.45s (0:02:22) (primo tentativo) |
| Test (macos-latest) | 1180 passed in 196.27s (0:03:16) (secondo tentativo) |
| Test (windows-latest) | 1180 passed in 297.56s (0:04:57) (primo tentativo) |
| Windows (.exe) | 2026-12-01T21:51:36 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T21:52:35 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-331d029-windows (22323899 byte) |
| artefatto | TutorProva-0.1.0-331d029-macos (21027222 byte) |

Il commit del pacchetto di audit differisce da 331d029 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 331d029 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
