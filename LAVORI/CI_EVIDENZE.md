# Evidenze della CI (GitHub Actions) — commit 4091647 (rev23)

Commit del codice verificato dalla CI: `4091647` (ramo `sviluppo`), hash completo con `git rev-parse 4091647`.
Esecuzioni: Test automatici run 46592373642, Eseguibili run 46592373656 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 01/12/2026 (orari UTC).
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati. Tutti i job verdi al primo tentativo; nessun test saltato.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1003 passed in 81.21s (0:01:21) |
| Test (windows-latest) | 1003 passed in 259.48s (0:04:19) |
| Test (macos-latest) | 1003 passed in 105.45s (0:01:45) |
| Windows (.exe) | 2026-12-01T06:42:33 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-01T06:43:21 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-4091647-windows (22308482 byte) |
| artefatto | TutorProva-0.1.0-4091647-macos (21013144 byte) |

Il commit del pacchetto di audit differisce da 4091647 **solo per** `LAVORI/CI_EVIDENZE.md`, `docs/STATO.md` e
`docs/DECISIONI.md` (evidenze e registro: in DECISIONI è stata aggiunta la riga D-050, decisione del committente;
nessuno dei tre è eseguito dai test o dal programma). Verificabile con
`git diff --name-only 4091647 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
