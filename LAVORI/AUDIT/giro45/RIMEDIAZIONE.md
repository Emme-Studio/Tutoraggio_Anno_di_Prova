# Rimediazione del giro 45 di audit

Base congelata: commit `8be176a` (codice di `decb613`). I test rossi sono stati eseguiti su `d59f942`, che registra
soltanto il pacchetto del giro 45 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto). Contratto dei dati v27.

Rilievi ricevuti: 2 (Alto 1, Basso oggettivo 1). Accettati: 2. Scartati: 0. Rimandati: 0.

Decisioni del committente:
- Nessuna nuova decisione necessaria (D-081). Il revisore sconsiglia di limitare la precisione delle ore registrate,
  perché sarebbe una modifica del contratto. Non l'ho fatto.
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E10:** riprodotti con test rossi sul codice di decb613 (`ROSSO_SU_d59f942.txt`, worktree separato: 2 falliti,
  per la ragione attesa).

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su d59f942) | Prove di discriminazione |
|---|---|---|---|---|---|
| G45-01 | Alta | Corretto, per la catena | `contatore_ore` legge le singole attività e le somma in decimale (`_ore_decimali`: il valore registrato dalla sua scrittura più breve, 2,222 → 2.222 esatto). Confronti con le soglie, ore mostrate, ore mancanti, totale e ore fuori anno si calcolano tutti su questi decimali, e solo l'uscita torna numero. 0,004 + 2,222 + 9,774 = 12 («soglia raggiunta», anche nell'Excel); 0,4 + 0,1 + 1,1 + 4,4 = 6 («entro il limite») | `test_giro45.py::test_g45_01_soglie_senza_errori_binari` | G45-01; riposizionate C08, R12, G4-08, G43-02, G44-02 |
| G45-02 | Bassa | Corretto | La durata di una singola attività e le ore mancanti si mostrano senza un secondo arrotondamento (`fmtOre`: «11,9999», «0,011»). Sotto il millesimo compare «meno di 0,001». Le ore del contatore restano arrotondate per la lettura, con la regola che non contraddice il confronto (G13-05) | `test_ui.py::test_g45_02_ore_mostrate_senza_secondo_arrotondamento` | G45-02, G45-02-mancanti; riposizionate G42-02-interfaccia, G44-02-interfaccia |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altre somme di quantità non intere:** le ore erano le sole. I giorni di servizio sono interi. Lo scambio e il
   backup trasportano i valori senza sommarli.
2. **Altri confronti con soglie su valori sommati:** solo nel contatore delle ore, ora in decimale. Le soglie dei
   giorni (`soglie_giorni`) lavorano su interi.

## Test esistenti modificati

- Nessuno.

## Prove di discriminazione

- Nuove (3): G45-01, G45-02, G45-02-mancanti.
- Riposizionate (7) sulle righe nuove, con la stessa perturbazione e lo stesso test:
  - C08, R12, G4-08, G43-02, G44-02;
  - G42-02-interfaccia, G44-02-interfaccia.
- Totale: 479 prove (476 + 3 nuove).

## Numeri

- Suite: 1238 test verdi su Linux (1236 + 1 in `tests/test_giro45.py` + 1 in `tests/test_ui.py`). Questa volta
  eseguita per intero prima delle prove di discriminazione.
- Prove di discriminazione: 479, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- Invariati.

## Non eseguito

- Test su macOS e Windows per questo commit: dipende dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- Collaudo di livello C (A2, H22–H34): da eseguire a cura del committente.
