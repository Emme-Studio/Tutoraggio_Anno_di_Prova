# Audit giro 13 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0e2fe1-5484-83ed-8003-e7c4c05920f3 (sforzo Alto).
Commit esaminato: `9e94cb6` (codice di `2e98314`, rev18). Risposta letta per intero: 62 247 caratteri, in due parti
(31 000 + 31 247).

## Controlli d'arbitrato preliminari

- **E2:** 118/118 nomi e impronte, SHA-256 dell'archivio `4b291302…` esatto, CRC superato. Funzioni e righe citate
  presenti nel commit inviato.
- **E1:** non applicabile (5 rilievi, 1 Critico).
- **E10:** ogni rilievo riprodotto dall'autore con un test rosso (`ROSSO_SU_b7bf0e7.txt`; b7bf0e7 differisce da
  9e94cb6 solo per il pacchetto e STATO.md), G13-01 fino al compito approvato con natura «documento».
- Limiti dichiarati dal revisore: suite completa non eseguita (dipendenze); gruppi parziali passati; prove di
  discriminazione non rieseguite; schermate in composizione.

## Verdetto

8,0/10 (giro 12: 8,7), **non ancora idoneo**. 5 rilievi oggettivi: 1 Critico, 1 Alto, 2 Medi, 1 Basso. Tema:
normalizzazione delle citazioni che cambia il senso; regole duplicate e divergenti fra canali; correzioni non estese
alle operazioni simmetriche.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G13-01 | Critica | `_contiene` toglie tutti i trattini: «1-2 dicembre» e «12 dicembre» coincidono; una data falsa risulta «trovata» e, approvata con conferma, entra come «documento» | Riprodotto (anche la sillabazione univa le cifre: «1-\n2» → «12») |
| G13-02 | Alta | `scambio._rev` e la storia usano `_intero` (accetta "2" e 2.0), il ripristino `valida_revisione`; 2**63 dà OverflowError | Riprodotto (anche `ordine` senza massimo) |
| G13-03 | Media | Una pagina della citazione non rappresentabile (10**30, 2**63) entra nella seconda interrogazione: OverflowError | Riprodotto |
| G13-04 | Media | Il rifiuto salva l'esito della creazione («trovata») anche dopo l'eliminazione del documento | Riprodotto |
| G13-05 | Bassa (oggettivo) | 11,999 ore: «12 ore su 12» e «Mancano 0 ore alla soglia» | Riprodotto, e stessa forma per gli incontri (6,001 «6 ore … oltre il limite») e il totale (49,999 «50 su 50 — sotto la soglia») |

## Altre indicazioni del revisore

- Validazione comune degli interi che attraversano il confine JSON–Python–SQLite (`valida_intero_persistente`).
- Regressioni per famiglia (citazioni, revisioni, pagine, decisioni, ore) e prove di discriminazione per ciascuna.
- DM 226/2022: conformi i 24 compiti e i parametri generali; restano aperte le decisioni del committente (Gemini,
  firma degli eseguibili).
