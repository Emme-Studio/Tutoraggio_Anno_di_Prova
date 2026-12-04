# Audit giro 62 — sintesi della risposta di ChatGPT

- **Conversazione:** https://chatgpt.com/c/6b120e38-baa4-83eb-92b9-c29b99b32bac (inviato il 4/12 alle 01:50; letta
  quando la lunghezza della pagina era stabile da 10 secondi).
- **Commit esaminato:** 2728a7a (codice 0d68e25, rev68).
- **E2 / T1:** integrità del pacchetto superata (310 file, registro file per file allegato dal revisore).
- **Test:** suite intera non eseguita nel suo ambiente (dipendenze mancanti); 92 test di 5 moduli eseguiti, verdi.
- **Verdetto:** 8,5/10 (giro 61: 8,5); non idoneo per il criterio di arresto. 0 Critici, **1 Alto condizionato**,
  0 Medi, 0 Bassi.

## Rilievo

| ID | Gravità | Sintesi | Verifica dell'autore sul codice |
|---|---|---|---|
| G62-01 | Alta (cond.) | `_elimina` toglie la chiave della sessione **prima** di cancellare quella del portachiavi. Se la cancellazione fallisce (503), la chiave salvata in precedenza diventa subito quella in uso (`leggi_chiave` legge il portachiavi quando la sessione è vuota), contro ciò che l'utente vede; e l'interfaccia, sull'errore, non rilegge lo stato (`aggiornaDopoScrittura` solo nel ramo riuscito) | Confermato: `chiavi.py` riga 194 `_SESSIONE.pop(servizio, None)` prima del blocco get/delete/get e dei due `raise ErroreDominio(..., 503)`; `app.js`, gestore di «Elimina la chiave»: nessuna rilettura nel ramo d'errore |

## Proposte del revisore

- Togliere la chiave della sessione solo negli esiti riusciti o con l'avviso già previsto (portachiavi non
  raggiungibile); nei 503 il messaggio dice che la chiave della sessione resta in uso.
- Interfaccia: dopo un errore dell'eliminazione, rileggere la sezione se l'utente non sta scrivendo, altrimenti
  avvisare; non usare `aggiornaDopoScrittura` (direbbe «Salvataggio completato»).
- Alternativa che il revisore dichiara di non introdurre unilateralmente: bloccare ogni chiave dopo un'eliminazione
  fallita (nuovo stato applicativo).
