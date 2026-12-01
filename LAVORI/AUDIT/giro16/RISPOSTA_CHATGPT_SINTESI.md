# Audit giro 16 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0e5898-6108-83ed-91e9-aaa8b4850735 (sforzo Alto).
Commit esaminato: `13a96b9` (codice di `dca7818`, rev21). Risposta letta per intero: 48 213 caratteri, in due parti
(24 000 + 24 213).

## Controlli d'arbitrato preliminari

- **E2:** 130/130 nomi, ordine e impronte; SHA-256 dell'archivio `55f96a20…` esatto, 1 744 277 byte; nove punti
  dell'ancoraggio citati con le impronte. Funzioni e righe citate (`_blocchi_docx`, `_numero_legato`, `approva`)
  presenti nel commit inviato.
- **E1:** non applicabile (2 rilievi Critici).
- **E10:** entrambi riprodotti dall'autore con test rossi (`ROSSO_SU_2ace224.txt`; 2ace224 differisce da 13a96b9
  solo per il pacchetto e STATO.md), entrambi fino al compito approvato con natura «documento».
- Limiti dichiarati dal revisore: suite completa non eseguita (Flask non installabile); 555 passati in un sottoinsieme
  (gli altri per dipendenze mancanti), 139/139 su test_giro15 + test_modello; discriminazioni non rieseguite.
- Rimediazione del giro 15: G15-02 risolto; G15-01 risolto in parte (residuo G16-02).

## Verdetto

7,0/10 (giro 15: 7,5), **non ancora idoneo**. 2 rilievi oggettivi, entrambi Critici. Indicazione strutturale: la
verifica della citazione presuppone un testo estratto fedele, e la regola dei confini assume connettori di un solo
carattere. Raccomandazione esplicita: non correggere il singolo controesempio, garantire la proprietà.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G16-01 | Critica | Word: un controllo di contenuto **dentro** un paragrafo (`w:sdt` inline) è omesso da `Paragraph.text`; «Consegna il 2[1] dicembre 2026» diventa «Consegna il 2 dicembre 2026», senza avviso; la citazione risulta «trovata» e approvata con natura «documento» | Riprodotto fino al compito; trovate dall'autore le stesse omissioni per `w:smartTag`, `w:customXml` inline, `w:fldSimple`, `w:ins` e `w:moveTo` (testo inserito o spostato con le revisioni), `w:dir`, `w:bdo`, e per un contenitore di blocco non riconosciuto (`w:hyperlink` invece era letto) |
| G16-02 | Critica | `_numero_legato` toglie un solo carattere connettore: «1 -- 2 dicembre 2026» lascia «2 dicembre 2026» unità intera | Riprodotto fino al compito; stessa forma con «/ /», «- /», «.-», «...» |

## Altre indicazioni del revisore

- Riserva Ollama cloud già nota (non ripresentata).
- Matrice dei connettori estesa alle sequenze; casi protettivi per le date realmente autonome.
