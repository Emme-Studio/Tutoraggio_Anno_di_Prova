# Audit giro 14 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0e3fd4-14bc-83eb-a580-0878ffb09f8d (sforzo Alto).
Commit esaminato: `8cb6999` (codice di `81d0b6b`, rev19). Risposta letta per intero nella sessione che l'ha ricevuta
(la lunghezza in caratteri non è stata annotata prima del cambio di contesto: non la riporto).

## Controlli d'arbitrato preliminari

- **E2:** il revisore dichiara 122/122 nomi e impronte e lo SHA-256 dell'archivio `1c12a4d6…`, che coincide con il
  MANIFEST inviato. Funzioni citate (`_contiene`, `_normalizza`, `crea_compito`, `aggiorna_percorso`, gli incrementi
  `rev + 1`) presenti nel commit inviato.
- **E1:** non applicabile (3 rilievi, 1 Critico).
- **E10:** ogni rilievo riprodotto dall'autore con un test rosso sul codice del giro (`ROSSO_SU_be3fa84.txt`;
  be3fa84 differisce da 8cb6999 solo per il pacchetto e STATO.md).

## Verdetto

7,0/10 (giro 13: 8,0), **non ancora idoneo**. 3 rilievi oggettivi: 1 Critico, 2 Alti. Tema: la correzione G13-01 ha
tolto le equivalenze dei trattini ma la verifica resta «per sottostringa» e NFKC conserva equivalenze che cambiano il
senso; la regola G13-02 limita le revisioni lette ma non quelle prodotte dagli incrementi; l'ordine dei compiti ha la
stessa forma.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G14-01 | Critica | `_contiene` cerca una sottostringa: «2 dicembre 2026» è dentro «12 dicembre 2026» (e dentro «1-2 dicembre»): «trovata», e approvata entra con natura «documento». NFKC rende «²0» uguale a «20» | Riprodotto, fino al compito approvato |
| G14-02 | Alta | Le revisioni sono validate fino a MAX_REVISIONE in lettura, ma ogni modifica fa `rev + 1` senza controllo: da MAX_REVISIONE l'archivio esce dalla propria regola e il ripristino successivo lo rifiuta | Riprodotto su tutte le famiglie (percorso, definizione, stati, giorni, attività, punti); in più `_valida_altre_entita` controllava solo `rev < 1` per giorni, attività e punti |
| G14-03 | Alta | `crea_compito` calcola `MAX(ordine) + 1` in SQL: con un ordine al massimo SQLite l'inserimento va in errore non gestito (o in un intero non valido) | Riprodotto |

## Indicazioni del revisore per la correzione

- Normalizzazione NFC, non NFKC; confini di parola e di numero intorno alla citazione trovata.
- Una sola funzione che produce la revisione successiva e rifiuta il massimo (409), usata da ogni incremento; il
  controllo d'integrità con lo stesso massimo per ogni entità.
- L'ordine nuovo calcolato in Python con `valida_ordine`, rifiutato al massimo.

## Arbitrato su una parte dell'indicazione G14-01

NFC puro toglierebbe anche equivalenze legittime e frequenti nei PDF (legature «ﬁ», «ﬂ», spazi non separabili,
caratteri a larghezza piena). Adotto una via più stretta della NFKC e più larga della NFC: si applicano solo le
scomposizioni di compatibilità tipografiche, e si escludono quelle che cambiano il valore (`<super>`, `<sub>`,
`<fraction>`, `<circle>`, `<square>`). Il senso del rilievo («²0» ≠ «20») resta soddisfatto e verificato da test;
la scelta è registrata in D-046 perché il revisore la possa contestare.
