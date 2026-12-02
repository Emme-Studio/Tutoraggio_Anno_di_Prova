# Audit giro 34 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0f6eef-7804-83ed-bb1e-de436c5d2c49 (sforzo Alto). Commit esaminato:
`99d55b0` (codice di `e5615a3`). Risposta: 37 608 caratteri. Letti per intero §1–4.1, cioè le due schede dei rilievi
(circa 10 500 caratteri). Il resto non è stato riletto per questa sintesi.

## Controlli d'arbitrato preliminari

- **E2:** superato. Il revisore ha confrontato tutti i 202 file (anche il CRC) e trovato l'impronta esatta.
- **E1:** non applicabile (1 Alto, 1 Medio).
- **E10:** G34-01 è riprodotto dall'autore con un test rosso nel browser (`ROSSO_SU_2f5a3de.txt`). Il commit `2f5a3de`
  registra soltanto il pacchetto e ha lo stesso codice di `e5615a3`.
- **G34-02** riguarda il test G33-02: il test rafforzato è rosso sul codice congelato.
- **Incidente di processo:** una prima versione del test G34-01 era verde anche sul codice congelato, perché
  attendeva il messaggio del primo salvataggio invece del secondo. L'ho trovata con la verifica del rosso e corretta
  prima di registrare l'esito.

## Verdetto

8,5/10 (giro 33: 8), **non idoneo**.

Indicazione strutturale: serializzare le scritture non garantisce che la vista sia fresca. Una vista ricostruita
durante una scrittura non deve tornare operativa con i dati letti prima della scrittura stessa.

Il revisore non ritiene necessaria un'invariante nuova del contratto per questo punto.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G34-01 | Alta | Una vista ricostruita durante un salvataggio torna operativa con il valore vecchio: un secondo «Salva la cartella» rimette la cartella precedente | Riprodotto nel browser |
| G34-02 | Media | Il test G33-02 non verifica che il valore mostrato coincida con quello salvato | Test rafforzato, rosso sul congelato |

## Arbitrato

Entrambi i rilievi sono accolti.

G34-01 viene dall'assunzione scritta in `aggiornaDopoScrittura`: «la vista è cambiata, quella nuova ha letto i dati
da sé». È vera se l'utente è passato a un'altra sezione; non lo è se la stessa sezione è stata ridisegnata prima che
la scrittura finisse.
