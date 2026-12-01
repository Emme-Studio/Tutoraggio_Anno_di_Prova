# Evidenze della CI (GitHub Actions) — commit 3104cae (rev30)

Commit del codice verificato dalla CI: `3104cae` (ramo `sviluppo`), hash completo con `git rev-parse 3104cae`.
Esecuzioni: Test automatici run 46660637432, Eseguibili run 46660638467 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 01/12/2026 (orari UTC).
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati. Nessun test saltato.

**Non al primo tentativo:** nel primo tentativo il job «Test (macos-latest)» è stato annullato da GitHub dopo circa
15 minuti senza aver eseguito alcun passo (nessun registro; la pagina dell'esecuzione segnalava code lunghe sui
runner macOS). Rieseguito il solo job annullato (tentativo 2): verde. Ubuntu e Windows sono del primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1141 passed in 106.04s (0:01:46) |
| Test (windows-latest) | 1141 passed in 275.25s (0:04:35) |
| Test (macos-latest) | 1141 passed in 145.15s (0:02:25) — tentativo 2 |
| Windows (.exe) | 2026-12-01T13:51:36 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T13:52:43 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-3104cae-windows (22319816 byte) |
| artefatto | TutorProva-0.1.0-3104cae-macos (21020065 byte) |

Il commit del pacchetto di audit differisce da 3104cae **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 3104cae -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
