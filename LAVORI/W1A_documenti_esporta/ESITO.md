# ESITO W1A_documenti_esporta

## Fatto
- `tutorprova/documenti.py`: carica_documento, carica_da_bytes, copertura, testo, elenco_documenti, elimina_documento (quarantena), estrazione PDF (pypdf), DOCX (python-docx, paragrafi e tabelle in ordine, pagina 1, `pagine = NULL`), TXT/MD (pagina 1), altri formati con avviso. Errori di estrazione = avvisi. Funzione di servizio `leggi_documento`.
- `tutorprova/esporta.py`: scadenzario_xlsx (fogli Scadenzario/Ore/Punti aperti), scadenze_ics, backup_json, ripristina_json, confronto_canonico.
- `tests/test_documenti.py` (11 test) e `tests/test_esporta.py` (6 test). PDF di prova scritto a mano nei test (nessuna dipendenza nuova), DOCX con python-docx.
- Scelte dichiarate (nessun bivio di perimetro, vedi sotto): parametri opzionali `oggi=` (xlsx) e `adesso=` (ics) per test deterministici; `schema` del backup = `tutorprova.backup/<SCHEMA_VERSIONE>`; nello xlsx la riga 1 porta la data di esportazione, intestazioni in riga 2, dati dalla riga 3; "Stato tutor/neoassunto" vuoto se non significativo per il proprietario; `file_interno` salvato come percorso relativo a `cartella_dati()` (`documenti/<id>_<nome>`); file vuoto e nome senza estensione rifiutati; per PDF le pagine senza testo hanno comunque una riga `testo_pagina` con testo vuoto, così le pagine totali sono note.
- Copertura per DOCX/TXT/MD: pagine_totali = 1; per formati senza estrazione: 0/0.

## File scritti (con sha256)
- 0be3568f363ee5e46d05f8b6c4460de2611793cfe9f6a1c5818d3a2c02796c1a  tutorprova/documenti.py
- fe3727a912a8c27d0a70873b21f53e65139db80c8fbdeea174cc569579c8a023  tutorprova/esporta.py
- fbf37af1c8a8797d345989eed3f3ec91393640f2c0c97dafbd045193467695a9  tests/test_documenti.py
- 52f1c443cc880f78b885d110fe1a5eb2b6d0a42828f6000e3bda828fa003a0a3  tests/test_esporta.py

## Criteri e prove di discriminazione
Comando tipo: perturbazione di una riga di produzione, `pytest` sul test, ripristino da copia, `sha256sum` identico, nuova esecuzione verde (script /tmp/perturba.sh; i sha di ripristino sono quelli sopra).
- C11 `test_originale_intatto`: dopo la copia aggiunta `open(sorgente,"ab").write(b"x")` -> ROSSO "AssertionError: l'originale è stato modificato" (sha e size cambiati). Ripristino sha OK, verde.
- C12 `test_estrazione_pdf_con_scansioni_dichiarate`: `pagine_con_testo` = `totali` -> ROSSO `assert (3 == 3 and 3 == 1)`. Ripristino OK, verde. Seconda perturbazione su `pagine_estratte` = pagine_totali -> stesso rosso. Ripristino OK, verde.
- C19 `test_xlsx`: tolta la colonna "Fonte" -> ROSSO (elenco colonne diverso, "Left contains one more item"). Colore "Chi" sempre verde tutor -> ROSSO `'00C6EFCE'.endswith('D9D9D9')`. Ripristino OK, verde.
- C20 `test_ics`: inclusi anche i compiti senza data -> ROSSO `assert 25 == 4` (eventi vs compiti con scadenza). Ripristino OK, verde.
- C21 `test_backup_roundtrip`: backup_json omette le righe di `punto_aperto` -> ROSSO "tabella punto_aperto vuota nel backup" (è la verifica preliminare del test, non il confronto canonico). Ripristino OK, verde.
  - Limite osservato: se si omette `punto_aperto` sia dal backup sia dal `confronto_canonico` (due perturbazioni coerenti: tolta da TABELLE_BACKUP) il roundtrip diventa rosso per KeyError del test; togliendola solo dal confronto canonico il test resta verde (confronto cieco). Il test non sorveglia dunque che il confronto copra tutte le tabelle; non ho aggiunto un test su questo (fuori dal criterio C21 come scritto).

## Suite completa
`cd /home/claude/tutoraggio_anno_di_prova && python3 -m pytest -q` -> `57 passed in 2.09s` (inclusi i test scritti in parallelo da altri presenti al momento della prova). Prima esecuzione: 3 errori di collezione transitori (`mn.ORE_NAZIONALI` mancante) mentre un altro subagente stava riscrivendo `modello_nazionale.py`/`dominio.py`; scomparsi alla riesecuzione, nessuna mia azione. Mio sottoinsieme: `python3 -m pytest -q tests/test_documenti.py tests/test_esporta.py tests/test_dominio.py tests/test_modello.py` -> 38 passed.

## NON provato / limiti
- Gira come root: `chmod 444` sull'originale non impedisce la scrittura, quindi la parte "sola lettura" del test non prova il rifiuto del sistema operativo (prova solo che il caricamento riesce e che permessi, mtime e sha restano uguali). Non provato con un utente non privilegiato, né su Windows/macOS.
- Il file .ics non è stato importato in un calendario reale (Outlook, Google, Apple); verificato solo con un parser minimo scritto da me e con i vincoli CRLF/75 ottetti. DTEND esclusivo scelto secondo RFC 5545, non verificato in client reali.
- Lo xlsx non è stato aperto in Excel/LibreOffice (solo riletto con openpyxl); colori e larghezze non ispezionati a occhio.
- PDF reali (scansioni, cifrati, con font strani) non provati: solo PDF minimi scritti a mano e un file non-PDF. DOCX provato solo con paragrafi e una tabella semplice (celle unite non provate).
- ZIP/XLSX/PPTX/immagini: solo conservati, nessuna estrazione (come da incarico). Solo l'immagine PNG finta è stata provata.
- Nessun test di concorrenza e di ripristino di backup molto grandi. La `testo()` con max_caratteri più piccolo della prima pagina restituisce testo vuoto e `troncato=True` (non taglia mai a metà pagina).
- Nessun test dell'integrazione HTTP (non è mio compito).

## Bivi incontrati (rimando a BLOCCHI.md)
Nessun bivio di perimetro: BLOCCHI.md non creato. Le scelte di dettaglio sono elencate in "Fatto".
