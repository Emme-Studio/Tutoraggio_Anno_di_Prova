# Audit giro 11 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0e15b9-5448-83eb-8f6a-d2abbc53626b (sforzo Alto).
Commit esaminato: `e83585a` (codice di `c683050`, rev16). Risposta letta per intero: 59 551 caratteri, in due parti
(30 000 + 29 551).

## Controlli d'arbitrato preliminari

- **E2:** 110/110 nomi e impronte, SHA-256 dell'archivio `5baeac11…` esatto, CRC superato. Funzioni e righe citate
  presenti nel commit inviato con il contenuto descritto.
- **E1:** non applicabile (5 rilievi, 2 Alti).
- **E10:** ogni rilievo riprodotto dall'autore con un test rosso sul codice del commit esaminato
  (`ROSSO_SU_2d5fbbd.txt`; 2d5fbbd differisce da e83585a solo per il pacchetto e STATO.md). G11-02: l'errore
  nell'interfaccia (lettura di `x.nota` su un elemento null) è dedotto dal codice dal revisore e dall'autore, non
  osservato nel browser; l'accettazione nel ripristino è riprodotta.
- Limiti dichiarati dal revisore: dipendenze non installabili, suite completa non eseguita (91 test di sei moduli
  passati); prove di discriminazione non rieseguite; schermate esaminate come composizione.

## Verdetto

8,5/10 (giro 10: 7,0), **non ancora idoneo**, giro 12 necessario. 5 rilievi oggettivi: 0 Critici, 2 Alti, 2 Medi,
1 Basso. Tema: chiusura delle invarianti nelle operazioni composte (un'approvazione può produrre un archivio che il
programma stesso non ripristina) e validazione strutturale generica invece che per tipo.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G11-01 | Alta | `approva` incorpora nel contenuto salvato qualunque campo delle modifiche: con `{"estraneo": "\x01"}` l'approvazione riesce, `valida_integrita` segnala la proposta e il backup non si ripristina | Riprodotto (6 forme di modifiche) |
| G11-02 | Alta | Il ripristino accetta proposte che l'interfaccia non sa mostrare: `piano: [null]` (l'interfaccia legge `x.nota`), esito «trovata» senza citazione | Riprodotto per il ripristino (17 forme); interfaccia dedotta dal codice |
| G11-03 | Media | Una scadenza 9999-12-31, ammessa, fa fallire l'esportazione ICS (`OverflowError` nel calcolo di DTEND) | Riprodotto |
| G11-04 | Media | Gli elementi del piano del pianificatore conservano i campi estranei inviati dal modello | Riprodotto |
| G11-05 | Bassa (oggettivo) | `POST /api/chiavi/ollama` risponde `presente: true` senza aver salvato nulla | Riprodotto con la rotta |

## Altre indicazioni del revisore

- Definire in un punto unico il contratto semantico delle proposte persistenti per tipo, distinto dallo schema delle
  risposte dei subagenti, e invocarlo in creazione, approvazione e ripristino.
- Test di composizione: dopo ogni operazione dell'assistente l'archivio è valido e il backup si ripristina identico.
- Proposta di test generativi (Hypothesis) per le strutture JSON: non adottata in questo giro (dipendenza nuova);
  annotata come possibile evoluzione.
- Gemini: correzione informativa del giro 10 confermata sulla fonte; resta la decisione del committente.
- DM 226/2022: venti riferimenti confrontati, conformi (anche art. 14 c. 6 e art. 5 cc. 1-2).
