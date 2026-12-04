# Evidenze della CI (GitHub Actions) — commit eb8595e (rev76)

Commit del codice verificato dalla CI: `eb8595e` (ramo `sviluppo`), hash completo con `git rev-parse eb8595e`.
Esecuzioni: Test automatici run 47354272631, Eseguibili run 47354272594 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 04/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi, tutti i job dei test al primo tentativo. Eseguibili: il job macOS è stato
annullato senza alcun passo eseguito (nessun runner disponibile su GitHub) e rilanciato: eseguibile macOS al secondo
tentativo, Windows al primo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1605 passed in 186.22s (0:03:06) |
| Test (macos-latest) | 1605 passed in 306.43s (0:05:06) |
| Test (windows-latest) | 1605 passed in 415.38s (0:06:55) |
| Windows (.exe) | 2026-12-04T14:29:35 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-04T14:55:45 AUTOTEST OK 0.1.0 (secondo tentativo) |
| artefatto | TutorProva-0.1.0-eb8595e-windows (22350403 byte) |
| artefatto | TutorProva-0.1.0-eb8595e-macos (21055186 byte) |

Il commit del pacchetto di audit differisce da eb8595e **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only eb8595e -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
