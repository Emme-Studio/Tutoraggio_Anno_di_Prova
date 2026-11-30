# File di stato del progetto

> Cresce per sezioni, una per sessione. Nessuno riscrive o cancella le sezioni precedenti (§6.3).

Versionamento: modo = ibrido ; eventi automatici = commit alla generazione (rev00), commit dopo ogni giro di audit corretto e riverificato, push solo sul ramo `sviluppo`. Merge su `main`, etichette di versione e rilasci: solo su richiesta del committente.

## Sessione 1 — 2026-11-30 (Opus, presidiata, poi autonoma)

- Quesiti sottoposti al committente uno per uno: decisioni D-001…D-010.
- Scritti: contratto dati v1, criteri di accettazione C01–C35, registro decisioni.
- Repository GitHub: **non ancora creato** (la sessione non può creare repository; richiesto al committente).
- Repository creato dal committente: `Emme-Studio/tutoraggio_anno_di_prova`; ramo di lavoro `sviluppo`.
- Commit rev00 (nucleo) e incarichi ondata 1; push su `sviluppo`.
- Lanciati 4 subagenti Sonnet in parallelo (W1A documenti/esporta, W1B scambio, W1C AI, W1D avvio/pacchetti/CI).
- Modelli AI proposti aggiornati da fonti ufficiali (D-018): la prima bozza aveva nomi superati.
- Strumento `strumenti/prova_discriminazione.py`: 10/10 prove sul nucleo discriminano (C01–C04, C07, C08, C10, I3, I4, C13).
- **Difetto dello strumento trovato e corretto (§2.2):** una perturbazione della stessa lunghezza
  scritta nello stesso secondo lasciava in `__pycache__` un `.pyc` ritenuto valido dopo il ripristino,
  e il "verde dopo" falliva su codice già ripristinato (C04). Correzione: `-B` e
  `PYTHONDONTWRITEBYTECODE=1`. Conseguenza da verificare (§4.2): le prove di discriminazione dichiarate
  dai subagenti possono avere lo stesso difetto → si rieseguono tutte con lo strumento alla raccolta.
- **Interferenza scoperta (§4.2, §7.1.1):** W1A ha visto 3 errori di raccolta transitori ("ORE_NAZIONALI mancante") mentre
  `strumenti/prova_discriminazione.py` perturbava `modello_nazionale.py`/`dominio.py`. Verificato con `git diff`: i file
  del nucleo sono identici al commit. Regola aggiunta: **le prove di discriminazione sui file condivisi si eseguono solo
  quando nessun'altra sessione sta lavorando nel repository** (sono scritture su file comuni, anche se temporanee).
- **Consolidamento ondata 1 (presidiato):** suite 144 → 146 test verdi dopo due test aggiunti dal PM.
  - Strumento di discriminazione rieseguito sui moduli dei subagenti: C11, C14, C15, C16, C21, C23, C24 discriminano.
  - **C17 non discriminava** (§1): il test sorvegliava solo record già presenti; un file altrui poteva *inserire*
    record nuovi attribuiti al ruolo locale senza che nessun test se ne accorgesse (la difesa c'era, la sorveglianza no).
    Aggiunto `test_record_nuovo_attribuito_al_ruolo_locale_ignorato`: ora discrimina.
  - **C21 parziale:** il confronto canonico non sorvegliava la copertura delle tabelle. Aggiunto test che confronta
    l'elenco del backup con lo schema reale (`sqlite_master`): discrimina.
  - Anthropic `anthropic-version`: D-019. Bivi dei subagenti: D-020.
  - NON provato in questa fase: servizi AI reali, portachiavi Windows/macOS, build Windows/macOS (partirà con il push).
