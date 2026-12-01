# Audit giro 26 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0efd96-9d80-83eb-a33f-fd3f8820dab9 (sforzo Alto). Commit esaminato: `d29d32f`
(codice di `8d740b5`). Risposta: 46 588 caratteri; letti per intero §1–3 e le quattro schede del §4; il resto per
le parti che citano i rilievi.

## Controlli d'arbitrato preliminari

- **E2:** superato (archivio e ancoraggi coincidenti secondo il revisore; impronta dell'archivio esatta).
- **E1:** non applicabile (1 Critico, 3 Alti).
- **E10:** tutti e quattro riprodotti dall'autore con test rossi (`ROSSO_SU_9ea4f9c.txt`); G26-01, -02, -03 nel
  browser, G26-04 sul dominio con il cambio di cartella fra lettura e scrittura.
- Il revisore ritiene tecnicamente motivata l'invariante sulle operazioni asincrone proposta nel giro 25, ma non la
  considera approvata dal committente.

## Verdetto

8,0/10 (giro 25: 7), **non idoneo**. Indicazione strutturale: atomicità del database e atomicità dell'operazione
dell'utente non coincidono (invii multipli, risposte fuori ordine, ridisegno durante la compilazione, configurazione
cambiata durante un'operazione composta).

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G26-01 | Alta | Passo 4: la risposta tardiva di una verifica superata disabilita «Avanti» già abilitato dalla verifica attuale | Riprodotto nel browser |
| G26-02 | Critica | Doppio invio del modulo delle ore: due attività, 6 ore peer to peer diventano 12 e la soglia risulta raggiunta | Riprodotto nel browser |
| G26-03 | Alta | La sincronizzazione automatica ricostruisce la vista Ore e cancella senza avviso ciò che l'utente sta scrivendo | Riprodotto nel browser |
| G26-04 | Alta | Una sincronizzazione legge dalla cartella A e scrive nella cartella B se la cartella cambia a metà | Riprodotto sul dominio |
