# Audit giro 18 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0e7368-66fc-83eb-9b4a-03a42e151b90 (sforzo Alto). Primo dei 4 giri di D-050.
Commit esaminato: `eebc209` (codice di `4091647`, rev23). Risposta letta: 53 212 caratteri; letti per intero
verdetto, problemi strutturali, rilievi (§1–3), criteri di contenuto (inizio del §5), coerenza, piano, giudizio e
test T1–T8 (§10–12); dell'esame file per file (§4) ho letto le righe con un esito diverso da «nessun rilievo»; i §6–9
(forma, fonti, parti attive, conteggi) non li ho letti per intero.

## Controlli d'arbitrato preliminari

- **E2:** 138/138 nomi, posizioni, impronte e righe; SHA-256 dell'archivio `7de3378e…` esatto, 1 768 728 byte; CRC
  superato. Funzioni e righe citate (`_blocchi_docx`, `_testo_non_letto`, `_ESCLUSI`, `_CONTENITORI`) presenti.
- **E1:** non applicabile (2 rilievi Critici).
- **E10:** entrambi riprodotti dall'autore con test rossi (`ROSSO_SU_2db1e16.txt`; 2db1e16 differisce da eebc209
  solo per il pacchetto e STATO.md), entrambi fino al compito approvato con natura «documento».
- Limiti dichiarati dal revisore: suite completa non eseguita (Flask); 113 test selezionati verdi; discriminazioni
  non rieseguite; nessun rendering con Microsoft Word. Il revisore ha letto D-050 e non conta come difetto il
  mantenimento del contratto.
- Rimediazione del giro 17: i casi rimediati non danno nuovi rilievi; la garanzia generale non è ancora raggiunta.

## Verdetto

8,0/10 (giro 17: 7,0), **non ancora idoneo**. 2 rilievi Critici, entrambi nell'estrazione dei Word. Nessun nuovo
rilievo critico negli altri sottosistemi (modello nazionale, contatori, esportazioni, scambio, backup, sicurezza
HTTP statica, interfaccia nelle schermate).

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G18-01 | Critica | I blocchi non riconosciuti spariscono: un `w:altChunk` (contenuto importato, senza `w:t` nel corpo) fra «Consegna il 2» e «dicembre 2026» omesso senza avviso; la citazione unita risulta «trovata» | Riprodotto fino al compito; stessa forma per ogni blocco sconosciuto senza testo e per un'alternativa al livello dei blocchi |
| G18-02 | Critica | Tutti i `mc:Choice` di un `mc:AlternateContent` sono letti e concatenati: due rappresentazioni incompatibili danno due date, una «trovata» | Riprodotto fino al compito; stessa forma nelle caselle e nelle intestazioni |
