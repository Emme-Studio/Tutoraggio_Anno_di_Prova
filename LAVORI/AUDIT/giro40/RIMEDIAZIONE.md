# Rimediazione del giro 40 di audit

Base congelata: commit `96ede29` (codice di `c09391d`). I test rossi sono stati eseguiti su `564ef98`, che registra
soltanto il pacchetto del giro 40 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto).

Rilievi ricevuti: 3 (Medio 1, Basso oggettivo 2). Accettati: 3. Scartati: 0. Rimandati: 0.

Decisioni del committente:
- Nessuna nuova decisione necessaria (D-074).
- Invariante «I13» e precondizione di revisione nel server: in attesa della risposta del committente.
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (220 file).
- **E1:** nessun rilievo Alto o Critico. Il revisore dichiara di non aver eseguito la suite né i test
  dell'interfaccia: l'assenza di Alti vale nel suo perimetro, non come attestazione (vedi la sintesi).
- **E10:** i tre rilievi sono riprodotti con test rossi sul codice di c09391d (`ROSSO_SU_564ef98.txt`, worktree
  separato: 3 falliti, per la ragione attesa).

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 564ef98) | Prove di discriminazione |
|---|---|---|---|---|---|
| G40-01 | Media | Corretto | `ponte.prepara` usa la dichiarazione di copertura costruita da `blocco_documenti` con lo stesso testo. Non rilegge più il documento | `test_giro40.py::test_g40_01_preparazione_con_documento_eliminato_durante_la_lettura` | G40-01 |
| G40-02 | Bassa | Corretto | Titolo di N15: «Incontri propedeutici e di restituzione finale (di norma non oltre 6 ore complessive)», coerente con `ORE_NAZIONALI["incontri"]` (soglia massima). Fonte invariata | `test_giro40.py::test_g40_02_titolo_n15_dice_il_limite_come_il_dm` | G40-02 |
| G40-03 | Bassa | Corretto | Il controllo delle date annuali riconosce anche giorno-mese-anno con trattini o punti e l'anno scolastico per esteso (`2026/2027`, `2026-2027`). Un test prova i formati, compresi quelli da non confondere con una data («DM 226/2022 art. 13 c. 3», «entro il 31 agosto») | `test_modello.py::test_g40_03_il_controllo_riconosce_i_formati_comuni` | A2-testi-trattini (perturbazione del modello con i formati del revisore) |

## Trovati dall'autore cercando la stessa forma (§4.2)

Ho cercato in tutto `tutorprova/` le letture di una sola riga seguite subito da un indice (`a.riga(...)[...]`),
senza un controllo della riga mancante. Oltre a quella corretta ne restano 3:

- due conteggi (`COUNT(*)`), che restituiscono sempre una riga;
- l'anno scolastico del percorso dentro l'applicazione dello scambio. È dentro la transazione verificata, dopo che il
  percorso è stato letto nella stessa transazione.

Nessuna modifica.

## Test esistenti modificati

- `tests/test_modello.py`: la regola `_DATA_ANNUALE` del test del giro 39 è stata estesa (G40-03). Il test resta
  quello, con più formati riconosciuti.

## Prove di discriminazione

- Nuove (3): G40-01, G40-02, A2-testi-trattini.
- Totale: 450 prove (447 + 3 nuove).

## Numeri

- Suite: 1209 test verdi su Linux (1206 + 2 in `tests/test_giro40.py` + 1 in `tests/test_modello.py`).
- Prove di discriminazione: 450, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- Le schermate in `docs/schermate/` non sono state rigenerate. Se una mostra il titolo di N15, mostra quello
  precedente.
- G40-02: il testo dell'art. 7 c. 2 del DM non l'ho verificato di persona (limite già dichiarato per gli articoli del
  DM).

## Non eseguito

- Test su macOS e Windows per questo commit: dipende dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- Collaudo di livello C (H22–H32): da eseguire a cura del committente.
