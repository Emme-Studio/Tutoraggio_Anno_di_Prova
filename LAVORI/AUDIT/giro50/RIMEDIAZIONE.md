# Rimediazione del giro 50 di audit

**Base congelata.** Commit `d129a1d`: contiene il codice di `eb6b083` più le evidenze CI. I test rossi sono stati
eseguiti su questo commit.
**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 3 Medi, nessun Critico, nessun Alto. Accettati 3, scartati 0, rimandati 0.

**Decisioni del committente**
- **D-086 (02/12/2026, ore 23:56).** Il ponte accetta la risposta in due sole forme:
  - solo il JSON;
  - un unico blocco ```json, con testo intorno senza parentesi { o [ (opzione C, fra tre).
- **Restano aperte, e sono sue:** Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (261 file su 261, SHA-256 esatto).
- **E10:** rilievi riprodotti con test rossi sul codice di `d129a1d` (`ROSSO_SU_d129a1d.txt`, worktree separato,
  esito per ogni test): 39 falliti per la ragione attesa.
  - I 6 verdi sono le forme ammesse da D-086, che il vecchio parser accettava già (5 casi), e il messaggio «nessun
    oggetto JSON».
  - Dopo quell'esecuzione sono cambiati due test. Il testo di `ACCENTI` contiene ora anche l'esempio del revisore
    («```a``` e ```b```»), e il test continua a fallire sul commit congelato per la stessa ragione. È stato aggiunto
    `test_g50_01_consenso_solo_booleano_anche_nella_rotta`, che sul commit congelato passa: la rotta faceva già quel
    controllo.
  - `test_g50_01_impostazioni_valide_invariate` falliva sul commit congelato perché la lettura non toglieva gli
    spazi ai bordi del nome del modello. Ora li toglie, con la stessa regola della scrittura.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su d129a1d) | Prove di discriminazione |
|---|---|---|---|---|---|
| D-086 | Decisione del committente | Applicata | `estrai_json` riscritto senza riconoscimento euristico della prosa. Si accettano due forme: (1) il testo intero è un oggetto JSON; (2) un unico blocco, preso dalla prima all'ultima ``` (dopo l'apertura serve l'a capo), con contenuto che è per intero un oggetto JSON e testo fuori senza { o [. Ogni altra forma si rifiuta con un messaggio che dice come copiare la risposta. Decodifica sempre rigorosa (`dominio.carica_json`). Il messaggio del ponte chiede di rispondere solo con l'oggetto JSON, in un solo blocco. Tolto il codice del vecchio parser (`_contenitori`, `_json_nel_testo`, `_sembra_json`, `_e_json_strutturato`) | `test_giro50.py::test_d086_prosa_senza_blocco_rifiutata` (7 forme); `…_ponte_nessuna_proposta` (7); `…_forme_ammesse` (5, protettivo); `…_il_messaggio_dice_perche` (4) | D-086-prosa, -prosa-ponte, -fuori, -una-riga; 19 prove dei giri 46–49 riposizionate sulla nuova regola |
| G50-01 | Media | Corretto | `config._valore_salvato`: ogni voce letta dal file si controlla con le regole della scrittura. Un valore non ammesso vale il predefinito, quindi l'assistente resta spento. Le voci non note si conservano | `…_modelli_non_validi` (6); `…_voci_non_valide_valgono_il_predefinito` (9); `…_consensi_solo_booleani_di_servizi_esistenti`; `…_impostazioni_valide_invariate` (protettivo) | G50-01, -attiva, -servizio, -modelli-tipo, -modelli-testo, -consensi, -ollama, -caratteri |
| G50-02 | Media | Corretto | Forma 1 di D-086: prima di cercare blocchi si decodifica il testo intero. Nel blocco si prende l'ultima ```, non la prima dopo l'apertura | `…_apici_nelle_stringhe_accettati` (3); `…_ponte_crea_la_proposta` | G50-02-forma1, G50-02-ultimo |
| G50-03 | Media | Corretto | Il nuovo testo è «Citazione NON riscontrata nel testo che il programma ha letto, nella posizione indicata: controllala sull'originale prima di approvare». Guida allineata | `test_ui.py::test_assistente_ponte_fino_all_approvazione` (asserzione aggiornata) | G50-03 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **G50-01.** Tutte le voci delle impostazioni lette dal programma subivano lo stesso difetto: `ai_attiva`,
   `ai_servizio`, `ai_privacy_ok`, `ollama_url` e `max_caratteri_documento`. Per esempio, un `"molti"` faceva fallire
   `int()` nel ponte e nel coordinatore. Ora sono tutte controllate.
2. **G50-03.** La stessa frase compariva nella guida, che è stata corretta.

## Test esistenti modificati (per D-086)

- **`test_ai.py::test_ponte_prepara`:** controlla la nuova frase finale del messaggio del ponte.
- **`test_ai.py::test_ponte_importa`:** tolta la forma con prosa senza blocco, ora rifiutata. Restano JSON puro,
  blocco solo, frase con blocco.
- **`test_giro46.py::test_g46_03_testo_con_graffe_chiuse_prima_del_json_resta_accettato`:** ora verifica il rifiuto
  e accetta la forma con blocco. Il nome resta per continuità.
- **`test_giro47.py`, `test_giro48.py`, `test_giro49.py`:**
  - tolti dai test protettivi i casi con prosa senza blocco (7 in tutto), che ora sono in `test_giro50.py` come
    rifiuti;
  - aggiornati i messaggi attesi di `test_g47_01_il_messaggio_dice_perche`;
  - in `test_g48_02_il_messaggio_dice_perche` l'annidamento è ora dentro la risposta intera.
- **Regressioni dei giri 46–49 (rifiuti):** invariate. Passano tutte con la nuova regola.

## Prove di discriminazione

- **Nuove:** 18 (D-086 ×4, G50-01 ×8, G50-02 ×2, G48-02-messaggio, G48-02-recinto, G48-02-intero, G50-03).
- **Riposizionate:** 21: le 19 dei giri 46–49 sul vecchio parser, più G3-08-consenso e G48-03.
  - **G3-08-consenso:** la lettura delle impostazioni ora scarta già i consensi non booleani, quindi la prova si fa
    sulla funzione della rotta isolata, con un test nuovo.
  - **G48-03:** la risposta «oggetto + annidamento» si rifiuta prima di arrivare all'annidamento, quindi la prova
    usa l'annidamento dentro il blocco.
  - L'esecuzione completa ha segnalato entrambe (545/547). Le due prove sono state poi rieseguite da sole.
  - **G47-01-elenco, G47-01-quadre:** controllo «non è un oggetto».
  - **G47-01-recinto-aperto, G47-01-piu-recinti:** provate sul messaggio, perché il contenuto si rifiuta comunque.
  - **G47-01-fuori-recinto:** controllo del testo fuori dal blocco.
  - **G46-03:** recupero dell'oggetto annidato.
  - **Le altre 13:** la stessa perturbazione, cioè la tolleranza della prosa reintrodotta, ciascuna sul proprio test
    di regressione.
- **Scartata:** G50-02-ultimo-due-blocchi. Con la chiusura cercata subito dopo l'apertura, il secondo blocco finisce
  nel testo esterno, che contiene { e si rifiuta comunque (difese sovrapposte). G50-02-ultimo resta.
- **Totale:** 547 prove (529 + 18). Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Numeri

- **Suite:** 1413 test verdi su Linux. Il conto: 1375, più 45 in `tests/test_giro50.py`, meno 7 casi protettivi tolti
  per D-086.
  - Prima delle prove era stata eseguita con 1412 test.
  - Dopo il test aggiunto per G3-08-consenso è stata rieseguita per intero: 1413 verdi.
- **Esecuzione delle prove:** a lotti, per i due riavvii dell'ambiente. Al secondo riavvio `app.js` era rimasto
  perturbato; è stato ripristinato dalla copia verificata. I dettagli sono in testa a `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- **Comodità ridotta (effetto voluto di D-086).**
  - Una risposta con testo intorno al JSON e senza blocco si rifiuta.
  - Si rifiuta anche un blocco con parentesi { o [ nel testo intorno, o un blocco su una sola riga.
  - Il messaggio dice come copiare la risposta.
- **Richiesta diretta.**
  - Si applica la stessa regola.
  - OpenAI, Gemini e Ollama sono configurati per rispondere solo in JSON.
  - Per Anthropic vale l'istruzione del messaggio di sistema: una risposta con testo intorno e senza blocco si
    rifiuterebbe con il messaggio.
- **Nessun avviso sulle impostazioni corrette in lettura.** Una voce non valida del file delle impostazioni vale il
  predefinito senza avviso all'utente. Il revisore suggerisce un avviso come soluzione definitiva: non è fatto.
- **C02:** manca ancora una tabella indipendente degli articoli (vedi giro 47).

## Non eseguito

- **Collaudo di livello C** (A2, H1–H34): da eseguire a cura del committente. Ora comprende anche il ponte con una
  risposta vera di ChatGPT o di Claude.
- **Test su macOS e Windows per questo commit:** dipendono dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
