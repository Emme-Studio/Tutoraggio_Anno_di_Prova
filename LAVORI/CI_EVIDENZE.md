# Evidenze della CI (GitHub Actions) — commit c75e5d0 (rev31)

Commit del codice verificato dalla CI: `c75e5d0` (ramo `sviluppo`), hash completo con `git rev-parse c75e5d0`.
Esecuzioni: Test automatici run 46673638330, Eseguibili run 46673637404 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 01/12/2026 (orari UTC).
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati. Nessun test saltato.

**Non al primo tentativo:** come per rev30, nel primo tentativo il job «Test (macos-latest)» è stato annullato da
GitHub dopo circa 15 minuti senza eseguire alcun passo (nessun registro; nessun runner macOS assegnato). Rieseguito il
solo job annullato (tentativo 2): verde. Ubuntu e Windows sono del primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1144 passed in 91.99s (0:01:31) |
| Test (windows-latest) | 1144 passed in 365.14s (0:06:05) |
| Test (macos-latest) | 1144 passed in 154.09s (0:02:34) — tentativo 2 |
| Windows (.exe) | 2026-12-01T15:00:01 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T15:10:56 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-c75e5d0-windows (22319739 byte) |
| artefatto | TutorProva-0.1.0-c75e5d0-macos (21022700 byte) |

Il commit del pacchetto di audit differisce da c75e5d0 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only c75e5d0 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
