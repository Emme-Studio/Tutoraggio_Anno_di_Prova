# Audit giro 25 — sintesi della risposta di ChatGPT

Primo giro dopo D-058. Conversazione: https://chatgpt.com/c/6b0ee56e-7dc0-83ed-834d-9e7ae3d2e864 (sforzo Alto).
Commit esaminato: `bb64fcf` (codice di `c75e5d0`, rev31). Risposta: 47 323 caratteri; letti per intero §0–3, le
quattro schede analitiche del §4, §5–6, §11–12 e T1–T8; del §7 l'inizio. Il revisore allega un registro dei 169 file
che non ho scaricato.

## Controlli d'arbitrato preliminari

- **E2:** 169/169 file, SHA-256 dell'archivio `8e53e3c3…` esatto, 1 859 600 byte, CRC superato; dodici ancoraggi
  citati con le impronte.
- **E1:** non applicabile (1 Critico, 3 Alti).
- **E10:** tutti e quattro riprodotti dall'autore con test rossi (`ROSSO_SU_a7889c0.txt`); G25-01 e G25-02 nel browser
  (il revisore li aveva riprodotti in Node con risposte simulate).
- **D-058:** il revisore la giudica un miglioramento sostanziale, non trova regressioni e non raccomanda di riaprire
  la questione delle citazioni.
- **T2 «sì»:** il revisore nota che la mia rimediazione del giro 24 affermava che gli altri gestori leggevano il
  percorso prima dell'attesa; G25-01 lo smentisce. È corretto: la mia lettura del giro 24 aveva mancato il gestore
  «Salva la cartella».

## Verdetto

7/10, **non idoneo**. Indicazione strutturale: operazioni asincrone con effetti persistenti che perdono il contesto
(percorso, valore verificato, servizio di destinazione); risoluzione dei documenti non vincolata al percorso.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G25-01 | Critica | Condivisione: «Salva la cartella» legge il percorso dopo la verifica; cambiato percorso durante l'attesa, la cartella di A finisce in B (e B si sincronizza verso il collega di A) | Riprodotto nel browser |
| G25-02 | Alta | Passo 4: una verifica in corso di una cartella valida riabilita «Avanti» dopo che il campo è cambiato: si salva una cartella mai verificata | Riprodotto nel browser |
| G25-03 | Alta | La richiesta all'assistente non dice a quale servizio l'utente ha visto destinare i dati: cambiato il servizio da un'altra scheda (consensi già dati a entrambi), i dati vanno all'altro | Riprodotto sull'API con servizi finti |
| G25-04 | Alta | Il nome di un documento di un altro percorso entra nella proposta, nell'elenco dell'API e nella fonte del compito | Riprodotto |
