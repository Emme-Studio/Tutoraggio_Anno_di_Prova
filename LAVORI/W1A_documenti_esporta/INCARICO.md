# Incarico W1A — Documenti ed esportazioni

Leggi prima `LAVORI/REGOLE_COMUNI.md`.

## File tuoi (esclusivi)
- `tutorprova/documenti.py`
- `tutorprova/esporta.py`
- `tests/test_documenti.py`
- `tests/test_esporta.py`
- `LAVORI/W1A_documenti_esporta/` (ESITO.md, BLOCCHI.md, file di prova generati dai test vanno in tmp_path, non qui)

## Mandato

### documenti.py
- `carica_documento(a, ruolo, percorso_id, tipo, percorso_file: str | Path) -> dict`
  - verifica che il tipo sia in `modello_nazionale.TIPI_DOCUMENTO` e che il file esista (altrimenti `ErroreDominio`);
  - estensioni ammesse: `.pdf`, `.docx`, `.txt`, `.md`, `.xlsx`, `.pptx`, `.zip`, `.png`, `.jpg`, `.jpeg` (altre → errore leggibile);
  - calcola sha256 dell'originale, lo **copia** in `config.cartella_dati()/documenti/<id>_<nome sanificato>` senza mai aprire l'originale in scrittura (I7), ricalcola lo sha256 della copia e se diverso cancella la copia e solleva errore (§2.4);
  - inserisce la riga in `documento`, estrae il testo (sotto) in `testo_pagina`, imposta `checklist` del tipo a `caricato` (usa `dominio.imposta_checklist` dopo l'inserimento);
  - restituisce il documento con `pagine`, `pagine_estratte` (pagine con testo non vuoto) e `avvisi` (lista di stringhe, es. "pagine senza testo estraibile: 3, 7 — probabilmente scansioni").
- `carica_da_bytes(a, ruolo, percorso_id, tipo, nome_file, contenuto: bytes) -> dict` — per l'upload dal browser: scrive in un file temporaneo e richiama `carica_documento`.
- Estrazione testo: PDF con `pypdf` (una riga `testo_pagina` per pagina, pagine numerate da 1); DOCX con `python-docx` (paragrafi e tabelle, tutto come pagina 1, `pagine` = NULL perché il DOCX non ha pagine fisse — dichiaralo nel dato con `pagine = NULL`); TXT/MD come pagina 1; altri formati: nessun testo, avviso "formato senza estrazione del testo". Gli errori di estrazione non devono impedire il caricamento: diventano avvisi.
- `copertura(a, documento_id) -> dict` con `pagine_totali`, `pagine_con_testo`, `caratteri`.
- `testo(a, documento_id, max_caratteri: int | None = None) -> dict` → `{"testo": str con intestazioni "[pagina N]" , "pagine_incluse": [..], "pagine_totali": n, "troncato": bool}`; se tronca, tronca a confine di pagina e lo dichiara. Serve all'assistente AI per dichiarare la copertura.
- `elenco_documenti(a, percorso_id)`, `elimina_documento(a, ruolo, documento_id)`: solo chi l'ha caricato; **non cancella** il file interno ma lo sposta in `cartella_dati()/quarantena/` (regola di progetto: nessuna cancellazione), rimuove le righe e, se non resta nessun documento di quel tipo, rimuove la voce `checklist` `caricato`.
- `apri_cartella_documento(...)` NON serve: non farlo.

### esporta.py
- `scadenzario_xlsx(a, ruolo, percorso_id, destinazione: Path) -> Path`: foglio "Scadenzario" con colonne
  `N., Fase, Attività, Chi, Scadenza, Natura scadenza, Giorni mancanti, Stato, Stato tutor, Stato neoassunto, Modulo, Consegna a, Fonte, Note`;
  una riga per compito non eliminato (usa `dominio.elenco_compiti`); colore di riempimento della cella "Chi":
  tutor verde `C6EFCE`, neoassunto azzurro `BDD7EE`, entrambi arancione `F8CBAD`, scuola grigio `D9D9D9`;
  "Giorni mancanti" come **formula** `=E{r}-OGGI()`? NO: in un file esportato la data di esportazione è più onesta. Scrivi il valore calcolato e in testa al foglio la riga "Esportato il AAAA-MM-GG: giorni mancanti calcolati a quella data". Fogli aggiuntivi "Ore" (contatore) e "Punti aperti".
- `scadenze_ics(a, percorso_id, destinazione: Path) -> Path`: VCALENDAR con un VEVENT tutto-il-giorno per compito con scadenza (C20), `UID` stabile = id compito + "@tutorprova", SUMMARY con titolo e chi, DESCRIPTION con fonte e natura della scadenza; righe CRLF e piegate a 75 ottetti come da RFC 5545; nessun evento per compiti senza data o eliminati.
- `backup_json(a) -> dict` e `ripristina_json(a, dati: dict) -> None`: tutte le tabelle tranne `meta` (incluse profilo, percorso, compito, attivita_oraria, giorni_servizio, documento, testo_pagina, checklist, punto_aperto, proposta_ai); `ripristina_json` su archivio vuoto, in una transazione, rifiuta (ErroreDominio) se l'archivio non è vuoto o se `schema` del backup non corrisponde. I file interni dei documenti non sono nel JSON: dichiaralo in un campo `"avvertenza"` del backup.
- `confronto_canonico(a) -> str`: sha256 di una serializzazione canonica di tutte le tabelle (ordinata), usata dai test del roundtrip.

## Criteri da soddisfare (vedi docs/CRITERI_ACCETTAZIONE.md)
C11, C12, C19, C20, C21 — più: originale con permessi di sola lettura caricato senza errori (prova che non lo si apre in scrittura).
Per C12 genera nei test un PDF di 3 pagine con testo (puoi crearlo con `pypdf`/`reportlab` se presente, altrimenti scrivi un PDF minimale a mano) e un DOCX con `python-docx`.

## Criterio di completamento (verificabile)
- I 4 file esistono; `python3 -m pytest -q` dalla radice tutto verde.
- Prove di discriminazione eseguite per C11, C12, C19, C20, C21 e riportate in ESITO.md.
- `LAVORI/W1A_documenti_esporta/` contiene esattamente `INCARICO.md`, `ESITO.md` e, solo se servito, `BLOCCHI.md`.
