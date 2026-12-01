# Audit giro 20 — sintesi della risposta di ChatGPT

Terzo dei 4 giri di D-050. Conversazione: https://chatgpt.com/c/6b0e8ceb-8f54-83ed-a0bc-38a62194bf23 (sforzo Alto).
Commit esaminato: `0e5a772` (codice di `f650bf1`, rev25). Risposta: 38 819 caratteri; letti per intero E2,
verdetto, problemi strutturali, rilievi (§0–3), coerenza (inizio del §10), giudizio e test T1–T8 (§12); dell'esame
file per file e dei criteri (§4–9) ho letto le righe che citano i rilievi; il §11 l'ho letto solo all'inizio. Il
revisore allega un inventario in TSV che non ho scaricato.

## Controlli d'arbitrato preliminari

- **E2:** 146/146 ancoraggi, SHA-256 dell'archivio `a34090bb…` esatto, 1 789 843 byte, CRC superato. Funzioni e righe
  citate (`_testo_paragrafo` con i due segnaposto, `_attaccato`, `_occorrenza_intera`, `_contiene`, `_unisci_testi`)
  presenti nel commit inviato.
- **E1:** non applicabile (1 Critico, 1 Medio).
- **E10:** entrambi riprodotti dall'autore con test rossi (`ROSSO_SU_223b627.txt`; 223b627 differisce da 0e5a772
  solo per il pacchetto e STATO.md); G20-01 fino al compito approvato con natura «documento».
- Limiti dichiarati dal revisore: suite completa non eseguita (Flask); 767 test superati in un'esecuzione parziale;
  discriminazioni non rieseguite.

## Verdetto

8/10 (giro 19: 8), **non ancora idoneo**. 1 rilievo Critico, 1 Medio. Indicazione strutturale: la separazione
(nessuna concatenazione) non garantisce la validità probatoria; serve una rappresentazione esplicita dei segmenti non
citabili.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G20-01 | Critica | Un run interamente barrato « Entro il 20 dicembre 2026 », con gli spazi dentro i due segnaposto, resta citabile: «trovata» e natura «documento» | Riprodotto fino al compito; stessa forma con doppio barrato, apice, pedice, posizione, barrato da uno stile, e con un pezzo della frase |
| G20-02 | Media | `_unisci_testi` salta in silenzio gli elementi che non sono oggetti e prende come testo vuoto un blocco scelto senza «text» | Riprodotto (Anthropic e Gemini) |
