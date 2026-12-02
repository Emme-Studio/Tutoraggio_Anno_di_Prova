# Audit giro 48 — sintesi della risposta di ChatGPT

- **Conversazione:** https://chatgpt.com/c/6b1068a7-b428-83ed-84de-f95cbfc14206
- **Commit esaminato:** `118b5ab`, cioè il codice di `a41a983` più le evidenze della CI. Contratto dei dati v27.
- **Risposta:** 45 758 caratteri, letta per intero (§0–12 e T1–T8).
- **Non letto:** l'allegato del revisore `AUDIT48_registro_253_file.md` (non scaricato né aperto).

## Controlli d'arbitrato preliminari

- **E2: superato.** Il revisore riscontra 253 file su 253, con impronte coincidenti e SHA-256 dello zip esatto
  (`53061f6a…a20d1`). I dieci punti di ancoraggio che cita corrispondono all'inventario.
- **E1: non applicabile.** Ci sono tre rilievi Alti.
- **E10: tutti e cinque i rilievi sono riprodotti dall'autore** con test rossi sul commit congelato
  (`ROSSO_SU_118b5ab.txt`).
  - Su G48-04 il revisore dice di aver osservato la perdita del testo in Chromium con l'`app.js` originale. Il mio
    test lo conferma: sul commit congelato il campo del nome resta attivo durante il ripristino.
  - Il test che ho aggiunto per il passo 5 era già verde sul commit congelato. Lì le note delle voci erano già
    bloccate dalla chiave del primo avvio (D-072).

## Verdetto

- **Voto:** 8,0/10 (giro 47: 8,7). **Non ancora idoneo.**
- **Rilievi:** 3 Alti, 1 Medio, 1 Basso oggettivo.
- **Suite:** il revisore non ha potuto installare Flask. Ha eseguito 965 test: 10 falliti, 98 errori, 1 saltato,
  che attribuisce tutti a dipendenze mancanti.

Indicazioni strutturali del revisore:

1. La validazione del parser si basa su un riconoscimento euristico (la chiave JSON nel frammento) invece che su una
   proprietà generale. Inoltre il decodificatore Python accetta chiavi ripetute e costanti non JSON.
2. Il blocco asincrono è applicato al singolo riquadro, mentre la risposta ridisegna l'intera schermata.
3. Le prove di discriminazione del giro 47 sorvegliano le forme già viste, non la proprietà generale.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G48-01 | Alta | Un contenitore rimasto aperto fa rifiutare la risposta solo se contiene qualcosa come «"chiave":». Una risposta valida seguita da «{» si accetta e crea una proposta | Riprodotto (anche «[»). Il revisore ha ragione sull'euristica che avevo introdotto io al giro 47 |
| G48-02 | Alta | `json.loads` accetta chiavi ripetute (vale l'ultima) e NaN o Infinity: una risposta ambigua si interpreta invece di rifiutarsi | Riprodotto, anche nel recinto. Trovato dall'autore nella stessa forma: un numero come 1e400 diventa infinito |
| G48-03 | Media | Un JSON molto annidato solleva `RecursionError` invece di un errore che spiega | Riprodotto. Stessa forma in altri ingressi JSON: risposte dei servizi, file di scambio, backup, impostazioni (il ripristino rispondeva 500) |
| G48-04 | Alta | Primo avvio: durante il ripristino del backup il modulo del profilo resta utilizzabile, e il testo scritto si perde all'arrivo della risposta. È una violazione di I13. Stessa forma, non riprodotta dal revisore, al passo 2: «Nuovo percorso» resta attivo durante l'importazione | Riprodotto, compresa l'occorrenza del passo 2, e anche nel verso opposto: durante la creazione del profilo il ripristino restava utilizzabile |
| G48-05 | Bassa (oggettiva) | Il testo del ripristino promette «tutti i tuoi dati», ma il backup non contiene i file dei documenti | Riscontrato |

## Altro

- **Fonti dei campi di conclusione delle API (G47-02).** Il revisore riferisce di aver aperto la documentazione
  ufficiale dei quattro servizi e di aver trovato i valori usati dal codice.
  - Per Ollama non ha riscontrato in modo esplicito il valore `length`.
  - Nel codice `length` serve solo a scegliere il messaggio. Qualunque valore diverso da `stop` si rifiuta comunque.
- **DM 226/2022.** Il revisore lo ha confrontato di nuovo sulla copia USR Lazio e dichiara le 24 voci coerenti.
- **T2: sì.** Riguarda le affermazioni interne di completezza del parser e del ripristino, cioè G48-01, G48-02 e
  G48-05.
- **T3, T5, T6, T7: no**, limitatamente a ciò che ha verificato. **T4: no** nel suo ambiente, per le dipendenze
  mancanti.
- **§12.** Il revisore sconsiglia di continuare ad aggiungere un test per ogni variante. Chiede proprietà generali
  per due aree:
  - la completezza e la non ambiguità del JSON;
  - la conservazione delle modifiche durante le operazioni asincrone.

  Per la prima ho aggiunto la prova generativa che propone (un secondo oggetto interrotto in ogni punto). Per la
  seconda la regola è ora «il blocco copre tutta la schermata che verrà ridisegnata», applicata a ogni operazione
  del primo avvio.
