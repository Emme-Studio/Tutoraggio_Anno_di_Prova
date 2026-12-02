# Audit giro 36 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0f8d70-5c0c-83eb-bdb3-4330e805bdf2 (sforzo Alto). Commit esaminato:
`8bbf6e5` (codice di `0894693`). Risposta: 41 635 caratteri. Letti per intero §1–4.4, cioè le due schede dei rilievi
(circa 10 500 caratteri). Il resto non è stato riletto per questa sintesi.

## Controlli d'arbitrato preliminari

- **E2:** superato. Il revisore dichiara 208 file e l'impronta esatta.
- **E1:** non applicabile (1 Alto, 1 Medio).
- **E10:** entrambi i rilievi sono riprodotti dall'autore con test rossi nel browser (`ROSSO_SU_bff08fa.txt`). Il
  commit `bff08fa` registra soltanto il pacchetto e ha lo stesso codice di `0894693`.

## Verdetto

8,5/10 (giro 35: 8,5), **non idoneo**.

Indicazione strutturale: le protezioni sulle risposte tardive non erano applicate in modo uniforme all'assistente.
Il revisore raccomanda una disciplina comune che distingua letture, scritture e generazione di contenuti.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G36-01 | Media | L'errore di una richiesta all'assistente si perde se l'utente cambia sezione durante la richiesta | Riprodotto nel browser |
| G36-02 | Alta | Ponte: una preparazione precedente arrivata dopo sostituisce il messaggio più recente da copiare | Riprodotto nel browser |

## Arbitrato

Entrambi i rilievi sono accolti. Sono la stessa forma di difetti già corretti altrove (G30-02, G35-02 §4.2). Al
giro 35, cercando i punti in cui un errore va in un riquadro non più presente, non avevo incluso l'assistente: il suo
errore non passava dallo schema `errore.textContent = …`, che era quello che avevo cercato.
