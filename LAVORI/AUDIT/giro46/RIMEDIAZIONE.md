# Rimediazione del giro 46 di audit

Base congelata: commit `0b07e72` (codice di `e20c595`). I test rossi sono stati eseguiti su `bffa791`, che registra
soltanto il pacchetto del giro 46 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto). Contratto dei dati v27.

Rilievi ricevuti: 3 (Alto 1, Medio 1, Basso oggettivo 1). Accettati: 3. Scartati: 0. Rimandati: 0.

Decisioni del committente:
- Nessuna nuova decisione necessaria (D-082).
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E10:** riprodotti con test rossi sul codice di e20c595 (`ROSSO_SU_bffa791.txt`, worktree separato: 5 falliti per
  la ragione attesa). Il sesto test, di controllo, era già verde: la tolleranza per le graffe chiuse prima del JSON.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su bffa791) | Prove di discriminazione |
|---|---|---|---|---|---|
| G46-03 | Alta | Corretto | `estrai_json` decodifica per intero il contenuto del primo recinto: se è malformato, la risposta si rifiuta. Fuori dai recinti accetta solo un oggetto che non stia dentro una graffa rimasta aperta (`_profondita_graffe`, che ignora le graffe tra virgolette). La tolleranza voluta resta: testo con graffe chiuse prima del JSON. Ponte e richiesta diretta usano la stessa funzione | `test_giro46.py::test_g46_03_json_malformato_rifiutato`, `…_con_testo_intorno`, `…_nel_recinto` | G46-03 |
| G46-01 | Media | Corretto | Il contatore delle ore lavora in un contesto decimale con 1000 cifre di precisione. Basta per qualunque somma di valori ammessi: un float ha al più 17 cifre significative ed esponenti fino a 10^-324 | `…_somma_esatta_anche_con_addendi_minimi` | G46-01 |
| G46-02 | Bassa | Corretto | Il foglio Ore ha una colonna «Valore esatto» (testo) con la somma decimale su cui il programma decide l'esito, per categoria e per il totale. «Ore registrate» resta numerica e sommabile (Excel ha 15 cifre di precisione) | `…_valore_esatto_nel_foglio_excel` | G46-02 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altre estrazioni da testo libero:** `estrai_json` è l'unica. La usano il ponte, il piano del coordinatore e le
   uscite dei subagenti.
2. **Altri calcoli decimali fuori dal contesto ad alta precisione:** tutti i calcoli delle ore passano da
   `contatore_ore`. L'avviso delle ore fuori anno riceve il valore già sommato.

## Test esistenti modificati

- `test_giro6.py::test_g6_05_esito_totale_ore_xlsx`: cercava l'esito nell'ultima colonna della riga TOTALE. Dopo la
  nuova colonna «Valore esatto» lo cerca per intestazione («Esito»). L'asserzione è la stessa.

## Prove di discriminazione

- Nuove (3): G46-03, G46-01, G46-02.
- Riposizionate: G6-05, G41-01-excel (righe del foglio Ore con la nuova colonna).
- Totale: 482 prove (479 + 3 nuove).

## Numeri

- Suite: 1244 test verdi su Linux (1238 + 6 in `tests/test_giro46.py`), eseguita prima delle prove.
- Prove di discriminazione: 482, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- G46-03: se una risposta ha testo con una graffa aperta e mai chiusa prima del JSON valido, ora si rifiuta. Prima
  si accettava. È il prezzo di non prendere frammenti, e il messaggio dice di controllare la risposta.

## Non eseguito

- Test su macOS e Windows per questo commit: dipende dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- Collaudo di livello C (A2, H22–H34): da eseguire a cura del committente.
