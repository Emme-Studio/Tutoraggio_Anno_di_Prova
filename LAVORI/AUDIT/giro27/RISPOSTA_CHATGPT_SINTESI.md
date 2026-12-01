# Audit giro 27 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0f0cf9-fb68-83ed-aba0-bbc38456ff55 (sforzo Alto). Commit esaminato: `4905921`
(codice di `4a6b7ca`). Risposta: 44 302 caratteri. Letti per intero: §0–3, le quattro schede dei rilievi e l'inizio
del §4–5 (fino al criterio C33). Il resto (da C33 in poi, circa 25 000 caratteri) non è stato riletto per questa
sintesi: contiene il registro dei file e i criteri, che citano i rilievi già elencati.

## Controlli d'arbitrato preliminari

- **E2:** superato. Il revisore ha confrontato tutti i 177 file della tabella di ancoraggio. L'impronta dell'archivio
  è esatta.
- **E1:** non applicabile (1 Critico, 3 Alti).
- **E10:** tutti e quattro i rilievi sono stati riprodotti dall'autore con test rossi nel browser
  (`ROSSO_SU_8fa039c.txt`). Il commit `8fa039c` registra soltanto il pacchetto del giro 27: il suo codice è identico a
  `4a6b7ca`.
- Il revisore non ha potuto eseguire la suite: nel suo ambiente mancava Flask e non c'era rete. Lo dichiara come
  limite, non come difetto.

## Verdetto

7,5/10 (giro 26: 8), **non idoneo**.

Indicazione strutturale: il giro 27 trova soprattutto **conseguenze indesiderate delle protezioni trasversali del
giro 26**. Il deduplicatore in `api()` e il segnale di bozza usavano rappresentazioni incomplete dello stato. Il
revisore propone di nuovo l'invariante sulle operazioni asincrone come candidata al contratto. La decisione resta del
committente.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G27-01 | Critica | Due file diversi con nome, dimensione e data uguali venivano accorpati: il secondo non arrivava al programma ma riceveva la conferma del primo | Riprodotto nel browser |
| G27-02 | Alta | La risposta a un punto aperto (campo fuori da un modulo) veniva cancellata dalla sincronizzazione automatica | Riprodotto nel browser |
| G27-03 | Alta | La risposta tardiva di una scrittura (percorso A) ricostruiva la vista e cancellava una bozza successiva (percorso B) | Riprodotto nel browser, anche nella stessa vista |
| G27-04 | Alta | Una sincronizzazione chiesta mentre la precedente era in corso (per esempio dopo il cambio della cartella) veniva accorpata alla prima e non partiva | Riprodotto nel browser |

## Arbitrato

**Tutti e quattro i rilievi sono accolti.** Sono difetti introdotti dalle mie correzioni del giro 26 (D-060):

- G27-01 e G27-04 vengono dalla chiave di deduplicazione. Contava i file per metadati e accorpava anche le richieste
  senza contenuto.
- G27-02 viene dal segnale di bozza, limitato ai moduli.
- G27-03 viene dalle ricostruzioni della vista eseguite dopo ogni scrittura senza guardare il contesto.

Le correzioni suggerite dal revisore sono state seguite nella sostanza, con queste estensioni:

- **G27-03:** i campi modificati e non salvati si tracciano uno per uno. Nella stessa vista, salvare un modulo non
  cancella un campo modificato altrove: il revisore aveva riprodotto solo il caso fra due percorsi.
- **G27-04:** invece di escludere solo `/sincronizza`, nessuna richiesta senza contenuto si accorpa.
