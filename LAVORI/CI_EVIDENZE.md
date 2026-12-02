# Evidenze della CI (GitHub Actions) — commit ca9b2c4 (rev41)

Commit del codice verificato dalla CI: `ca9b2c4` (ramo `sviluppo`), hash completo con `git rev-parse ca9b2c4`.
Esecuzioni: Test automatici run 46792951717, Eseguibili run 46792951697 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 02/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1190 passed in 136.93s (0:02:16) |
| Test (macos-latest) | 1190 passed in 230.49s (0:03:50) |
| Test (windows-latest) | 1190 passed in 359.47s (0:05:59) |
| Windows (.exe) | 2026-12-02T02:11:20 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-02T02:12:03 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-ca9b2c4-windows (22324329 byte) |
| artefatto | TutorProva-0.1.0-ca9b2c4-macos (21030340 byte) |

Il commit del pacchetto di audit differisce da ca9b2c4 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only ca9b2c4 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
