# Audit giro 49 — sintesi della risposta di ChatGPT

- **Conversazione:** https://chatgpt.com/c/6b1080c6-0ff4-83ed-bec1-7504ff1e5872
- **Commit esaminato:** `8211b30`, cioè il codice di `5131b25` più le evidenze CI. Contratto v27.
- **Risposta:** 49 282 caratteri, letta per intero (§1–12 e T1–T8). L'allegato `audit49_elenco_file.md` non è
  stato aperto.

## Controlli d'arbitrato preliminari

- **E2: superato.** Il revisore riporta 257 file su 257, con impronte e conteggi delle righe coincidenti. Lo SHA-256
  dello zip è esatto (`05c84e03…0683c7`).
- **E1: non applicabile.** Ci sono due rilievi Alti.
- **E10: i tre rilievi sono riprodotti dall'autore** con test rossi sul commit congelato (`ROSSO_SU_8211b30.txt`).
  - G49-02 il revisore non l'aveva provato via HTTP. Il mio test lo prova: sul commit congelato, con la chiave
    ripetuta, il profilo veniva creato e valeva l'ultimo ruolo.

## Verdetto

- **Voto:** 8,0/10, come al giro 48. **Non ancora idoneo.**
- **Rilievi:** 2 Alti, 1 Medio.
- **Suite:** il revisore non ha potuto installare Flask. Ha eseguito 92 test isolati, tutti verdi.

Indicazioni strutturali del revisore:

1. La decodifica rigorosa del giro 48 non copre tutti gli ingressi: mancano le richieste HTTP. Inoltre separa male
   tre livelli: sintassi, struttura del valore principale, semantica.
2. Il parser riconosce la prosa con un'euristica, quindi un frammento malformato senza chiavi passa per prosa.
3. I test sorvegliano le forme già viste, non le classi di equivalenza.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G49-01 | Alta | Restano accettate, con una proposta creata, tre forme dopo una risposta valida: «[[1,]]» (JSON malformato senza chiavi), una virgoletta che nasconde un contenitore incompleto («"{"x":») e un intero di 4500 cifre | Riprodotto. Trovate dall'autore nella stessa classe: «[1,]», «{,}», «[1e5,]», «[true, null,]», «["testo",]» e una virgoletta mai chiusa in fondo |
| G49-02 | Alta | `rotte.corpo()` usa il decodificatore di Flask: chiavi ripetute, NaN e numeri infiniti accettati nelle richieste ordinarie. Viola I10 (stesse regole su ogni canale) | Riprodotto via HTTP: `/api/profilo` con «ruolo» ripetuto creava il profilo |
| G49-03 | Media | Impostazioni con JSON valido ma non oggetto (`[]`, `null`, `"testo"`, `42`) → AttributeError | Riprodotto, anche `true`. Anche `/api/stato` falliva |

## Un mio limite dichiarato era impreciso

Nella rimediazione del giro 47 avevo scritto che una virgoletta doppia non chiusa nella prosa rende la risposta
illeggibile. È vero solo se la virgoletta viene prima dell'oggetto. Se viene dopo, la risposta si accettava: è la
forma «"{"x":» di G49-01. Ora si rifiuta in entrambi i casi.

## La stessa classe di difetti torna da quattro giri

Il revisore propone in alternativa (§11.1) di accettare soltanto un oggetto JSON completo, eventualmente in un unico
blocco ```json, senza prosa intorno. Non la applica, perché cambierebbe una tolleranza voluta dal progetto e
richiede un arbitrato.

I rilievi Alti dei giri 46, 47, 48 e 49 vengono tutti da questa tolleranza: G46-03, G47-01, G48-01, G48-02 e G49-01.
Ogni giro chiude le forme trovate e il successivo ne trova altre. Ho messo la scelta fra i quesiti per il committente
(vedi STATO). Io non ho cambiato la tolleranza.

## Altro

- **DM 226/2022:** confrontato di nuovo sulla copia USR Lazio, 24 compiti coerenti.
- **API:** i campi di conclusione sono riscontrati per OpenAI, Anthropic e Gemini. Per Ollama c'è solo `stop`.
- **Identificativi dei modelli predefiniti:** riscontrati tutti e quattro.
- **T2, T4, T5, T6:** il revisore non dà un sì/no, perché ha verificato solo una parte. **T3 e T7:** no.
