# Evidenze della CI (GitHub Actions) — commit dca7818 (rev21)

Commit del codice verificato dalla CI: `dca7818` (ramo `sviluppo`), hash completo con `git rev-parse dca7818`.
Esecuzioni: Test automatici run 46581067407, Eseguibili run 46581067500 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 01/12/2026 (orari UTC).
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati. Tutti i job verdi al primo tentativo; nessun test saltato.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 802 passed in 81.68s (0:01:21) |
| Test (windows-latest) | 802 passed in 321.19s (0:05:21) |
| Test (macos-latest) | 802 passed in 131.69s (0:02:11) |
| Windows (.exe) | 2026-12-01T05:11:52 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T05:13:02 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-dca7818-windows (22305051 byte) |
| artefatto | TutorProva-0.1.0-dca7818-macos (21009677 byte) |

Il commit del pacchetto di audit differisce da dca7818 **solo per** `LAVORI/CI_EVIDENZE.md`, `docs/STATO.md` e
`LAVORI/AUDIT/giro15/RIMEDIAZIONE.md` (evidenze, non eseguite né dai test né dal programma; nella rimediazione è
stata aggiornata solo la nota sui test saltati con l'esito della CI). Verificabile con
`git diff --name-only dca7818 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
