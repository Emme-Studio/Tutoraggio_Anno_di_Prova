# Evidenze della CI (GitHub Actions) — commit 2876cc6 (rev39)

Commit del codice verificato dalla CI: `2876cc6` (ramo `sviluppo`), hash completo con `git rev-parse 2876cc6`.
Esecuzioni: Test automatici run 46775512596, Eseguibili run 46775512583 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 02/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1187 passed in 153.01s (0:02:33) |
| Test (macos-latest) | 1187 passed in 233.73s (0:03:53) |
| Test (windows-latest) | 1187 passed in 364.23s (0:06:04) |
| Windows (.exe) | 2026-12-02T00:04:55 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-02T00:06:04 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-2876cc6-windows (22325770 byte) |
| artefatto | TutorProva-0.1.0-2876cc6-macos (21029155 byte) |

Il commit del pacchetto di audit differisce da 2876cc6 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 2876cc6 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
