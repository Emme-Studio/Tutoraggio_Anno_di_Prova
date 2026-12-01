# Evidenze della CI (GitHub Actions) — commit 8d740b5 (rev32 + correzione del test G25-01)

Commit del codice verificato dalla CI: `8d740b5` (ramo `sviluppo`), hash completo con `git rev-parse 8d740b5`; differisce
da rev32 (`5be4a20`) solo per il test `test_g25_01_salva_cartella_dopo_cambio_di_percorso`, che su Windows partiva prima
del caricamento della pagina (rosso della CI di rev32, run 46686163494: 1 fallito, 1153 passati). Esecuzioni: Test
automatici run 46688797859, Eseguibili run 46688797755 (repository privato Emme-Studio/Tutoraggio_Anno_di_Prova).
Valori copiati dai log dei job il 01/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

**Non eseguito: i test su macOS di questo commit.** Il job «Test (macos-latest)» è stato annullato da GitHub tre volte
(tentativi 1, 2 e 3) dopo circa 15 minuti in coda senza runner e senza alcun passo eseguito; lo stesso era accaduto al
job di rev32. Su macOS è stato eseguito l'eseguibile (`AUTOTEST OK`), non la suite. L'ultima suite verde su macOS è
quella di rev31 (`c75e5d0`, 1144/1144).

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1154 passed in 96.47s (0:01:36) |
| Test (windows-latest) | 1154 passed in 359.75s (0:05:59) |
| Test (macos-latest) | **non eseguito** (3 tentativi annullati da GitHub senza runner) |
| Windows (.exe) | 2026-12-01T16:15:47 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T16:21:47 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-8d740b5-windows (22321020 byte) |
| artefatto | TutorProva-0.1.0-8d740b5-macos (21023261 byte) |

Il commit del pacchetto di audit differisce da 8d740b5 **solo per** `LAVORI/CI_EVIDENZE.md`, `docs/STATO.md` e
`strumenti/audit_contesto_modello.md` (evidenze e modello del contesto d'audit, non eseguiti né dai test né dal
programma). Verificabile con `git diff --name-only 8d740b5 -- tutorprova tests packaging .github` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
