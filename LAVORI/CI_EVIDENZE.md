# Evidenze della CI (GitHub Actions) — commit 04460e1 (rev10)

Commit del codice verificato dalla CI: `04460e1aacebbb01e831424f434ee1ea702a0658` (ramo `sviluppo`).
Esecuzioni: Test automatici run 46473873003, Eseguibili run 46473873035 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 30/11/2026.
La suite gira con `-W error::pytest.PytestUnhandledThreadExceptionWarning`; in CI `keyring`, `git` e Chromium
sono installati.

Nota: al primo tentativo il job macOS degli eseguibili è rimasto in coda ed è stato annullato da GitHub dopo
15 minuti senza essere assegnato a una macchina (nessun log, nessun passo eseguito). Rilanciato (tentativo 2):
verde. Il job Windows è stato rieseguito nello stesso rilancio: verde in entrambi i tentativi.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 255 passed in 61.67s (0:01:01) |
| Test (windows-latest) | 255 passed in 157.53s (0:02:37) |
| Test (macos-latest) | 255 passed in 102.12s (0:01:42) |
| Windows (.exe) | 2026-11-30T17:30:36 AUTOTEST OK 0.1.0 |
| macOS (.app) | 2026-11-30T17:47:24 AUTOTEST OK 0.1.0 (tentativo 2) |
| artefatto | TutorProva-0.1.0-04460e1-windows (22278377 byte) |
| artefatto | TutorProva-0.1.0-04460e1-macos (20983140 byte) |

Il commit del pacchetto di audit differisce da 04460e1 **solo per questi file**: `LAVORI/CI_EVIDENZE.md`,
`docs/STATO.md` (evidenze) e i due modelli testuali del pacchetto di audit `strumenti/audit_contesto_modello.md`,
`strumenti/audit_prompt_modello.md` (versione del contratto citata: v4; non sono eseguiti né dai test né dal
programma). Verificabile con
`git diff --name-only 04460e1 -- tutorprova tests packaging .github strumenti/*.py strumenti/*.json` (uscita vuota).
