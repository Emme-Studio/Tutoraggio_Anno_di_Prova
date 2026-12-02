# Rimediazione del giro 49 di audit

Base congelata: commit `8211b30`, con il codice di `5131b25` più le evidenze CI. I test rossi sono stati eseguiti su
`8211b30`. Revisore: ChatGPT. Contratto dei dati: v27.

Rilievi ricevuti: 3 (Alto 2, Medio 1). Accettati 3, scartati 0, rimandati 0.

Decisioni:
- Nessuna decisione del committente è necessaria per queste correzioni (D-085).
- Resta aperto un quesito per il committente: accettare nel ponte solo il JSON, senza prosa intorno (vedi STATO).
- Restano aperte, e sono sue, anche Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (257 file su 257, SHA-256 esatto).
- **E10:** rilievi riprodotti con test rossi sul codice di `8211b30` (`ROSSO_SU_8211b30.txt`, worktree separato,
  esito per ogni test). 29 falliti per la ragione attesa. I 7 verdi sono:
  - 4 di prosa e numeri che devono restare accettati;
  - le richieste HTTP regolari;
  - i due casi «[NaN, nota]»: lì il ramo di G48 rifiutava già. Servono come bersaglio della prova G48-02-mai-prosa.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 8211b30) | Prove di discriminazione |
|---|---|---|---|---|---|
| G49-01 | Alta | Corretto | `_sembra_json`: un tratto fra parentesi che non si decodifica è JSON malformato se contiene «"chiave":» oppure se, tolte stringhe e parole true, false e null, non contiene lettere (gli esponenti dei numeri non contano come lettere). Una virgoletta mai chiusa rende la risposta tagliata come una parentesi aperta. Gli interi con troppe cifre danno `JSONNonAmmesso` con un messaggio proprio | `test_giro49.py::test_g49_01_estrazione_rifiuta` (10 forme); `…_ponte_nessuna_proposta` (10 forme); `…_intero_troppo_lungo_messaggio` | G49-01, -ponte, -esponente, -letterali, -stringhe, -virgoletta, -intero; G47-01-malformato e G48-02-mai-prosa riposizionate |
| G49-02 | Alta | Corretto | `rotte.corpo()` legge il corpo grezzo e lo decodifica con `dominio.carica_json`. Un corpo vuoto vale un oggetto vuoto, come prima. Un corpo non JSON, o JSON non oggetto, si rifiuta. Un JSON non univoco si rifiuta con un messaggio che non riporta il contenuto | `…_richiesta_http_non_univoca_rifiutata` (chiave ripetuta, NaN, 1e400, annidamento; verifica anche che il profilo non sia creato); `…_richieste_regolari_invariate` (protettivo) | G49-02, G49-02-tipo |
| G49-03 | Media | Corretto | Impostazioni che non sono un oggetto equivalgono a nessuna impostazione salvata | `…_impostazioni_non_oggetto` (5 forme); `…_stato_risponde_con_impostazioni_non_oggetto` | G49-03 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altre forme di G49-01, accettate tutte sul commit congelato:**
   - «[1,]», «{,}», «[1e5,]», «[true, null,]», «["testo",]»;
   - una virgoletta mai chiusa in fondo alla risposta.
2. **Altri ingressi che decodificano JSON e poi presumono un oggetto:**
   - backup: `ripristina_json` rifiuta già, verificato con `[]`, `null`, `"x"`, `42`;
   - scambio e servizi: controllano già il tipo;
   - dettaglio degli errori dei servizi: controlla già il tipo.
3. **Altri punti che leggono il corpo di una richiesta:** solo `corpo()`. Le rotte con file usano i campi del modulo
   multipart.

## Test esistenti modificati

Nessuno. Aggiunta la forma «valore-non-ammesso-poi-prosa», per tenere discriminante G48-02-mai-prosa.

## Prove di discriminazione

- **Nuove:** 10 (G49-01 ×7, G49-02 ×2, G49-03).
- **Riposizionate:** 5.
  - G47-01-malformato: il controllo ora è `_sembra_json`.
  - G47-01-troncato, G48-01, G48-01-ponte: ancore estese alla riga intera, perché il commento della riga è
    cambiato. Una prima esecuzione mirata lasciava un resto di commento dopo la sostituzione, con un errore di
    sintassi invece del rosso atteso. La stessa correzione è stata fatta sulla nuova G49-03 prima della sua prima
    esecuzione valida.
  - G48-02-mai-prosa: dopo G49-01 un tratto di sola sintassi JSON si rifiuta anche senza quel ramo. Ora la prova
    usa «[NaN, nota]».
- **Difese sovrapposte:** G49-01-intero si prova sul messaggio, perché un tratto di sole cifre si rifiuta comunque.
- **Totale:** 529 prove (519 + 10). Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Numeri

- **Suite:** 1375 test verdi su Linux, eseguita prima delle prove (1339 + 36 in `tests/test_giro49.py`).

## Limiti dichiarati

- **Rifiuti prudenti nuovi:**
  - una virgoletta doppia non chiusa in qualunque punto della risposta;
  - un tratto fra parentesi senza lettere che non è JSON valido (per esempio «[1, 2,]» in una frase).

  Il messaggio dice perché.
- **G49-01 resta un'euristica.** Il revisore lo dice esplicitamente. La regola «senza lettere fuori dalle stringhe»
  è più generale della precedente, ma non è una dimostrazione. L'alternativa che chiude la classe è il quesito per
  il committente.
- **Corpo delle richieste HTTP:** ora deve essere in UTF-8 con tipo `application/json`. L'interfaccia invia già
  così, come prima con Flask.

## Non eseguito

- Riscontro di persona dei valori dei campi di conclusione delle API (vedi giro 47).
- Test su macOS e Windows per questo commit: dipendono dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- Collaudo di livello C (A2, H1–H34): da eseguire a cura del committente.
