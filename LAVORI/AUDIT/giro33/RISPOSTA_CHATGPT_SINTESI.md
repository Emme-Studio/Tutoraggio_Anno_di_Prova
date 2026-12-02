# Audit giro 33 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0f6255-53cc-83ea-b3b0-c6f0883b73c1 (sforzo Alto). Commit esaminato:
`7a9ccfa` (codice di `2876cc6`). Risposta: 41 036 caratteri. Letti per intero §1–4, cioè le tre schede dei rilievi
(circa 10 500 caratteri). Il resto non è stato riletto per questa sintesi.

## Controlli d'arbitrato preliminari

- **E2:** superato. Il revisore dichiara 199 file corrispondenti alla tabella di ancoraggio.
- **E1:** non applicabile (2 Alti, 1 Basso).
- **E10:** i due Alti sono riprodotti dall'autore con test rossi nel browser (`ROSSO_SU_4dacdbe.txt`). Il commit
  `4dacdbe` registra soltanto il pacchetto e ha lo stesso codice di `2876cc6`. Il Basso (G33-03, funzione senza
  chiamanti) è stato riscontrato sul codice.

## Verdetto

8/10 (giro 32: 8), **non idoneo**.

Indicazione strutturale: il meccanismo per chiave del giro 32 aveva due errori di costruzione.

1. Il registro scartava gli elementi non ancora inseriti nella pagina.
2. `legaControllo` spostava il controllo in un nuovo contenitore, e `legaVista` ignorava il risultato.

Il revisore aggiunge che i test misuravano la mutua esclusione ma non la corretta disabilitazione dei controlli.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G33-01 | Alta | Il registro perde i controlli non ancora montati: durante «Salva la scelta» Servizio, Modello e Spegni restano attivi, e lo spegnimento viene ignorato in silenzio | Riprodotto nel browser |
| G33-02 | Alta | `legaVista` durante un'operazione sposta i comandi in contenitori mai inseriti: i pulsanti spariscono | Riprodotto nel browser (Condivisione) |
| G33-03 | Bassa (oggettivo) | `operazioneInCorso` senza chiamanti (F5) | Riscontrato sul codice |

## Arbitrato

Tutti e tre i rilievi sono accolti. Sono difetti miei, introdotti dalla correzione del giro 32.

La mia prova di discriminazione non li vedeva: i test del giro 32 verificavano il numero di richieste partite, una
proprietà che il rifiuto della seconda operazione garantiva anche con il registro guasto. È la lacuna indicata dal
revisore nel PS-03, e i test nuovi verificano ora anche la disabilitazione e la presenza dei comandi.
