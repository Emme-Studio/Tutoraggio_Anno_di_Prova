# Evidenze della CI (GitHub Actions) — commit 06b2bb3 (rev44)

Commit del codice verificato dalla CI: `06b2bb3` (ramo `sviluppo`), hash completo con `git rev-parse 06b2bb3`.
Esecuzioni: Test automatici run 46815277407, Eseguibili run 46815277438 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 02/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1200 passed in 157.59s (0:02:37) |
| Test (macos-latest) | 1200 passed in 248.66s (0:04:08) |
| Test (windows-latest) | 1200 passed in 436.53s (0:07:16) |
| Windows (.exe) | 2026-12-02T05:12:39 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-02T05:13:54 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-06b2bb3-windows (22328576 byte) |
| artefatto | TutorProva-0.1.0-06b2bb3-macos (21031889 byte) |

Il commit del pacchetto di audit differisce da 06b2bb3 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 06b2bb3 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
