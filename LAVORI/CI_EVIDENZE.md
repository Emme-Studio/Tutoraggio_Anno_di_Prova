# Evidenze della CI (GitHub Actions) — commit 4a6b7ca (rev33)

Commit del codice verificato dalla CI: `4a6b7ca` (ramo `sviluppo`), hash completo con `git rev-parse 4a6b7ca`.
Esecuzioni: Test automatici run 46709502576, Eseguibili run 46709502384 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 01/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

**Non eseguito: i test su macOS di questo commit.** Al momento della preparazione del pacchetto il job «Test
(macos-latest)» era ancora in coda senza runner (come nei tre tentativi annullati di 8d740b5 e in quello di rev32). Su
macOS è stato eseguito l'eseguibile (`AUTOTEST OK`), non la suite. L'ultima suite verde su macOS è quella di rev31
(`c75e5d0`, 1144/1144).

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1158 passed in 81.59s (0:01:21) |
| Test (windows-latest) | 1158 passed in 368.19s (0:06:08) |
| Test (macos-latest) | **non eseguito** (in coda senza runner) |
| Windows (.exe) | 2026-12-01T18:00:21 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T18:01:11 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-4a6b7ca-windows (22320490 byte) |
| artefatto | TutorProva-0.1.0-4a6b7ca-macos (21024560 byte) |

Il commit del pacchetto di audit differisce da 4a6b7ca **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 4a6b7ca -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
