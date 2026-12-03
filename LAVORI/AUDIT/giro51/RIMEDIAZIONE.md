# Rimediazione del giro 51 di audit

**Base congelata:** commit `499b841`. Contiene il codice di `78e47e7` più le evidenze CI. I test rossi sono stati
eseguiti su questo commit.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 4 (3 Medi, 1 Basso oggettivo).
- Accettati: 4. La parte di G51-01 sull'indirizzo Ollama è accettata nella sostanza, con l'arbitrato descritto sotto.
- Scartati: 0. Rimandati: 0.

**Decisioni del committente.**
- Nessuna nuova decisione necessaria (D-088).
- Resta aperta una proposta del revisore, che spetta al committente: revocare il consenso a Ollama e spegnere
  l'assistente quando l'indirizzo salvato non è valido.
- Restano aperte, e sono sue, Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (265 file su 265, SHA-256 esatto).
- **E10:** rilievi riprodotti con test rossi sul codice di `499b841` (`ROSSO_SU_499b841.txt`, worktree separato, esito
  per ogni test). 10 test falliscono per la ragione attesa. I 7 verdi sono protettivi:
  - 3 sul rifiuto all'uso dell'indirizzo Ollama non locale, comportamento già presente;
  - 1 sulla pagina tagliata che contiene testo;
  - 3 sul testo unico di Word, testo e Markdown.
- **G51-01, indirizzo Ollama.** Il revisore propone di sostituire in lettura l'indirizzo non valido con quello
  predefinito, ma avverte lui stesso che così si autorizzerebbe in silenzio una richiesta verso un indirizzo diverso
  da quello configurato. Ho tenuto quindi il controllo nel punto in cui si usa l'indirizzo (`servizi._base`):
  - l'indirizzo salvato resta quello scritto, e l'utente lo vede nelle impostazioni;
  - quando lo si usa, viene rifiutato con il motivo e non parte nessuna richiesta.

  Le due regole non divergono: la rotta rifiuta l'indirizzo quando lo si scrive, il servizio lo rifiuta quando lo si
  usa. Il comportamento è ora sorvegliato da test e da una prova di discriminazione (cioè una prova in cui si rompe
  apposta il controllo e si verifica che il test se ne accorga).

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 499b841) | Prove di discriminazione |
|---|---|---|---|---|---|
| G51-01 | Media | Corretto | In lettura il nome del modello deve essere non vuoto, come in scrittura (`valida_testo` con il messaggio di campo obbligatorio). L'indirizzo Ollama segue l'arbitrato qui sopra | `test_giro51.py::test_g51_01_nome_del_modello_vuoto_vale_il_predefinito` (3); `…_ollama_non_locale_rifiutato_all_uso` (3, protettivo: nessuna richiesta parte) | G51-01, G51-01-ollama |
| G51-02 | Media | Corretto | `_post` intercetta `http.client.HTTPException` (IncompleteRead, BadStatusLine): errore 502 «risposta HTTP incompleta o non valida: non è stata usata», senza il testo dell'eccezione | `…_risposta_http_interrotta` (server locale che dichiara 100 byte e ne manda 1) | G51-02 |
| G51-03 | Media | Corretto | La prima pagina tagliata conta come inclusa solo se nel limite entra testo leggibile del documento, non solo l'intestazione. `testo_disponibile` vale per il testo davvero fornito. Se il testo c'è ma il limite non ne lascia passare nulla, la dichiarazione lo dice e indica di alzare il limite | `…_solo_intestazione_non_e_testo_fornito` (5 limiti, Word/testo e PDF); `…_pagina_tagliata_con_testo_resta_inclusa` (protettivo) | G51-03, -disponibile, -dichiarazione, -protettiva |
| G51-04 | Bassa | Corretto | Regola unica `dominio.senza_pagine_fisse`: è «testo unico» solo un formato senza pagine fisse (Word, testo, Markdown), mai un PDF con pagine sconosciute. La usano proposta, fonte, verifica della citazione e testo per l'assistente. Se le pagine non si possono leggere la nota lo dice, invece di affermare che la pagina non esiste | `…_pdf_senza_pagine_non_e_testo_unico`; `…_testo_unico_resta_per_i_formati_senza_pagine` (3, protettivo) | G51-04, G51-04-nota; G2-07-residuo riposizionata |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **G51-03.** Il caso non riguarda solo il limite a 1: ogni limite che lascia passare soltanto l'intestazione è
   coperto dai test. L'intestazione è lunga 41 caratteri per un testo unico e 11 per una pagina di PDF.
2. **G51-04.** La stessa condizione «pagine sconosciute» era usata in quattro punti: proposta, fonte, nota della
   verifica e testo per l'assistente. Ora tutti e quattro usano la regola unica.

## Test esistenti modificati

Nessuno.

## Prove di discriminazione

- **Nuove:** 9.
- **Riposizionate:** 3.
  - G2-07: il blocco separa intestazione e testo.
  - G2-07-residuo: usa la regola unica.
  - G50-01-modelli-testo: la riga ora ha il messaggio del campo obbligatorio.
- **Totale:** 556 prove (547 + 9). Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Numeri

- **Suite:** 1430 test verdi su Linux (1413 + 17 in `tests/test_giro51.py`).

## Limiti dichiarati

- **Ollama.** Il consenso salvato e l'interruttore dell'assistente non cambiano quando l'indirizzo salvato non è
  valido. Il revisore propone di cambiarli come misura prudenziale, ma la scelta spetta al committente. Intanto la
  richiesta non parte e il messaggio spiega perché.

## Non eseguito

- **Collaudo di livello C** (A2, H1–H34), compreso il ponte con una risposta vera: da eseguire a cura del committente.
- **Test su macOS e Windows per questo commit:** dipendono dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
