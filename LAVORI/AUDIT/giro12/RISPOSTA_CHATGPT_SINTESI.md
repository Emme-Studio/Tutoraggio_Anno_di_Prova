# Audit giro 12 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0e23d9-b954-83eb-9b98-8b10a66590cd (sforzo Alto).
Commit esaminato: `278b060` (codice di `650e938`, rev17). Risposta letta per intero: 54 144 caratteri, in due parti
(27 000 + 27 144).

## Controlli d'arbitrato preliminari

- **E2:** 114/114 nomi e impronte, SHA-256 dell'archivio `81f7d599…` esatto, CRC superato. Funzioni e righe citate
  presenti nel commit inviato.
- **E1:** non applicabile (4 rilievi, 1 Alto).
- **E10:** ogni rilievo riprodotto dall'autore con un test rosso (`ROSSO_SU_b90d4bf.txt`; b90d4bf differisce da
  278b060 solo per il pacchetto e STATO.md). G12-04 riprodotto nel browser vero (Playwright), non solo in Node.js.
- Limiti dichiarati dal revisore: suite completa non eseguita (dipendenze); 91 test di sei moduli e 26 di
  `test_ai.py` passati; prove di discriminazione non rieseguite; schermate esaminate in composizione.

## Verdetto

8,7/10 (giro 11: 8,5), **non ancora idoneo**; idoneo al collaudo controllato secondo il revisore. 4 rilievi
oggettivi: 0 Critici, 1 Alto, 2 Medi, 1 Basso. Tema: coerenza delle proprietà lungo l'intero ciclo di vita del dato
(una verifica valida alla creazione presentata come attuale; un controllo di tipo dopo un valore predefinito).

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G12-01 | Alta | Dopo l'eliminazione del documento citato, l'elenco delle proposte in attesa dice ancora «trovata» (l'interfaccia mostra «Citazione trovata»), mentre la verifica diretta dà «non_trovata»; l'approvazione riverifica correttamente | Riprodotto (funzione, rotta, dopo ripristino) |
| G12-02 | Media | `_numero`: un intero troppo grande (10**400) dà `OverflowError`, errore imprevisto (500 nell'API) | Riprodotto (funzione e API) |
| G12-03 | Media | `natura_scadenza` False, 0, [], {} diventa «utente» (controllo del tipo dopo l'operatore `or`) | Riprodotto |
| G12-04 | Bassa (oggettivo) | `isoDaIt` (interfaccia) usa `Date.UTC` (anni 0–99 → 1900–1999) e non completa l'anno a quattro cifre: «01/01/0100» → «100-01-01» | Riprodotto nel browser |

## Altre indicazioni del revisore

- Prossimo giro mirato alla verifica della rimediazione, senza riaprire decisioni già arbitrate.
- Osservazioni non conteggiate: il test C01 non discrimina il tipo di soglia (perturbazione su una copia; altri test
  possono coprirla, non verificato dal revisore); il test C02 controlla la forma del riferimento (le fonti sono
  fissate in `tests/test_giro7.py`, `FONTI_ATTESE`); restano aperte le decisioni del committente su Gemini e sulla
  firma degli eseguibili.
- DM 226/2022: conformi i 24 compiti e le grandezze normative (testo dell'USR Lazio aperto dal revisore).
