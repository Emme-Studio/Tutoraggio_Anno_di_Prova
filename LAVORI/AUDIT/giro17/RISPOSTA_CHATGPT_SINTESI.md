# Audit giro 17 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0e62c9-88e8-83eb-879d-71aa8f3c2a10 (sforzo Alto).
Commit esaminato: `3dceff1` (codice di `51ace55`, rev22). Risposta letta per intero: 56 598 caratteri, in due parti
(22 000 + 34 598).

## Controlli d'arbitrato preliminari

- **E2:** 134/134 nomi, ordine, impronte e righe; SHA-256 dell'archivio `e692d257…` esatto, 1 755 585 byte; dieci
  punti dell'ancoraggio citati con le impronte. Funzioni e righe citate (`_caselle_docx`, `_TESTO_SPECIALE`,
  `_testo_non_letto`, il ciclo delle intestazioni in `_estrai_docx`) presenti nel commit inviato.
- **E1:** non applicabile (3 rilievi Critici).
- **E10:** tutti e tre riprodotti dall'autore con test rossi (`ROSSO_SU_a4310a6.txt`; a4310a6 differisce da 3dceff1
  solo per il pacchetto e STATO.md), tutti e tre fino al compito approvato con natura «documento».
- Limiti dichiarati dal revisore: suite completa non eseguita (Flask non installabile); 268/268 su sei moduli
  indipendenti e 733 passati in un'esecuzione più ampia (gli altri per dipendenze mancanti); discriminazioni non
  rieseguite. DM 226 aperto sul sito dell'USR Sicilia (il sito del Ministero rispondeva 403): 24/24 compiti coerenti.
- Rimediazione del giro 16: G16-02 risolto; G16-01 risolto in parte (residui G17-01…03).

## Verdetto

7,0/10 (giro 16: 7,0), **non ancora idoneo**. 3 rilievi Critici, tutti nell'estrazione dei Word. Indicazione
strutturale: completezza, fedeltà e pertinenza sono tre proprietà diverse e vanno sorvegliate separatamente; le
esclusioni non erano uniformi fra paragrafi, caselle e controllo. Il revisore propone anche un'alternativa di
progetto che richiede una modifica del contratto **approvata dal committente**: usare il testo estratto solo come
supporto e non far mai derivare da esso, da solo, la natura «documento».

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G17-01 | Critica | Una casella di testo dentro un testo cancellato con le revisioni (`w:del`) entra come testo corrente: `_caselle_docx` non applica le esclusioni dei paragrafi, e il controllo conta solo il testo mancante, non quello aggiunto | Riprodotto fino al compito; stessa forma con `w:moveFrom` |
| G17-02 | Critica | `w:sym` (simbolo) è omesso e invisibile al controllo (che conta solo `w:t`): «2[simbolo] dicembre» → «2 dicembre» | Riprodotto fino al compito; stessa forma con campi data (`w:dayShort`, `w:monthLong`, `w:yearLong`), `w:pgNum`, `w:footnoteReference`, formule `m:oMath`, disegni, elementi sconosciuti |
| G17-03 | Critica | Si leggono tutte le varianti definite di intestazione e piè di pagina, anche quelle non attive (prima pagina senza «Prima pagina diversa»): il testo di un modello riusato entra come contenuto | Riprodotto fino al compito; stessa forma con le pagine pari senza «Pari e dispari diverse» |
