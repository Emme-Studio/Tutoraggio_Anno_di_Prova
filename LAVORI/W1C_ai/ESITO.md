# ESITO W1C — Assistente AI (Coordinatore, subagenti, servizi, ponte)

Data: 2026-11-30.

## Fatto
- `tutorprova/ai/`: `servizi.py` (4 adattatori HTTP con `urllib`, timeout 120 s, errori in italiano senza chiave),
  `chiavi.py` (keyring con ripiego in memoria + avviso), `subagenti.py` (3 subagenti, `valida_uscita` scritta a mano,
  `estrai_json`, `_testo_documento` da tabelle `documento`/`testo_pagina`), `coordinatore.py` (piano -> validazione ->
  passi -> proposte), `ponte.py` (`prepara`/`importa`, nessuna rete), `proposte.py` (verifica citazione, approva/rifiuta una
  per volta). Segnaposto `.keep` eliminato.
- `tests/test_ai.py`: 63 test, server finto su 127.0.0.1 (thread, porta libera, registra percorso/intestazioni/corpo).
- Difesa a due livelli per C28: controllo `ai_attiva` sia nelle funzioni di alto livello sia dentro `servizi.chiama`.

## Documentazione ufficiale consultata (2026-11-30, via WebFetch)
- OpenAI: https://developers.openai.com/api/reference/resources/chat (e `.../chat/subresources/completions/methods/create.md`):
  `POST /chat/completions`, `Authorization: Bearer`, `messages` system/user, `response_format {type: json_object}`,
  risposta `choices[0].message.content`. **Parzialmente verificato**: l'esempio curl completo è stato ricostruito dallo
  strumento di lettura a partire dai parametri documentati (la pagina era troncata); endpoint e campo di risposta confermati.
- Anthropic: https://platform.claude.com/docs/en/api/messages: `POST https://api.anthropic.com/v1/messages`,
  `x-api-key`, `anthropic-version`, `content-type`, corpo `model`/`max_tokens`/`messages`, `system` (campo opzionale: la
  lettura dice solo "controlla la pagina completa", non l'ho verificato direttamente), risposta `content[].text` (blocchi
  `type: text`). Valore di `anthropic-version`: vedi BLOCCHI.md n. 2.
- Gemini: https://aistudio.google.com/api-reference/generate-content (ex ai.google.dev) e
  https://ai.google.dev/gemini-api/docs/api-key: `POST /v1beta/models/{model}:generateContent`, chiave nell'intestazione
  `x-goog-api-key` (confermata), `systemInstruction` (Content, solo testo) e `generationConfig.responseMimeType` confermati,
  risposta `candidates[0].content.parts[].text` confermata. **Non verificato direttamente**: la forma del campo `contents`
  (`role`/`parts[].text`): la sezione "Request body" non era nell'estratto; l'ho dedotta dalla definizione di `Content`.
- Ollama: https://github.com/ollama/ollama/blob/main/docs/api.md: `POST /api/chat`, `model`, `messages`, `stream:false`,
  `format: "json"`, risposta `message.content`. Verificato.

## File scritti (con sha256)
```
0138e60bcfd853db990010ee23ee319d0f69344a7d41e2b84b521e5dac71c64f  tutorprova/ai/__init__.py
5a56830a8aeb35dd21ed3dbff2de12bb2a887377d9939aaf545fbf64061808cd  tutorprova/ai/chiavi.py
45cabbc1bc1b8de6e01d13260c0daf330d9da61205bde6ca2f40b3feef2f6353  tutorprova/ai/coordinatore.py
51567ce5fd959c978b398e70bbe9a5e946da81976e525385d4015d292aae5139  tutorprova/ai/ponte.py
06e6f23e9a415c3334e0fa92eb929d96fff3b0ce3426f3d91736a36f888c85e1  tutorprova/ai/proposte.py
1337b0e18359e1863f1e67eb167b0807136cdc7ac24f39032f9b23db4a31e0b5  tutorprova/ai/servizi.py
c5ca6c164bb1f8eb29697f1c824d386bfb642be7da6f4770da26f09297776069  tutorprova/ai/subagenti.py
148d76d70ccef9d331f5d66f7d367274749ca973eb19ab205bd3738169ddca22  tests/test_ai.py
```
Più `LAVORI/W1C_ai/ESITO.md` e `BLOCCHI.md`.

## Criteri e prove di discriminazione
Metodo: script `/tmp/pert/pert.py` (fuori dal repository) sostituisce un frammento del codice di produzione, esegue il
test, ripristina dal backup, confronta lo sha256 prima/dopo, riesegue il test. In tutti i casi sotto lo sha256 dopo il
ripristino era identico all'originale e la riesecuzione è verde.

| Criterio | Test | Perturbazione (produzione) | Rosso con messaggio |
|---|---|---|---|
| C22 | `test_nessun_effetto_senza_approvazione` | `proposte.crea` crea anche il compito alla ricezione | `assert 26 == 24` (compiti dopo la ricezione) |
| C23 | `test_verifica_citazione_non_trovata_e_assente` | `_verifica_una` restituisce sempre `trovata` | `assert 'trovata' == 'non_trovata'` |
| C24 | `test_contrassegno` | `_fonte` non aggiunge il contrassegno (`if False:`) | fonte `...proprio»` non termina con `[citazione non verificata]` |
| C25 | `test_piano_subagente_ignoto` | `coordinatore.esegui` usa `piano_json["passi"]` senza `valida_piano` | `KeyError: 'mago_della_scuola'` (il passo viene eseguito; il test si aspettava `ErroreDominio`). Rosso per la ragione giusta ma come crash, non come "piano accettato" |
| C26 openai | `test_provider_openai` | campo risposta `choices[0].text` | `ErroreDominio: OpenAI: risposta inattesa (manca choices[0].message.content)` |
| C26 anthropic | `test_provider_anthropic` | `b.get("testo")` invece di `"text"` | `Anthropic: risposta inattesa (nessun blocco di testo)` |
| C26 gemini | `test_provider_gemini` | intestazione `Authorization` invece di `x-goog-api-key` | `KeyError: 'x-goog-api-key'` (richiesta costruita male) |
| C26 ollama | `test_provider_ollama` | campo risposta `response` | `Ollama: risposta inattesa (manca message.content)` |
| C26 errori | `test_provider_errori_http_senza_chiave` | 403 non trattato come chiave non valida | `'chiave non valida' in '...errore 403...'` |
| C26 chiave negli errori | idem | tolto il mascheramento della chiave | `'sk-MOLTO-SEGRETA-123' is contained here` |
| C27 importa | `test_ponte_importa_non_valido` | `errori = []` in `ponte.importa` | `DID NOT RAISE ErroreDominio` |
| C27 schema | `test_ponte_prepara` | schema sostituito da "SCHEMA" | assert sullo schema JSON nel messaggio |
| C27 copertura | `test_ponte_prepara` | `dichiarazione_copertura` restituisce `""` | `'incluse le pagine 1–2 su 3' in ...` |
| C27 ultima riga | `test_ponte_prepara` | tolta "Rispondi solo con il JSON." | `endswith('Rispondi solo con il JSON.')` falso |
| C28 chiama | `test_spento_default` | tolto `richiedi_ai_attiva()` da `servizi.chiama` | la richiesta arriva al server finto (`errore 500 ... coda vuota` invece di "spento") |
| C28 rete | `test_spento_nessuna_rete_nemmeno_tentata` | idem | `tentata una chiamata di rete con assistente spento` |
| C28 ponte | `test_spento_default` | `ponte.prepara` legge le impostazioni senza controllo | `DID NOT RAISE ErroreDominio` |
| C28 default | `test_spento_default` | `config.py`: `"ai_attiva": True`, **su una copia del repository** in `/tmp/pert/copia` (config.py non è mio; sha256 dell'originale invariato: 02f849c2...) | `assert True is False` |
| C29 | `test_chiave_non_su_disco` | `imposta_chiave` scrive la chiave in `chiavi.txt` nella cartella dati | `Left contains one more item: .../dati/chiavi.txt` |

Primo tentativo C27 copertura sul blocco "COPERTURA DEI DOCUMENTI" di `ponte.py`: il test restava verde, perché la stessa frase
compare anche nell'intestazione di ciascun documento (ridondanza). Ho perturbato allora la funzione sorgente. Primo tentativo
C28 ponte: rosso per `NameError` (perturbazione sbagliata), rifatto correttamente (riga sopra).
**C28 coordinatore**: togliere il controllo da `coordinatore._servizio_pronto` NON rende rosso `test_spento_default`, perché il
controllo dentro `servizi.chiama` blocca comunque la prima richiesta (difesa a due livelli: nessuna rete parte). Non è una
prova di discriminazione del solo livello del coordinatore.

## Suite completa
`cd /home/claude/tutoraggio_anno_di_prova && python3 -m pytest -q` -> `144 passed in 24.59s` (comprende anche i test
degli altri incarichi presenti al momento dell'esecuzione: test_avvio, test_documenti, test_esporta, test_scambio).
`python3 -m pytest -q tests/test_ai.py tests/test_dominio.py tests/test_modello.py` -> `84 passed in 21.09s`.

## NON provato / limiti
- **Nessun servizio reale è stato chiamato** (OpenAI, Anthropic, Gemini, Ollama): tutto contro il server finto. Intestazioni,
  corpi e campi di risposta sono quelli letti nella documentazione, ma i punti dichiarati non verificati sopra (forma di `contents`
  di Gemini, `system` di Anthropic, valore di `anthropic-version`, risposta reale di `response_format` OpenAI) restano da
  provare con una chiamata vera. I nomi di modello di default (config.py) non sono stati controllati.
- Portachiavi reale (Windows Credential Manager, macOS Keychain) non provato: in questo ambiente il backend è `fail`; il ramo
  "portachiavi disponibile" è provato solo con un backend in memoria.
- Timeout reale di 120 s non provato (test con timeout ridotto a 0,3 s).
- Qualità delle risposte dei modelli e dei prompt dei subagenti: non valutata; un modello può non rispettare lo schema (in quel
  caso il passo è scartato con errore leggibile) o citare brani che il codice segnala `non_trovata`.
- La verifica della citazione controlla solo che il brano sia nel testo della pagina; non verifica che la scadenza dedotta sia
  semanticamente corretta rispetto al brano.
- Nessuna rotta HTTP né interfaccia: fuori dal mio perimetro (le funzioni sono pronte per essere chiamate da `rotte.py`).
- Testi estratti da PDF con a capo anomali: la normalizzazione copre spazi, a capo, sillabazione, virgolette, trattini, maiuscole,
  non altre alterazioni (es. tabelle, colonne affiancate).

## Bivi incontrati
Vedi `BLOCCHI.md` (7 voci: `importa` con assistente spento, versione API Anthropic, citazioni troppo corte, prima pagina oltre il
limite, rappresentazione delle uscite del pianificatore, due chiavi aggiunte al registro/risultato, natura della scadenza modificata).
