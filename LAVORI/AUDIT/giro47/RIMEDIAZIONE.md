# Rimediazione del giro 47 di audit

**Base congelata:** commit `ecf037b`. Ha il codice di `5ac86a2` e in più solo le evidenze della CI. I test rossi sono
stati eseguiti su `ecf037b`.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 2 (Alto 1, Medio 1). Accettati 2, scartati 0, rimandati 0.

**Decisioni del committente:**
- Nessuna nuova decisione necessaria (D-083).
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (249 file su 249, SHA-256 esatto).
- **E10:** riprodotti con test rossi sul codice di `ecf037b` (`ROSSO_SU_ecf037b.txt`, worktree separato): 41 falliti
  per la ragione attesa.
  - Gli 11 verdi sono di controllo:
    - 6 risposte regolari che devono restare accettate;
    - 4 conclusioni regolari dei servizi;
    - il test sulla natura delle soglie, che protegge un valore già corretto.
- **Fonti:** i valori dei campi di conclusione delle API vengono dal revisore, che dice di aver aperto la
  documentazione ufficiale. Non li ho riscontrati di persona: vedi «Non eseguito».

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su ecf037b) | Prove di discriminazione |
|---|---|---|---|---|---|
| G47-01 | Alta | Corretto | `estrai_json` valida la risposta intera. `_contenitori` trova i contenitori di primo livello (graffe e quadre, parentesi fra virgolette ignorate) e quelli rimasti aperti. `_json_nel_testo` separa i valori JSON che sono oggetti o li contengono dai tratti che vogliono essere JSON ma non lo sono. Si rifiutano: recinto mai chiuso, più recinti, JSON anche fuori dal recinto, contenitore troncato, tratto malformato, due o più valori, elenco al posto dell'oggetto. Ogni rifiuto dice perché | `test_giro47.py::test_g47_01_estrazione_rifiuta_le_risposte_incomplete_o_ambigue` (9 forme); `…_ponte_nessuna_proposta` (9 forme, nessuna proposta creata); `…_il_messaggio_dice_perche` (6) | G47-01-recinto-aperto, -piu-recinti, -fuori-recinto, -troncato, -malformato, -piu-oggetti, -piu-oggetti-ponte, -elenco, -quadre; G46-03 riposizionata |
| G47-02 | Media | Corretto | `_richiedi_conclusione` in tutti e quattro gli adattatori. Il testo si usa solo con la conclusione regolare dichiarata dal servizio. Il limite di lunghezza ha un messaggio proprio. Un motivo assente è una risposta inattesa. Un altro motivo si mostra solo in forma chiusa e senza la chiave. Per Ollama si richiede anche `done` = true | `…_risposta_interrotta_per_lunghezza_rifiutata`, `…_altro_motivo_rifiutato_e_mostrato`, `…_motivo_assente_rifiutato`, `…_motivo_in_forma_libera_non_mostrato` (4 servizi ciascuno); `…_ollama_done_falso_rifiutato`; `…_conclusione_regolare_accettata` (protettivo) | G47-02-openai, -anthropic, -gemini, -ollama, -ollama-done, -lunghezza, -assente, -forma-chiusa, -regolare |

**Suggerimento del revisore, non classificato come rilievo (§11, priorità 3):**
- Accolto per C01: test sulla natura delle soglie orarie (`test_g47_natura_delle_soglie_orarie`, prova G47-soglie).
- Non accolto per C02: vedi la sintesi.

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altre forme di risposta incompleta o ambigua nel parser.** Oltre alle cinque del revisore ne ho trovate altre
   tre, accettate tutte sul commit congelato:
   - recinto ``` aperto e mai chiuso;
   - JSON anche fuori dal recinto;
   - oggetto valido seguito da un oggetto malformato.

   Sono nei test e nelle prove.
2. **Altri punti in cui si usa un testo di un servizio senza controllarne la completezza.** Solo i quattro
   adattatori. Tutte le chiamate passano da `servizi.chiama`.

## Test esistenti modificati

- **Risposte finte dei servizi** in `tests/test_ai.py`, `tests/test_giro10.py` e `tests/test_giro8.py`: aggiunto il
  motivo di conclusione regolare. Senza, la nuova regola le rifiuterebbe.
- **Casi «risposta inattesa» di `test_g10_07_risposte_anomale_dei_servizi` e di `test_provider_risposta_inattesa`**
  con testo anomalo:
  - ora dichiarano la conclusione regolare;
  - così il controllo provato resta quello del testo, e non quello del motivo di conclusione, che viene prima;
  - la prova G10-07-testi lo aveva segnalato: senza questa modifica non discriminava più, perché le difese si
    sovrapponevano.
- **G46-03:** la prova è riposizionata sul nuovo codice. La perturbazione reintroduce il recupero dell'oggetto
  annidato.

## Prove di discriminazione

- Nuove: 19.
  - 9 per G47-01;
  - 9 per G47-02;
  - G47-soglie.
- Riposizionata: G46-03.
- Totale: 501 prove (482 + 19).
- Difese sovrapposte, dichiarate nelle note delle prove:
  - G47-01-piu-recinti si prova sul messaggio;
  - G47-01-quadre è una perturbazione combinata;
  - G47-01-troncato usa un secondo oggetto troncato;
  - G47-01-elenco si prova sull'estrazione, perché dal ponte anche lo schema rifiuta un elenco.
- Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Numeri

- **Suite:** 1296 test verdi su Linux (1244 + 52 in `tests/test_giro47.py`), eseguita prima delle prove.

## Limiti dichiarati

- **G47-01, rifiuti prudenti nuovi:**
  - una risposta con più blocchi di codice;
  - JSON anche fuori dal blocco;
  - un tratto fra parentesi con «"chiave":» che non è JSON, anche se accanto c'è un oggetto valido;
  - una virgoletta doppia non chiusa nella prosa, che rende la risposta illeggibile.

  Prima alcune di queste risposte si accettavano. Il messaggio dice di copiare solo il blocco JSON richiesto.
- **G47-02:** una versione di Ollama così vecchia da non mandare `done_reason` ora viene rifiutata, con
  l'indicazione di aggiornarla (D-083).

## Non eseguito

- **Riscontro di persona dei campi di conclusione** sulla documentazione ufficiale di OpenAI, Anthropic, Google e
  Ollama.
  - I valori usati sono quelli citati dal revisore, che dice di averle aperte in questo giro.
  - Nessuna chiamata a un servizio reale: è un limite già dichiarato.
- **Test su macOS e Windows per questo commit:** dipendono dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- **Collaudo di livello C** (A2, H1–H34): da eseguire a cura del committente.
