# Audit giro 7 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0dd524-60fc-83eb-b3fd-5dd2c1cc2e71 (sforzo Alto).
Commit esaminato: `beec6d5` (codice di `5e2ef0b`, rev12). Risposta letta per intero: 64 041 caratteri, in due parti
(33 000 + 31 041).

## Controlli d'arbitrato preliminari

- **E2:** 96/96 impronte, ordine identico, sha256 dell'archivio 20b63def… esatto. Funzioni citate (`proposte._contiene`
  e `_normalizza`, `subagenti._testo_documento` e `dichiarazione_copertura`, `chiavi.imposta_chiave`, `servizi._post`,
  gestore degli errori di `rotte.py`, `esporta` foglio Scadenzario, `coordinatore.valida_piano`, `ponte._sub`) presenti
  nel commit inviato. Superato.
- **E1:** non applicabile (5 rilievi, 2 Critici).
- **E10:** quattro rilievi riprodotti, G7-03 riprodotto fino all'eccezione (propagazione al registro da lettura del
  codice): riprodotti dall'autore (vedi `RIMEDIAZIONE.md`).
- Limiti dichiarati dal revisore: Flask non installabile; eseguiti 156 test (9 file, tutti verdi); `test_ai.py` non
  concluso nel tempo disponibile; CI e storia git non verificabili.

## Verdetto

7,5/10 (giro 6: 6,5), **non idoneo**, giro 8 necessario. 5 rilievi oggettivi: 2 Critici, 1 Alto, 2 Medi. Tema:
controlli formalmente corretti che danno esito positivo senza che la proprietà sia vera («validazione formale
scambiata per sostanziale»), ai confini fra sottosistemi.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dichiarata |
|---|---|---|---|
| G7-01 | Critica | `_contiene`: la lunghezza minima si controlla prima di togliere i trattini; «----------» diventa la stringa vuota, che è contenuta in ogni testo: citazione «trovata», nessun contrassegno dopo l'approvazione | Riprodotto fino al compito creato |
| G7-02 | Critica | `subagenti`: un PDF illeggibile (pagine None, nessuna riga) è trattato come «testo unico … incluso per intero» nel messaggio all'assistente; non usa la regola unica `limite_pagine_testo` | Riprodotto |
| G7-03 | Alta | Una chiave con caratteri di controllo arriva all'intestazione HTTP; l'eccezione della libreria contiene il valore e il gestore degli errori la scrive nel registro | Eccezione riprodotta, propagazione dal codice |
| G7-04 | Media | Esportazione Excel: openpyxl tronca a 32 767 caratteri senza avviso (titolo di 32 771 → 4 caratteri persi) | Riprodotto |
| G7-05 | Media | `valida_piano` (e `ponte._sub`): un nome di subagente lista o dizionario dà `TypeError` invece di un errore leggibile | Riprodotto |

Osservazione non contata come rilievo: una mutazione della fonte di N01 in «art. 999 c. 999» lascia verde
`test_modello.py` (il test controlla la forma, non il valore); il revisore suggerisce una tabella indipendente delle
fonti attese.

## Rimediazione del giro 6 secondo il revisore

G6-01…G6-09 riscontrati; nessuna regressione. G7-02 è della stessa famiglia di G6-03 ma in un percorso distinto
(la regola unica delle pagine non era usata nella preparazione dei messaggi all'assistente).

## Fonti dal vivo

DM 226/2022 (PDF USR Lazio): 18 disposizioni conformi, art. 13 cc. 1–3. API OpenAI, Anthropic (anche la versione
2026-10-21, non contestata), Gemini (free tier di gemini-3.8-flash confermato), Ollama: coerenti. openpyxl (limite
32 767), RFC 5545, SQLite ALTER TABLE.
