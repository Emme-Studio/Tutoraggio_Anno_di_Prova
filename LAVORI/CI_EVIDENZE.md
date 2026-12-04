# Evidenze della CI (GitHub Actions) — commit 4e774c3 (rev75)

Commit del codice verificato dalla CI: `4e774c3` (ramo `sviluppo`), hash completo con `git rev-parse 4e774c3`.
Esecuzioni: Test automatici run 47322136308, Eseguibili run 47322136295 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log dei job il 04/12/2026 (orari UTC). La suite gira con
`-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium sono installati.

Suite eseguita su tutti e tre i sistemi. Test automatici: al primo tentativo il job windows ha avuto 1 test fallito
su 1596 (`tests/test_giro8.py::test_g8_02_redirect_non_seguito_e_credenziali_non_inoltrate`: il server di prova locale
è risultato «non raggiungibile» invece di rispondere con il 302 atteso); ubuntu e macOS verdi. Rilanciato il job fallito,
i valori qui sotto sono del secondo tentativo, per tutti e tre i job. La causa del fallimento del primo tentativo non è
stata indagata: il test non tocca il codice cambiato in questo giro e passa al secondo tentativo con lo stesso commit,
ma questo non prova che il test sia stabile. Eseguibili al primo tentativo.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 1596 passed in 188.18s (0:03:08) |
| Test (macos-latest) | 1596 passed in 304.31s (0:05:04) |
| Test (windows-latest) | 1596 passed in 433.74s (0:07:13) |
| Windows (.exe) | 2026-12-04T11:07:37 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-12-04T11:08:36 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-4e774c3-windows (22349227 byte) |
| artefatto | TutorProva-0.1.0-4e774c3-macos (21054080 byte) |

Il commit del pacchetto di audit differisce da 4e774c3 **solo per** `LAVORI/CI_EVIDENZE.md` e `docs/STATO.md`
(evidenze, non eseguite né dai test né dal programma). Verificabile con
`git diff --name-only 4e774c3 -- tutorprova tests packaging .github strumenti` (uscita vuota). Il revisore non ha la
storia git: per questo l'elenco dei file diversi è dichiarato qui e le loro impronte sono nell'inventario.
