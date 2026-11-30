# Evidenze della CI (GitHub Actions) — commit 0b2d0cf

Commit del codice verificato dalla CI: `0b2d0cfb42ef9b06193b9b115de39c0de6acd122` (ramo `sviluppo`).
Esecuzioni: Test automatici run 46399925130, Eseguibili run 46399925110 (repository privato
Emme-Studio/Tutoraggio_Anno_di_Prova). Valori copiati dai log delle esecuzioni il 30/11/2026.

| Job | Esito |
|---|---|
| Test (ubuntu-latest) | 204 passed in 39.20s |
| Test (windows-latest) | 204 passed in 69.73s (0:01:09)
 |
| Test (macos-latest) | 204 passed in 86.07s (0:01:26) |
| Windows (.exe) | 2026-11-30T10:27:03 AUTOTEST OK 0.1.0
 |
| macOS (.app) | 2026-11-30T10:32:57 AUTOTEST OK 0.1.0 |
| artefatto | TutorProva-0.1.0-0b2d0cf-macos (20958884 byte) |
| artefatto | TutorProva-0.1.0-0b2d0cf-windows (22256574 byte) |

Il commit del pacchetto di audit differisce da 0b2d0cf **solo per file di documentazione e di evidenza**
(`LAVORI/CI_EVIDENZE.md`, `LAVORI/DISCRIMINAZIONE.md`, `docs/GUIDA_UTENTE.md`,
`strumenti/audit_contesto_modello.md`); nessun file in `tutorprova/`, `tests/`, `packaging/` o `.github/`.
Verificabile con `git diff --stat 0b2d0cf -- tutorprova tests packaging .github` (uscita vuota).
