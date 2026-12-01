# Audit giro 15 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0e4deb-d260-83eb-8295-02b5a79242e9 (sforzo Alto).
Commit esaminato: `602f027` (codice di `3068759`, rev20). Risposta letta per intero: 51 748 caratteri, in due parti
(26 000 + 25 748).

## Controlli d'arbitrato preliminari

- **E2:** 126/126 nomi e impronte, SHA-256 dell'archivio `0ef9d369…` esatto, dimensione 1 731 128 byte. Dieci punti
  dell'ancoraggio citati con le impronte; funzioni e righe citate (`_PRIMA_DI_UN_NUMERO`, `_DOPO_UN_NUMERO`,
  `_dentro`, `_scrivi`) presenti nel commit inviato.
- **E1:** non applicabile (2 rilievi, 1 Critico).
- **E10:** entrambi i rilievi riprodotti dall'autore con test rossi (`ROSSO_SU_13facb0.txt`; 13facb0 differisce da
  602f027 solo per il pacchetto e STATO.md), G15-01 fino al compito approvato con natura «documento».
- Limiti dichiarati dal revisore: suite completa non eseguita (Flask non installabile: DNS); 145/145 e 420 passati su
  sottoinsiemi, gli altri fallimenti per dipendenze mancanti; prove di discriminazione non rieseguite; equivalenza
  git fra commit CI e commit inviato non verificabile senza storia.
- **Fonti dal vivo** (dichiarate dal revisore): DM 226/2022 (PDF USR Lazio) confrontato compito per compito, 24/24
  coerenti; RFC 5545 §3.6.1; pagine delle API dei quattro servizi.

## Verdetto

7,5/10 (giro 14: 7,0), **non ancora idoneo**. 2 rilievi oggettivi: 1 Critico, 1 Alto. Rimediazione del giro 14:
G14-02 e G14-03 risolti; G14-01 risolto in parte (residuo G15-01). Problema strutturale indicato: la regola dei
confini enumera le eccezioni invece di esprimere l'invariante.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G15-01 | Critica | Barra con spazi («1 / 2 dicembre»), barra di frazione «⁄», barra di divisione «∕» non riconosciute come legami numerici: «2 dicembre 2026» «trovata» e, approvata, natura «documento»; anche in `data_nella_citazione` | Riprodotto, fino al compito approvato; trovati dall'autore altri legami della stessa classe («×», «÷», «~», «\|», «*», «^», «:» senza spazi) |
| G15-02 | Alta | `_dentro` risolve anche l'ultimo componente: se il nome del proprio file è un collegamento simbolico al file dell'altro ruolo, la pubblicazione sovrascrive il file del collega | Riprodotto; trovata dall'autore la stessa forma sul file temporaneo (aperto seguendo un eventuale collegamento) |

## Altre indicazioni del revisore

- Riserva (non rilievo): con un modello Ollama in cloud il parametro `format: "json"` potrebbe non essere supportato
  (documentazione Ollama sulle uscite strutturate); non riprodotta.
- Limite discriminante di `test_fonti` (accetta «art. 99»): dichiarato dal revisore non come rilievo (C02 chiede la
  presenza della fonte; la corrispondenza agli articoli è verificata a mano e dai revisori).
- Matrice sistematica separatore × spaziatura × posizione per le citazioni.
