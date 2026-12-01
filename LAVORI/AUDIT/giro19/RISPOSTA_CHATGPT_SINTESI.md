# Audit giro 19 — sintesi della risposta di ChatGPT

Secondo dei 4 giri di D-050. **Primo invio bloccato dalla piattaforma** (conversazione
6b0e7dd0-9184-83eb-8372-c5368702725f: «Impossibile mostrare questi contenuti — segnalato come possibile rischio per la
sicurezza informatica», ragionamento interrotto, nessun esito). Secondo invio identico:
https://chatgpt.com/c/6b0e82c1-17f4-83ed-9d86-a3c39231c738 (sforzo Alto).
Commit esaminato: `6ff9141` (codice di `f5a6630`, rev24). Risposta: 46 827 caratteri; letti per intero E2,
verdetto, problemi strutturali, rilievi (§1–3), coerenza (inizio del §10), giudizio e test T1–T8 (§12); dell'esame
file per file e dei criteri (§4–5) ho letto le righe con esito diverso da «nessun rilievo»; i §6–9 e il §11 non li ho
letti per intero. Il revisore allega un file di test proprio (`test_giro19_revisore.py`) che non ho scaricato: i test
del giro sono scritti dall'autore.

## Controlli d'arbitrato preliminari

- **E2:** 142/142 nomi, posizioni, impronte e righe; SHA-256 dell'archivio `5fecf6d1…` esatto, 1 778 253 byte; CRC
  superato. Funzioni e righe citate (`_SENZA_CONTENUTO` con `rPr`, `_testo_paragrafo`, `_escluso`, il ciclo delle
  tabelle) presenti.
- **E1:** non applicabile (2 rilievi Critici).
- **E10:** entrambi riprodotti dall'autore con test rossi (`ROSSO_SU_19f1298.txt`; 19f1298 differisce da 6ff9141
  solo per il pacchetto e STATO.md), entrambi fino al compito approvato con natura «documento».
- Limiti dichiarati dal revisore: suite completa non eseguita (Flask); 751 test originali superati in un sottoinsieme;
  nessun rendering con Word; collaudo Playwright non eseguito.
- Rimediazione del giro 18: superata nei casi verificati.

## Verdetto

8/10 (giro 18: 8,0), **non ancora idoneo**. 2 rilievi Critici nell'estrazione dei Word. Indicazione strutturale: le
proprietà del testo e delle righe non sono sempre metadati senza effetto; il controllo di completezza non vede
questi errori perché i due termini del confronto condividono la stessa interpretazione incompleta.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G19-01 | Critica | `w:rPr` ignorato per intero: un «0» in apice o pedice di Word (o nascosto con `w:vanish`) diventa testo ordinario, «2⁰ dicembre» → «20 dicembre» | Riprodotto fino al compito; stessa forma per posizione alzata (`w:position`), barrato e doppio barrato, apice da uno stile di carattere, testo nascosto da uno stile di base ereditato o da uno stile di paragrafo, stile predefinito con nome diverso da «Normal» |
| G19-02 | Critica | Una riga di tabella cancellata con le revisioni (`w:trPr/w:del`) resta testo corrente: la marcatura non è un antenato del testo | Riprodotto fino al compito; stessa forma per una cella cancellata (`w:tcPr/w:cellDel`) |
