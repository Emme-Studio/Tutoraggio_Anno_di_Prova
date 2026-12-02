# Audit giro 40 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0fcc80-e4a4-83eb-95de-881a4a00493b (sforzo Alto). Commit esaminato:
`96ede29` (codice di `c09391d`). Risposta: 42 507 caratteri. Letti per intero:

- §1–3, cioè verdetto, struttura e tabella;
- le tre schede dei rilievi;
- §5.1–5.3, cioè i criteri C, I e A;
- §10, la coerenza interna;
- §12, il giudizio sul giro successivo e i test di fallimento.

§4, §6–9 e §11 non sono stati riletti per questa sintesi.

## Controlli d'arbitrato preliminari

- **E2:** superato. Il revisore dichiara 220 file, con dimensione, SHA-256 e tutti gli ancoraggi coincidenti.
- **E1:** il verdetto non ha rilievi Alti o Critici. Va quindi trattato con sospetto e verificato per primo.
  - Il revisore dichiara esplicitamente i limiti del suo esame. Non ha potuto installare Flask, quindi non ha eseguito
    la suite completa né i test dell'interfaccia. Non ha completato la rilettura semantica dello storico.
  - Non dichiara chiusi G39-01 e G39-02 in modo indipendente.
  - Ha comunque riprodotto un difetto nuovo con un test rosso.
  - L'assenza di rilievi Alti vale quindi solo nel perimetro che il revisore dichiara, e non è un'attestazione.
- **E10:** i tre rilievi sono riprodotti dall'autore con test rossi (`ROSSO_SU_564ef98.txt`). Il commit `564ef98`
  registra soltanto il pacchetto e ha lo stesso codice di `c09391d`.

## Verdetto

8,5/10 provvisorio (giro 39: 8,5), **non ancora idoneo**. Nessun Critico, nessun Alto.

Indicazione strutturale del revisore: atomicità delle letture composite lato Python (TOCTOU). Per il giro 41 il
revisore raccomanda un giro circoscritto ai tre rilievi, senza nuove funzioni né modifiche architetturali estese.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G40-01 | Media | `ponte.prepara` rilegge il nome di un documento già letto. Se nel frattempo è stato eliminato, cade con `TypeError` | Riprodotto (test di dominio) |
| G40-02 | Bassa, oggettivo | Il titolo di N15 dice «di norma 6 ore», mentre il DM e `ORE_NAZIONALI` dicono un massimo ordinario («non superano») | Confronto con il codice |
| G40-03 | Bassa, oggettivo | Il test delle date annuali non riconosce «31-10-2026» né «2026/2027» | Riprodotto |

## Arbitrato

I tre rilievi sono accolti.

- **G40-01:** è una doppia lettura che avevo lasciato in `ponte.py`, anche se la dichiarazione era già calcolata da
  `blocco_documenti`.
- **G40-02:** il confronto è con la regola già scritta nel programma (`ORE_NAZIONALI`, «di norma non superano 6 ore
  complessive»). Il testo dell'art. 7 c. 2 citato dal revisore non l'ho verificato di persona sul testo primario. La
  correzione allinea il titolo alla regola esistente e non cambia la fonte citata.
- **G40-03:** è il test che ho aggiunto al giro 39, e copriva meno formati di quanto dichiarasse.
