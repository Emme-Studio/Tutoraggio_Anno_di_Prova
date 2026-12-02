# Audit giro 41 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0fdbe6-8cec-83eb-abef-6ed6725907b5 (sforzo Alto). Commit esaminato:
`c10a7cb` (codice di `875fde2`). Risposta: 37 626 caratteri. Letti per intero:

- §1–3, cioè verdetto, struttura, tabella e schede dei rilievi;
- §11–12, cioè piano di correzione, giudizio e test di fallimento.

§4–10 non sono stati riletti per questa sintesi.

## Controlli d'arbitrato preliminari

- **E2:** superato. Il revisore dichiara 224 impronte individuali e ancoraggi coincidenti.
- **E1:** non applicabile (1 Alto).
- **E10:** i tre rilievi sono riprodotti dall'autore con test rossi (`ROSSO_SU_4006416.txt`). Il commit `4006416`
  registra soltanto il pacchetto e ha lo stesso codice di `875fde2`. Fa eccezione G41-03, che è nella guida e non nel
  codice.

## Verdetto

8/10 (giro 40: 8,5 provvisorio), **non idoneo**. Le regressioni del giro 40 risultano superate (8 test eseguiti dal
revisore).

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G41-01 | Alta | Le ore di formazione con una data di un altro anno scolastico concorrono alle soglie del percorso (12 ore di laboratorio del 1/11/2025 danno «Soglia raggiunta» nel 2026/27), nell'interfaccia e nel foglio Excel | Riprodotto (dominio, Excel, interfaccia) |
| G41-02 | Media | Ciò che l'estrattore riferisce di non aver trovato (`non_trovato`) non arriva all'utente, né dal ponte né dalla richiesta diretta | Riprodotto (ponte, coordinatore, interfaccia del ponte) |
| G41-03 | Bassa, oggettivo | La guida dice «anche quando la citazione è verificata», contro D-058 | Riscontrato nel file |

Per G41-01 il revisore indica un requisito non negoziabile: le attività fuori anno non devono contribuire in silenzio
alle soglie. La scelta fra rifiutare i nuovi inserimenti fuori anno e consentirli con un avviso la lascia
esplicitamente al committente.

## Arbitrato

I tre rilievi sono accolti.

- **G41-01:** è la stessa forma del difetto già corretto per i giorni di servizio (G2-01), che non avevo esteso alle
  ore.
- **G41-03:** è un residuo della terminologia precedente a D-058.
