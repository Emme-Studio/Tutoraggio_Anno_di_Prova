# Evidenze della CI (GitHub Actions) — commit 2f0d828 (rev79)

Commit del codice verificato dalla CI: `2f0d828` (ramo `sviluppo`), hash completo con `git rev-parse 2f0d828`.
Esecuzioni: Test automatici run 47415417048, Eseguibili run 47415417041 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 04/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi. Tutti i job al primo tentativo. (La CI del commit precedente, rev78 10f06eb,
era fallita su Windows con 1 test su 1615: vedi LAVORI/AUDIT/giro71/RIMEDIAZIONE.md.)

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1617 passed in 210.72s (0:03:30) |
| Test (macos-latest) | 1617 passed in 301.90s (0:05:01) |
| Test (windows-latest) | 1617 passed in 455.89s (0:07:35) |
| Windows (.exe) | 2026-12-04T20:09:22 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-04T20:10:19 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-2f0d828-windows (22351121 byte) |
| artefatto | TutorProva-0.1.0-2f0d828-macos (21057555 byte) |

Il commit del pacchetto di audit differisce da 2f0d828 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 2f0d828 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
