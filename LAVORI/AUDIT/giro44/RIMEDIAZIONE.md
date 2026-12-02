# Rimediazione del giro 44 di audit

Base congelata: commit `b5b7192` (codice di `875626f`). I test rossi sono stati eseguiti su `d4d28a0`, che registra
soltanto il pacchetto del giro 44 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto). Contratto dei dati v27.

Rilievi ricevuti: 3 (Medio 2, Basso oggettivo 1). Accettati: 3. Scartati: 0. Rimandati: 0.

Decisioni del committente:
- Nessuna nuova decisione necessaria (D-080).
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E10:** i tre rilievi sono riprodotti con test rossi sul codice di 875626f (`ROSSO_SU_d4d28a0.txt`, worktree
  separato: 4 falliti, per la ragione attesa).

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su d4d28a0) | Prove di discriminazione |
|---|---|---|---|---|---|
| G44-01 | Media | Corretto | Il contatore restituisce, accanto alle ore mostrate (arrotondate senza contraddire il confronto, G13-05), le ore effettive per categoria (`ore_effettive`) e il totale effettivo (`totale_effettivo`). Il foglio Ore dell'Excel usa questi valori, quindi le celle si sommano al totale e al registrato | `test_giro44.py::test_g44_01_ore_excel_sommabili` | G44-01, G44-01-totale |
| G44-02 | Bassa | Corretto | Le ore mancanti le calcola il dominio (`mancanti`), sottraendo in decimale il valore effettivo: 12 − 11,99 = 0,01 esatto. L'interfaccia le mostra così come arrivano. Una singola attività si mostra al millesimo (`fmtOre`): 11,999 resta «11,999», non diventa «12» | `…_mancanti_sul_valore_effettivo`; `test_ui.py::test_g44_02_mancanti_e_attivita_esatte` | G44-02, G44-02-interfaccia, G44-02-riga |
| G44-03 | Media | Corretto | Ogni esecuzione di pytest del runner usa una cache dei compilati nuova e vuota (`PYTHONPYCACHEPREFIX` su una cartella temporanea), oltre a `-B`. Nessun `.pyc` preesistente può sostituire il sorgente perturbato o ripristinato | `…_runner_non_usa_pyc_preesistenti` (sorgente della stessa lunghezza e con la stessa data del `.pyc`) | G44-03 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altri valori arrotondati usati come numeri:**
   - nell'interfaccia non resta nessuna sottrazione dalle ore mostrate (cercati `soglia -`, `- c.ore`,
     `- d.contatore`);
   - i giorni di servizio sono interi;
   - il totale mostrato resta arrotondato solo per la lettura, mentre l'Excel porta quello effettivo.
2. **Altri esecutori di pytest negli strumenti:** `pacchetto_audit.py` raccoglie i test senza perturbazioni, quindi
   un bytecode vecchio non può falsarne l'esito. Nessuna modifica.

## Effetto sulle prove dei giri precedenti

L'esito 470/470 del giro 43 era stato ottenuto con il runner precedente.

- Il difetto G44-03 può produrre solo falsi «non discrimina», come precisa anche il revisore. Un «discrimina» richiede
  il rosso con il sorgente perturbato e il verde dopo il ripristino.
- Le 476 prove di questo giro sono eseguite con il runner corretto.

## Test esistenti modificati

- `test_ui.py::test_g42_02_04_barra_ore_accessibile_e_ore_minime`: la riga di un'attività di 0,001 ore ora si
  mostra al millesimo (G44-02). L'attesa passa da «meno di 0,01» a «0,001»: resta positiva, mai «0», come chiedeva
  G42-02.
  - L'ho scoperto dalla suite completa, che è risultata rossa su questo test, e non prima.
  - La prova G42-02-interfaccia è riposizionata su `fmtOre`.

## Prove di discriminazione

- Nuove (6): G44-01, G44-01-totale, G44-02, G44-02-interfaccia, G44-02-riga, G44-03.
- Riposizionata: G42-02-interfaccia.
- Totale: 476 prove (470 + 6 nuove). Prima esecuzione completa 474/476; le 2 prove sul test G42 sono state rieseguite dopo la correzione dell'attesa (dettaglio in `LAVORI/DISCRIMINAZIONE.md`).

## Numeri

- Suite: 1236 test verdi su Linux (1232 + 3 in `tests/test_giro44.py` + 1 in `tests/test_ui.py`).
- Prove di discriminazione: 476, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- Invariati.

## Non eseguito

- Test su macOS e Windows per questo commit: dipende dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- Collaudo di livello C (A2, H22–H34): da eseguire a cura del committente.
