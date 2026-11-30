# Evidenze della CI (GitHub Actions) — commit 2c57023 (rev14)

Commit del codice verificato dalla CI: `2c57023` (ramo `sviluppo`), hash completo con `git rev-parse 2c57023`.
Esecuzioni: Test automatici run 46519519225, Eseguibili run 46519519213 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 30/11/2026.
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati.

Nota: al primo tentativo il job «Test (macos-latest)» è rimasto in coda ed è stato annullato da GitHub dopo 15 minuti
senza essere assegnato a una macchina (nessun log, nessun passo eseguito). Rilanciato (tentativo 2): verde. Gli altri
job verdi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 403 passed in 90.99s (0:01:30) |
| Test (windows-latest) | 403 passed in 300.09s (0:05:00) |
| Test (macos-latest) | 403 passed in 110.73s (0:01:50) (tentativo 2) |
| Windows (.exe) | 2026-11-30T21:43:28 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-11-30T21:55:19 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-2c57023-windows (22292065 byte) |
| artefatto | TutorProva-0.1.0-2c57023-macos (20995047 byte) |

Il commit del pacchetto di audit differisce da 2c57023 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 2c57023 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
