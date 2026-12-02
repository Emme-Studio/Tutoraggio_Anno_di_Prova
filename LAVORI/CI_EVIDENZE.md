# Evidenze della CI (GitHub Actions) — commit c09391d (rev46)

Commit del codice verificato dalla CI: `c09391d` (ramo `sviluppo`), hash completo con `git rev-parse c09391d`.
Esecuzioni: Test automatici run 46833313924, Eseguibili run 46833313765 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 02/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi; eseguibili costruiti e collaudati su entrambi al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1206 passed in 184.99s (0:03:04) |
| Test (macos-latest) | 1206 passed in 280.07s (0:04:40) |
| Test (windows-latest) | 1206 passed in 388.16s (0:06:28) |
| Windows (.exe) | 2026-12-02T07:32:19 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-02T07:33:22 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-c09391d-windows (22330043 byte) |
| artefatto | TutorProva-0.1.0-c09391d-macos (21032710 byte) |

Il commit del pacchetto di audit differisce da c09391d **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only c09391d -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
