# Audit giro 21 — sintesi della risposta di ChatGPT

Quarto e ultimo dei giri di D-050. Conversazione: https://chatgpt.com/c/6b0e9838-18ec-83ed-a939-6e9ceb4c800b
(sforzo Alto). Commit esaminato: `493a1d5` (codice di `3c9cc53`, rev26). Risposta: 44 330 caratteri; letti per intero
E2, verdetto, problemi strutturali, tabella dei rilievi (§0–3), coerenza (inizio del §10), giudizio e test T1–T8
(§12); dell'esame file per file e dei criteri (§4–9), dove il revisore ha messo il dettaglio dei quattro rilievi
(§4.1–4.4), ho letto le righe che li citano; il §11 solo la tabella iniziale. Il revisore allega un inventario e un
file di test propri che non ho scaricato.

## Controlli d'arbitrato preliminari

- **E2:** 150/150 file, SHA-256 dell'archivio `929e7396…` esatto, 1 799 003 byte, CRC superato.
- **E1:** non applicabile (1 Critico, 3 Medi).
- **E10:** tutti e quattro riprodotti dall'autore con test rossi (`ROSSO_SU_a3d11e8.txt`; a3d11e8 differisce da
  493a1d5 solo per il pacchetto e STATO.md).
- Limiti dichiarati dal revisore: suite completa non eseguita (Flask, keyring); 622 test superati in un'esecuzione
  parziale; regressioni del giro 20: 19/19.
- Il revisore osserva che il limite di 4 giri di D-050 è «amministrativo» e che resta un Critico riprodotto; non
  propone una riapertura indiscriminata.

## Verdetto

8,0/10, **non idoneo**. 1 Critico, 3 Medi. Indicazione strutturale: nel testo estratto i caratteri del documento e
i segni introdotti dal programma non sono separati; proprietà locali perse nelle composizioni (avvisi);
verifica sintattica della data non equivalente a quella semantica.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G21-01 | Critica | Un carattere U+FFFB scritto nel Word dentro un testo barrato chiude il segmento alterato: il resto torna citabile, «trovata», natura «documento» | Riprodotto; stessa forma per U+FFF9, U+FFFA e per i file di testo e i PDF |
| G21-02 | Media | Gli avvisi dell'estrazione esistono solo nella risposta del caricamento: la rilettura li perde, il gestore dell'interfaccia non li mostra | Riprodotto (rilettura, backup) |
| G21-03 | Media | Un testo fatto solo di segnaposto conta come testo disponibile; copertura del Word senza testo incoerente | Riprodotto con un Word fatto di un solo simbolo |
| G21-04 | Media | Un anno a due cifre («31/10/26») vale per secoli diversi, anche estranei al percorso | Riprodotto (2026, 2126, 1926) |

## Conseguenza secondo D-050

Quarto giro senza convergenza (un Critico residuo nella catena estrazione → citazione → natura «documento»): si
applica l'alternativa decisa dal committente (D-054).
