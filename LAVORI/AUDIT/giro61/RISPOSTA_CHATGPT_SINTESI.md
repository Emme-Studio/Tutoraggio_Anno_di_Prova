# Audit giro 61 — sintesi della risposta di ChatGPT

- **Conversazione:** https://chatgpt.com/c/6b11f750-5bbc-83ed-a0f7-27997816875b (inviato il 4/12 alle 00:13, risposta
  dopo 7 min 13 s di elaborazione; letta quando la lunghezza della pagina era stabile da 10 secondi).
- **Commit esaminato:** 351b5af (codice 2bc5ca8, rev67).
- **E2 / T1:** ZIP 2 258 955 byte, SHA-256 13f2b0f8… coincidente; 306 file, tutti gli ancoraggi corrispondenti
  (il revisore ha controllato tutti i 306, adottando la convenzione di conteggio delle righe del generatore).
- **Test:** la suite intera non è stata eseguita (mancano dipendenze nel suo ambiente); eseguiti 5 moduli,
  92 passed. Dichiarato, non dedotto.
- **Verdetto:** 8,5/10 (giro 60: 8,5); non ancora idoneo. 0 Critici, **2 Alti condizionati**, 0 Medi, 0 Bassi,
  0 preferenze. Criterio di arresto non raggiunto.

## Rilievi

| ID | Gravità | Sintesi | Verifica dell'autore sul codice |
|---|---|---|---|
| G61-01 | Alta (cond.) | `_togli_precedente`: se dopo un salvataggio fallito anche la lettura della chiave precedente solleva `NoKeyringError`, l'esito è «nessuna»; nessun avviso, mentre la chiave precedente può tornare quando il portachiavi torna disponibile | Confermato: `chiavi.py` riga 130, `return "nessuna" if _senza_portachiavi(e) else "incerta"`. Un errore di lettura non prova l'assenza |
| G61-02 | Alta (cond.) | Stato non verificabile del portachiavi mostrato come assenza: `leggi_chiave` restituisce None anche per un errore di lettura o un portachiavi non raggiungibile; l'API dà `false`, l'interfaccia scrive «Nessuna chiave salvata.» e nasconde «Elimina la chiave», proprio quando una chiave precedente può esserci | Confermato: `chiavi.py` righe 153–159, `rotte.py` riga 525, `app.js` righe 1252 e 1258 |

## Proposte del revisore

- G61-01: con un errore nella prima lettura, esito «incerta» (ramo già gestito da `imposta_chiave`).
- G61-02: `stato_chiave(servizio)` → `{presente, solo_sessione, stato_portachiavi}` con `stato_portachiavi` in
  {presente, assente, non_verificabile}, letto sotto lo stesso blocco; l'API aggiunge `stato_portachiavi`;
  l'interfaccia distingue i quattro casi, mostra un avviso per lo stato non verificabile e per «sessione + chiave
  salvata nel portachiavi», e offre «Elimina la chiave» anche quando lo stato non è verificabile.
- Test di regressione proposti (`PortachiaviIntermittente`).

## Pattern strutturale indicato

Confusione fra «assente» e «non verificabile» lungo la catena portachiavi → Python → API → interfaccia. Stessa
famiglia dei giri 58–60, in rami non coperti dalle correzioni precedenti.
