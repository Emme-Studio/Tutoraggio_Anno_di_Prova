# Evidenze della CI (GitHub Actions) — commit f87e696 (rev08)

Commit del codice verificato dalla CI: `f87e696b2e13c1f2216ed7c86eabd22c038b3197` (ramo `sviluppo`).
Esecuzioni: Test automatici run 46411756312, Eseguibili run 46411756339 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 30/11/2026.
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`: un'eccezione non gestita in un
thread la farebbe fallire.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 219 passed in 40.35s |
| Test (windows-latest) | 219 passed in 75.89s (0:01:15) |
| Test (macos-latest) | 219 passed in 86.77s (0:01:26) |
| Windows (.exe) | 2026-11-30T11:43:27 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-11-30T11:44:18 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-f87e696-windows (22262227 byte) |
| artefatto | TutorProva-0.1.0-f87e696-macos (20966775 byte) |

Il commit del pacchetto di audit differisce da f87e696 **solo per file di evidenza**
(`LAVORI/CI_EVIDENZE.md`, eventualmente `docs/STATO.md`); nessun file in `tutorprova/`, `tests/`,
`packaging/`, `.github/` o `strumenti/`. Verificabile con
`git diff --stat f87e696 -- tutorprova tests packaging .github strumenti` (uscita vuota).
