# Evidenze della CI (GitHub Actions) — commit e5615a3 (rev40)

Commit del codice verificato dalla CI: `e5615a3` (ramo `sviluppo`), hash completo con `git rev-parse e5615a3`.
Esecuzioni: Test automatici run 46783184444, Eseguibili run 46783184570 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 02/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1189 passed in 145.76s (0:02:25) |
| Test (macos-latest) | 1189 passed in 219.08s (0:03:39) |
| Test (windows-latest) | 1189 passed in 386.26s (0:06:26) |
| Windows (.exe) | 2026-12-02T00:58:15 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-02T00:59:05 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-e5615a3-windows (22327111 byte) |
| artefatto | TutorProva-0.1.0-e5615a3-macos (21028245 byte) |

Il commit del pacchetto di audit differisce da e5615a3 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only e5615a3 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
