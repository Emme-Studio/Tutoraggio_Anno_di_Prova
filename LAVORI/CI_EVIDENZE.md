# Evidenze della CI (GitHub Actions) — commit 0894693 (rev42)

Commit del codice verificato dalla CI: `0894693` (ramo `sviluppo`), hash completo con `git rev-parse 0894693`.
Esecuzioni: Test automatici run 46800132111, Eseguibili run 46800132118 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 02/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1193 passed in 163.01s (0:02:43) |
| Test (macos-latest) | 1193 passed in 246.03s (0:04:06) |
| Test (windows-latest) | 1193 passed in 404.11s (0:06:44) |
| Windows (.exe) | 2026-12-02T03:08:05 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-02T03:09:09 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-0894693-windows (22328366 byte) |
| artefatto | TutorProva-0.1.0-0894693-macos (21029942 byte) |

Il commit del pacchetto di audit differisce da 0894693 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 0894693 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
