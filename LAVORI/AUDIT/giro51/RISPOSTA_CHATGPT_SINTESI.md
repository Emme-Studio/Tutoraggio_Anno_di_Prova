# Audit giro 51 — sintesi della risposta di ChatGPT

- **Conversazione:** https://chatgpt.com/c/6b10c557-7050-83eb-87fe-168d36b4a12f
- **Commit esaminato:** `499b841`. Contiene il codice di `78e47e7` più le evidenze CI. Contratto v27.
- **Risposta:** 55 022 caratteri. Ho letto i primi 50 000 (la parte salvata) e, a parte, la coda da T6 al bilancio
  finale.
- **Non letto:** l'allegato del revisore `audit51_inventario.md` non è stato aperto.

## Controlli d'arbitrato preliminari

- **E2: superato.** 265 file su 265, impronte e righe coincidenti, SHA-256 esatto (`454e9236…4d55b`).
- **E1: applicabile in parte.** Il revisore non segnala Critici né Alti, ma riporta 4 rilievi riprodotti con
  prove effettive: server HTTP locale, documento caricato nell'archivio, PDF illeggibile. Quindi l'esame c'è stato.
- **E10: tutti e quattro riprodotti dall'autore** con test rossi sul commit congelato (`ROSSO_SU_499b841.txt`).

## Verdetto

- **Voto:** 8,7/10, come al giro 50. **Secondo giro consecutivo senza Critici e senza Alti.**
- **Giudizio:** «favorevole con riserva». Il criterio di arresto non è raggiunto finché Medi e Bassi non sono chiusi
  o rimandati con motivo.
- **Suite:** il revisore non ha potuto installarla per intero. Nell'esecuzione parziale più ampia sono passati 992
  test.

**Indicazione strutturale del revisore:** il problema non è più l'architettura. Restano regole non identiche fra
canali diversi e in condizioni eccezionali. In particolare, il programma produce un'informazione descrittiva
(«incluso», «testo unico») senza verificare la proprietà che quella informazione dovrebbe rappresentare.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G51-01 | Media | In lettura un nome del modello vuoto resta vuoto, mentre la scrittura lo rifiuta. Un indirizzo Ollama non locale viene controllato solo per tipo | Riprodotto il nome vuoto. Sull'indirizzo Ollama vedi l'arbitrato in RIMEDIAZIONE: il controllo vive all'uso e la richiesta si rifiuta con il motivo; il revisore stesso avverte che sostituirlo in silenzio con un altro indirizzo non va bene |
| G51-02 | Media | Una risposta HTTP interrotta (IncompleteRead) esce da `_post` come errore imprevisto | Riprodotto con un server locale |
| G51-03 | Media | Con il limite di caratteri a 1 si trasmette solo «[» e la copertura dice «troncato, ultima pagina tagliata», come se fosse stato fornito testo | Riprodotto. Succede anche con limiti che lasciano passare soltanto l'intestazione (41 caratteri per un testo unico, 11 per una pagina di PDF) |
| G51-04 | Bassa (oggettivo) | Un PDF di cui non si conoscono le pagine viene indicato come «testo unico» nella proposta e nella fonte. La nota dice che il documento «non ha la pagina indicata» | Riprodotto |

## Altro

- **§12.** Il revisore suggerisce di tenere distinti il consolidamento del software e il collaudo del prodotto
  (installazione, uso reale, servizi AI, Windows e Mac). Secondo lui altri audit del solo sorgente non sostituiscono
  il collaudo di livello C.
- **Proposte del revisore che spettano al committente.** Revocare il consenso a Ollama e spegnere l'assistente quando
  l'indirizzo salvato non è valido. Non applicate.
- **Test di fallimento.**
  - T1: sì.
  - T2: sì, sono G51-03 e G51-04.
  - T3, T5, T6, T7: no.
  - T4: non confermabile nel suo ambiente.
  - T8: no. Restano non verificati, e lo dichiara, i riferimenti storici, il testo consolidato del DPR 62/2013 e le
    API commerciali reali.
