# Audit giro 53 — sintesi della risposta di ChatGPT

- **Conversazione:** https://chatgpt.com/c/6b10f2f7-47c0-83ed-832c-15edefe0d9d7
- **Commit esaminato:** `91e77d8`, cioè il codice di `5982d6b` più le evidenze CI. Contratto v27.
- **Risposta:** testo integrale in `RISPOSTA_CHATGPT.md`, letto per intero (§0–12 e T1–T8). La coda (fine del §12 e
  T1–T8) è stata estratta a parte, perché l'estrazione completa della pagina si interrompeva lì.
- **Allegato del revisore non aperto:** il registro dei 273 file (§4).

## Controlli d'arbitrato preliminari

- **E2: superato.** 273 file su 273, impronte e righe coincidenti, SHA-256 esatto (`0d5f6f13…98cf`). Il revisore
  conta le righe con la stessa convenzione del generatore del pacchetto, dopo averla verificata nel codice.
- **E1: applicabile in parte.** Nessun Critico né Alto. Però il revisore riproduce i cinque rilievi con esecuzioni
  sul codice ricevuto, quindi l'esame c'è stato.
- **E10: i cinque rilievi sono riprodotti dall'autore** con test rossi sul commit congelato
  (`ROSSO_SU_91e77d8.txt`).

## Verdetto

- **Voto:** 8,5/10 (giro 52: 8,8). **Quarto giro consecutivo senza Critici e senza Alti.**
- **Giudizio:** non ancora favorevole alla pubblicazione definitiva, perché restano cinque difetti oggettivi.
- **Suite:** il revisore non ha potuto installarla (mancano Flask, waitress e keyring). Ha eseguito sottoinsiemi
  e riportato i 1453 verdi della CI, senza averli rieseguiti.

Indicazione strutturale del revisore: la validazione resta parziale ai confini fra componenti. Lo mostrano un
indirizzo accettato dal validatore e rifiutato dalla libreria HTTP, una risposta presa per prova d'identità, un valore
accettato in scrittura e scartato in lettura, un messaggio costruito su impostazioni diverse da quelle usate.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G53-01 | Media | `url_locale` non controlla il percorso: accetta caratteri non ASCII, sequenze `%` malformate e la barra rovescia, poi la richiesta fallisce | Riprodotto (7 indirizzi) |
| G53-02 | Bassa (oggettivo) | Il messaggio per Ollama non raggiungibile rilegge l'indirizzo dalle impostazioni invece di usare quello della richiesta. Se nel frattempo cambiano, dice «nessuna richiesta è stata inviata» dopo averla inviata. Inoltre afferma che Ollama «non risulta avviato», che un errore di connessione non prova | Riprodotto |
| G53-03 | Bassa (oggettivo) | La rotta accetta un modello per il ponte (che non ne ha), e la lettura poi lo scarta: scrittura e lettura non coincidono | Riprodotto con la rotta |
| G53-04 | Media | L'avvio prende per un'istanza del programma qualunque servizio locale che risponda `{"ok": true}` su `/api/salute`: apre quell'indirizzo e non avvia il programma. Un test esistente richiedeva proprio questo, con un'applicazione «finta». L'autotest, se manca la versione, usa quella attesa | Riprodotto (6 risposte estranee, redirezione, versione diversa nell'autotest) |
| G53-05 | Media | Un file di blocco con porta `1e309` fa cadere l'avvio. Booleani, numeri con la virgola e stringhe diventano una porta | Riprodotto (8 contenuti) |

## Altro

- **Raccomandazione del revisore sul percorso.** Raccomanda un giro 54. Aggiunge che, dopo 53 iterazioni, l'audit
  statico ripetuto non sostituisce il collaudo operativo. Le verifiche che indica come ancora necessarie:
  - suite eseguita in modo indipendente;
  - I10 su tutti i canali;
  - I13 dinamica, con risposte fuori ordine;
  - collaudo dell'interfaccia con misure di layout;
  - collaudo di livello C;
  - corrispondenza fra il commit della CI e quello distribuito.
- **Test di fallimento:**
  - T1: sì.
  - T2: sì, è G53-02.
  - T3, T5, T6, T7: no.
  - T4: non verificato, per le dipendenze mancanti.
  - T8: no, con i limiti che dichiara.
