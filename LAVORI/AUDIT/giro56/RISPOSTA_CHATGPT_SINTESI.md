# Audit giro 56 — sintesi della risposta di ChatGPT

- **Conversazione:** https://chatgpt.com/c/6b11425e-81f0-83eb-914d-87ad3ef8acf1
- **Commit esaminato:** `bdca96c`, cioè il codice di `a2701c0` più le evidenze CI. Contratto v27.
- **Risposta:** letta nelle parti che servono all'arbitrato: §1–3, i due rilievi per intero, §12 e T1–T8. Prima di
  leggerla ho verificato che la generazione fosse conclusa (lunghezza stabile, nessun pulsante di arresto).
- **Parti lette solo di passaggio:** §4–§11. Il testo integrale **non è salvato in questa cartella**: resta nella
  conversazione.

## Controlli d'arbitrato preliminari

- **E2: superato.** 286 file su 286 (T1), SHA-256 coincidente.
- **E1: non applicabile.** C'è un rilievo Alto.
- **E10: i due rilievi sono riprodotti dall'autore** con test rossi sul commit congelato (`ROSSO_SU_bdca96c.txt`).

## Verdetto

- **Voto:** 8,7/10 provvisorio (giro 55: 8,0). **Non ancora idoneo.**
- **Rilievi:** 1 Alto e 1 Medio; nessun Critico, nessun Basso.
- **Correzioni del giro 55:** il revisore dice che hanno corretto il percorso ordinario e il recupero delle
  transazioni orfane prima di una scrittura. Restano scoperti due casi.
- **Indicazione strutturale:** non riscrivere, ma verificare in modo sistematico la macchina a stati delle
  transazioni, con la proprietà che ogni evento SQL deve garantire:
  - BEGIN: nessuna operazione iniziata;
  - SAVEPOINT: nessuna operazione interna iniziata;
  - COMMIT: nessun dato non confermato mostrato;
  - ROLLBACK: nessuna lettura della transazione orfana;
  - ROLLBACK TO: transazione esterna annullata;
  - RELEASE: nessuna conferma silenziosa della parte fallita.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G56-01 | Alta | Se dopo il COMMIT fallisce anche il ROLLBACK, la transazione orfana resta leggibile: `riga` e `righe` non la controllano. Il programma dice che la scrittura è fallita e poi la mostra, per esempio il profilo in `/api/stato`, finché non arriva la transazione successiva | Riprodotto con `imposta_profilo` e `leggi_profilo`, e con `riga`, `righe` ed `esegui` |
| G56-02 | Media | RELEASE fallito dopo una parte interna riuscita: l'operazione interna risulta fallita, ma il COMMIT esterno la salva. La mia rimediazione del giro 55 aveva descritto questo caso come innocuo, ed era sbagliato: il chiamante riceve un'eccezione, quindi la parte non deve essere salvata | Riprodotto |

## Altro

- **Raccomandazione del revisore:** un giro 57.
- **Test di fallimento:**
  - T1: sì.
  - T2, T3, T5, T6: non rilevati.
  - T4: non verificabile, per le dipendenze mancanti.
