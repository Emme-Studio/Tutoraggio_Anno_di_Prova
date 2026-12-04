# Audit giro 71 (conferma dopo la chiusura del giro 70) — sintesi e arbitrato

- **Conversazione:** https://chatgpt.com/c/6b12f853-1f4c-83ed-8f64-3b7a99ac71ba (inviato il 4/12 alle 18:29; letta
  quando la lunghezza della pagina era stabile da 10 secondi).
- **Commit esaminato:** 03ae03c (codice aa9b4f4, rev77).
- **Verdetto:** 9,0/10; «idoneo a proseguire verso il collaudo di livello C». **0 Critici, 0 Alti**, 1 Medio, 2 Bassi
  (oggettivi). Terzo giro consecutivo senza Alti (69, 70, 71).

## Controllo E1

Il revisore dichiara di aver riprodotto i tre casi sulle funzioni del programma. Per G71-03 la conseguenza HTTP l'ha
ricostruita dal codice, senza fare una richiesta reale. Ho verificato le citazioni: `config.py` righe 163–175
(«il file è bloccato da un altro programma» dopo ogni `OSError` di `os.replace`) e righe 38–39 (la stessa
spiegazione per `EEXIST` e `ENOTDIR`); `documenti.py` righe 531–534 (cartella temporanea e `write_bytes` senza
gestione degli errori). L'esame c'è stato.

## Rilievi

| ID | Gravità | Sintesi | Verifica dell'autore |
|---|---|---|---|
| G71-01 | Bassa (oggettivo) | Impostazioni: ogni `OSError` nella sostituzione del file è spiegato come «file bloccato da un altro programma», anche se al suo posto c'è una cartella (riprovare non serve) | Confermato |
| G71-02 | Bassa (oggettivo) | `cartella_dati`: con un file in una cartella più a monte del percorso (`ENOTDIR`), il messaggio dice che il file sta al posto della cartella dei dati o di «documenti» | Confermato (stessa voce per `EEXIST` e `ENOTDIR`, da me al giro 70) |
| G71-03 | Media | Caricamento di un documento: la creazione della cartella temporanea e la scrittura del file provvisorio possono dare un `OSError` grezzo (per esempio disco pieno), mostrato come errore imprevisto | Confermato su `documenti.py` |

## Regola applicata (decisione delle 18:27)

Nessun Critico né Alto: correggo il Medio e i due Bassi, senza altri giri di audit, e mi fermo.
