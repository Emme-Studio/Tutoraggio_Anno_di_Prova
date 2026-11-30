# Audit giro 6 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0dc6cc-0ad0-83eb-89b8-09604384618f (sforzo Alto).
Commit esaminato: `96190be` (codice di `6c412d8`, rev11). Risposta letta per intero: 67 336 caratteri, in due parti
(34 000 + 33 336).

## Controlli d'arbitrato preliminari

- **E2:** il revisore ha confrontato tutti i 93 file con le impronte (93/93; sha256 dell'archivio d9665de5… esatto).
  Righe e funzioni citate (`scambio.scrivi`, `config.scrivi_impostazioni`, `valida_integrita` sulle pagine,
  `proposte._verifica_una`, `_estrai_docx`, `esporta` foglio Ore, `app.js` vista Condivisione, `carica_da_bytes`,
  `COLLAUDO_LIVELLO_C.md` C4, fixture `pieno`) esistono nel commit inviato. Superato.
- **E1:** non applicabile (9 rilievi, 2 Critici).
- **E10:** sette rilievi dichiarati «riprodotti», due da analisi statica: ciascuno riprodotto dall'autore (vedi
  `RIMEDIAZIONE.md`).
- Limiti dichiarati dal revisore: Flask, waitress, keyring e Chromium non installabili (niente rete); eseguiti 217
  test passati su 248 raccolti in due esecuzioni parziali (i falliti e gli errori sono dovuti alle dipendenze
  mancanti, non contati come difetti); CI e storia git non verificabili.

## Verdetto

6,5/10 (giro 5: 5,5), **non ancora idoneo**, giro 7 necessario. 9 rilievi oggettivi: 2 Critici, 2 Alti, 3 Medi,
2 Bassi. Nessuna preferenza conteggiata. Tema: atomicità della singola funzione ma non dell'operazione completa
(scrittura del file di scambio, impostazioni); validazione delle entità ma non delle relazioni (pagine); messaggi più
assertivi delle evidenze.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dichiarata |
|---|---|---|---|
| G6-01 | Alta | `scambio.scrivi`: istantanea atomica ma pubblicazione no; con due scritture concorrenti la più vecchia può sostituire la più recente nella cartella condivisa | Riprodotto |
| G6-02 | Critica | `config.scrivi_impostazioni` legge-modifica-scrive senza blocco e con file temporaneo di nome fisso: un cambio di modello concorrente riaccende l'assistente appena spento | Riprodotto |
| G6-03 | Critica | Il ripristino accetta righe di `testo_pagina` oltre il numero di pagine (o più righe per un documento senza pagine); la verifica delle citazioni le considera «trovate» | Riprodotto |
| G6-04 | Alta | `_estrai_docx` non legge intestazioni, piè di pagina e tabelle annidate, senza avvisi; l'interfaccia dichiara «testo estratto per intero» | Riprodotto |
| G6-05 | Media | Foglio Ore dell'Excel: colonna «Esito» del TOTALE = «sì» quando è sotto soglia (0 ore → «sì») | Riprodotto |
| G6-06 | Media | Vista Condivisione: «Esito dell'ultima sincronizzazione: riuscita» anche con esito `assente` (visibile nella schermata 16) o `parziale` | Codice + schermata |
| G6-07 | Media | `carica_da_bytes` registra come nome originale il nome sanificato del file temporaneo; il test relativo accetta qualunque nome che finisca in `.txt` | Riprodotto |
| G6-08 | Bassa (oggettivo) | Collaudo C4 chiede la natura «documento» con l'inserimento a mano, che dà sempre «utente» | Analisi statica |
| G6-09 | Bassa (oggettivo) | Fixture `pieno` dichiarata «dati in ogni tabella» senza giorni di servizio; riga inerte `dominio.imposta_giorni_mese` (F5) | Analisi statica |

## Rimediazione del giro 5 secondo il revisore

G5-02, G5-05, G5-06: nessuna regressione. G5-01, G5-03, G5-04: corretti nel perimetro originale, con casi più ampi
aperti (G6-01, G6-03, G6-04). G5-07: parzialmente risolto (G6-06 è della stessa famiglia).

## Raccomandazioni

Tre famiglie di test trasversali: proprietà di concorrenza su ogni lettura-decisione-scrittura (con `Interferenza`);
integrità relazionale (esistenza, appartenenza, cardinalità, intervallo); coerenza della rappresentazione (una sola
funzione che interpreta un esito, usata da intestazione, dettaglio, messaggi, esportazioni). 12 test proposti.

## Fonti dal vivo

DM 226/2022 aperto sul PDF dell'USR Lazio: 25 regole conformi (art. 13 c. 2 trasmissione del portfolio, cc. 1–3
colloquio e test). OpenAI (gpt-6-luna esiste), Anthropic (claude-haiku-5-5), Gemini (gemini-3.8-flash), Ollama:
endpoint e formati coerenti; verifica documentale, non chiamate reali. DPR 62/2013 su Normattiva.
