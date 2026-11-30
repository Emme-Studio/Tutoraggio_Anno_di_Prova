# Evidenze della CI (GitHub Actions) — commit 7d3bcf1 (rev09)

Commit del codice verificato dalla CI: `7d3bcf16c6b223a50f3a622148d59760d59a9962` (ramo `sviluppo`).
Esecuzioni: Test automatici run 46424683099, Eseguibili run 46424683074 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 30/11/2026.
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`. In CI sono installati `keyring` e
`git`: i test che nell'ambiente del revisore non possono girare (portachiavi, repository temporaneo) qui girano.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 231 passed in 41.58s |
| Test (windows-latest) | 231 passed in 89.05s (0:01:29) |
| Test (macos-latest) | 231 passed in 90.90s (0:01:30) |
| Windows (.exe) | 2026-11-30T13:05:20 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-11-30T13:05:58 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-7d3bcf1-windows (22271048 byte) |
| artefatto | TutorProva-0.1.0-7d3bcf1-macos (20973962 byte) |

Il commit del pacchetto di audit differisce da 7d3bcf1 **solo per questi file**: `LAVORI/CI_EVIDENZE.md`,
`docs/STATO.md` (evidenze) e i due modelli testuali del pacchetto di audit `strumenti/audit_contesto_modello.md`,
`strumenti/audit_prompt_modello.md` (intervallo delle invarianti portato a I1–I12; non sono eseguiti dai test né dal
programma). Nessun file in `tutorprova/`, `tests/`, `packaging/`, `.github/` e nessuno script in `strumenti/`.
Verificabile con `git diff --name-only 7d3bcf1 -- tutorprova tests packaging .github strumenti/*.py strumenti/*.json`
(uscita vuota). Il pacchetto include anche la tabella di ancoraggio con l'impronta di ogni file.
