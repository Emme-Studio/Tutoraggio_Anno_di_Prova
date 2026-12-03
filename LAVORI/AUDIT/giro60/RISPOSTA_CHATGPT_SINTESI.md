# Audit giro 60 — sintesi della risposta di ChatGPT

- **Conversazione:** https://chatgpt.com/c/6b11ac40-23b8-83eb-ada4-4d5424aae6eb
- **Commit esaminato:** `5b5f478`, cioè il codice di `64acd3c` più le evidenze CI. Contratto v27.
- **Risposta:** completa; ho controllato che la lunghezza fosse stabile prima di leggere. Lette le parti che servono
  all'arbitrato (§1, §3 e i due rilievi). Il testo integrale resta nella conversazione.

## Controlli d'arbitrato preliminari

- **E2: superato.**
- **E10, verifica dell'autore leggendo il codice:**
  - G60-01: `_elimina` esce senza fare nulla se `_kr()` è None, e `imposta_chiave` parte da `precedente = "nessuna"`
    senza averlo verificato quando il portachiavi non è raggiungibile.
  - G60-02: `app.js` riga 1252, «Una chiave è salvata» dipende solo dalla presenza (`/api/chiavi`), che vale anche
    per la sola sessione.
  - Il revisore dice di aver riprodotto G60-01 eseguendo il codice con un backend controllato.
  - **Test rossi sul commit congelato: non ancora scritti** (vedi «Stato»).

## Verdetto

- **Voto:** 8,5/10 (giro 59: 8,0). **Non ancora idoneo.**
- **Rilievi:** 0 Critici, 1 Alto condizionato, 0 Medi, 1 Basso.

| ID | Gravità | Rilievo (in sintesi) |
|---|---|---|
| G60-01 | Alta (condizionata) | Se il portachiavi di sistema non è raggiungibile in quel momento, la chiave precedente non viene né verificata né eliminata, e l'eliminazione risulta riuscita. Quando il portachiavi torna disponibile, la vecchia chiave può tornare attiva |
| G60-02 | Bassa (oggettivo) | Le impostazioni mostrano «Una chiave è salvata» anche per una chiave tenuta solo nella memoria della sessione, che sparirà alla chiusura |

## Stato

- **Non corretto:** il blocco di circa 2 ore scelto dal committente alle 17:40 è finito. La correzione completa, con
  test rossi, prove e CI, non entrava nel tempo.
- **Correzione prevista, non applicata:**
  - con il portachiavi non raggiungibile, l'eliminazione non si dichiara riuscita: dice che una chiave salvata in
    precedenza potrebbe essere ancora nel portachiavi;
  - `imposta_chiave` usa l'esito «incerta» quando non può verificare;
  - `/api/chiavi` distingue «salvata nel portachiavi» da «solo per questa sessione», e l'interfaccia lo mostra.
