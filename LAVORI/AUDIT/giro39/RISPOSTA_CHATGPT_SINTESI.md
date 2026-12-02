# Audit giro 39 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0fbc19-0f50-83ed-bb0d-f569a95454eb (sforzo Alto). Commit esaminato:
`cc9de9c` (codice di `4d93a43`). Risposta: 37 517 caratteri. Letti per intero:

- §1–4, cioè verdetto, struttura, tabella, schede, registro per gruppi;
- l'inizio di §5;
- §8–10, cioè parti attive, conteggi, coerenza.

§6–7 e §11–12 non sono stati riletti per questa sintesi.

## Controlli d'arbitrato preliminari

- **E2:** superato. Il revisore dichiara 217 file, con impronte ricontrollate; `app.js` è l'ancoraggio 145.
- **E1:** non applicabile (1 Alto, 1 Medio).
- **E10:** i due rilievi sono riprodotti dall'autore con test rossi nel browser (`ROSSO_SU_86c7ebc.txt`). Il commit
  `86c7ebc` registra soltanto il pacchetto e ha lo stesso codice di `4d93a43`.

## Verdetto

8,5/10 (giro 38: 8,0), **non idoneo**.

Indicazione strutturale del revisore: le operazioni sono gestite per risorsa, ma non per ciclo di vita. Un'operazione
partita mentre l'assistente era acceso può ancora produrre effetti dopo lo spegnimento. Inoltre il messaggio
conservato è separato dal contesto che lo ha generato (il subagente).

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G39-01 | Alta | Spegnendo l'assistente durante una preparazione del ponte, la risposta tardiva conserva di nuovo il messaggio, che ricompare riaccendendolo (contro D-072) | Riprodotto nel browser |
| G39-02 | Media | Il messaggio conservato ricompare, ma il selettore torna al primo subagente: la risposta conforme allo schema usato viene respinta all'importazione | Riprodotto nel browser |

Osservazioni non contate come rilievi dal revisore (§8.3): `test_fonti` controlla la forma del riferimento al DM, non
l'esistenza dell'articolo; `test_nessuna_data_fissa_nel_modello` controlla la regola della scadenza, non i testi (una
data «15/01/2027» aggiunta a una descrizione resta verde).

## Arbitrato

I due rilievi sono accolti. Entrambi nascono dalla correzione G38-01, che ho fatto io: conservare il messaggio senza
legarlo al ciclo di vita dell'assistente né al subagente con cui era stato preparato. Il test del giro 38 sulla
cancellazione allo spegnimento copriva solo una preparazione già conclusa.

Delle osservazioni al §8.3:

- quella sulle date annuali è accolta, con un test nuovo sui testi del modello;
- quella sulle fonti non è accolta in questo giro. Un controllo «articolo tra 1 e N» richiede il numero di articoli
  del DM letto sul testo primario, che non ho verificato di persona. Ricavare dal modello stesso l'elenco atteso
  sarebbe circolare.
