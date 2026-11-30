# BLOCCHI W2 — bivi incontrati (scelta conservativa dichiarata)

Nessuna modifica a file non miei era necessaria. Osservazione per il PM (non bloccante):
- `documenti.carica_da_bytes` sanifica il nome del file prima di salvarlo: un upload da browser "decreto nomina.txt"
  risulta in elenco come "decreto_nomina.txt" (`nome_originale`). Con `carica_documento` da percorso il nome resta quello vero.

Bivi risolti da me:
1. `/api/verifica-cartella` risponde 200 con `{ok:false, messaggio}` se la cartella non va (non 4xx): è una domanda, non un errore, e non sporca la console del browser.
2. Rotta aggiunta non in tabella: `GET /api/percorsi/<pid>/condivisione` (stato per la UI); `GET /api/percorsi` e `GET /api/percorsi/<pid>/ai/proposte?stato=`.
3. "Ultima lettura" della condivisione = ultima sincronizzazione riuscita da quando il programma è aperto (in memoria); "ultima scrittura" = data del proprio file nella cartella.
4. Importazione: se nella cartella c'è più di un file del collega non ancora importato, rifiuto con elenco dei nomi (campo facoltativo `file`); non scelgo io.
5. Percorso importato: la UI salta i passi 3 e 4 (dati e cartella arrivano dall'importazione) e va ai documenti.
6. Evidenziazione scadenze (passate/entro 7 giorni): solo per compiti non `fatto`/`non_applicabile`, con etichetta testuale oltre al colore.
7. "Da fare" filtra stato complessivo da_fare o in_corso; "Solo i miei" usa `puo_cambiare_stato`.
8. Avviso privacy memorizzato per servizio nelle impostazioni (`ai_privacy_ok`), non in localStorage (la porta cambia a ogni avvio).
9. Test UI: i test che provocano di proposito un rifiuto (400/404) ammettono solo il messaggio del browser "Failed to load resource ... 4xx"; ogni altro errore di console fa fallire il test.
