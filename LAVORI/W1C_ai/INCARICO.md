# Incarico W1C — Assistente AI: Coordinatore, subagenti, servizi, ponte copia-incolla

Leggi prima `LAVORI/REGOLE_COMUNI.md`, poi nel contratto §1.8 e §2 I6, nei criteri C22–C29, e le
decisioni D-007, D-013, D-014.

## File tuoi (esclusivi)
- `tutorprova/ai/__init__.py`, `tutorprova/ai/servizi.py`, `tutorprova/ai/chiavi.py`,
  `tutorprova/ai/subagenti.py`, `tutorprova/ai/coordinatore.py`, `tutorprova/ai/ponte.py`,
  `tutorprova/ai/proposte.py`
- `tests/test_ai.py`
- `LAVORI/W1C_ai/`

Dipendenza in costruzione in parallelo da un altro incarico: `tutorprova/documenti.py` (W1A). Non
importarlo a livello di modulo e non aspettarlo: per leggere il testo dei documenti usa
direttamente le tabelle `documento` e `testo_pagina` dell'archivio (schema in `tutorprova/db.py`),
con una tua funzione interna `_testo_documento(a, documento_id, max_caratteri)` che restituisce
`{"testo": ... con intestazioni "[pagina N]", "pagine_incluse": [...], "pagine_totali": n, "troncato": bool}`
troncando a confine di pagina. Nei test inserisci righe in `documento`/`testo_pagina` a mano.

## Principi (non negoziabili)
- L'assistente è **spento di default** (`config.leggi_impostazioni()["ai_attiva"] is False`). Con
  assistente spento ogni funzione che genera richieste solleva `ErroreDominio` e **nessuna**
  chiamata di rete parte (C28).
- L'AI **propone**, l'utente **approva una proposta per volta** (I6, C22). Nessun dato nasce da una
  risposta AI senza approvazione esplicita.
- Ogni proposta che cita un documento viene **verificata dal codice** (C23) e, se approvata senza
  verifica positiva, il compito porta `[citazione non verificata]` nella fonte (C24).
- La chiave API non va mai su disco (C29): portachiavi di sistema via `keyring`; se il portachiavi
  non è disponibile (in questo ambiente Linux il backend è `fail`), la chiave resta solo in memoria
  per la sessione e la funzione restituisce un avviso leggibile.
- I nomi dei modelli vengono da `config.leggi_impostazioni()["ai_modello"][servizio]` (D-014).

## Mandato

### servizi.py — chiamate HTTP con la sola libreria standard (`urllib.request`), timeout 120 s
`chiama(servizio, sistema: str, utente: str, modello: str, chiave: str | None) -> str` per
`openai`, `anthropic`, `gemini`, `ollama`. URL di base in un dizionario di modulo `URL_BASE`
(sostituibile nei test con un server finto locale). Richiedi risposta in JSON dove il servizio lo
consente. Estrai il testo della risposta.
**Prima di scrivere ciascun adattatore, apri la documentazione ufficiale del produttore** (OpenAI
API reference "chat completions", Anthropic "Messages API", Google "Gemini API generateContent",
Ollama "API /api/chat") e verifica endpoint, intestazioni, formato del corpo e campo della risposta;
riporta in ESITO l'URL consultato e la data. Se non riesci ad aprire la documentazione, dichiaralo
in ESITO come non verificato: non dedurre dalla memoria senza dirlo.
Errori: HTTP 4xx/5xx, timeout, JSON inatteso → `ErroreDominio` con messaggio comprensibile che
**non contiene mai la chiave**; distingui "chiave non valida" (401/403), "quota esaurita o limite
di richieste" (429), "servizio non raggiungibile" (errori di connessione; per Ollama: "Ollama non
risulta avviato su <url>").

### chiavi.py
`imposta_chiave(servizio, chiave) -> {"persistente": bool, "avviso": str}`, `leggi_chiave(servizio)`,
`elimina_chiave(servizio)`. Servizio `ollama` e `ponte` non richiedono chiave.

### subagenti.py — registro dei subagenti specializzati
Dizionario `SUBAGENTI` nome → `{descrizione, prompt_sistema, schema (dict JSON Schema semplificato), usa_documenti: bool}`:
- `estrattore_scadenze`: dai documenti estrae compiti con eventuale scadenza. Uscita
  `{"compiti":[{"titolo","descrizione","proprietario":"tutor|neoassunto|entrambi|scuola","fase":<una delle FASI>,"scadenza":"AAAA-MM-GG o null","consegna_a","citazione":{"documento_id","pagina","testo"}}],"non_trovato":[str],"pagine_lette":[int]}`.
  Il prompt impone: non inventare date; se il documento non indica una data, `scadenza` = null;
  la citazione è un brano breve (max 200 caratteri) **copiato esattamente** dal testo; dichiarare le
  pagine effettivamente lette; rispondere solo con JSON.
- `lettore_documenti`: risponde a una domanda sui documenti. Uscita
  `{"risposta": str, "citazioni":[{"documento_id","pagina","testo"}], "non_riscontrato": str}`; il
  prompt impone di non dire "non c'è" ma "non riscontrato nelle pagine X su Y" quando il testo non
  copre tutto il documento.
- `pianificatore`: riceve l'elenco dei compiti (senza documenti) e la data di oggi; propone punti
  aperti utili e un piano dei prossimi 14 giorni. Uscita
  `{"piano":[{"compito_id","nota"}],"punti_aperti":[{"domanda","cosa_dicono_documenti","a_chi_chiedere"}]}`.
Funzione `valida_uscita(nome, dati) -> list[str]` (errori leggibili; vuota se valida) — validazione
scritta a mano (niente librerie esterne): campi obbligatori, tipi, enum, formato data.

### coordinatore.py — l'agente "project manager" dentro il programma
`esegui(a, ruolo, percorso_id, richiesta: str, documenti_ids: list[str] | None) -> dict`:
1. controlla `ai_attiva`; legge servizio e modello; se servizio = `ponte` → `ErroreDominio`
   ("con il ponte copia-incolla usa ponte.prepara").
2. chiede al modello un **piano** JSON `{"passi":[{"subagente","documenti":[ids],"istruzione"}]}`
   (max 4 passi) dandogli: la richiesta, l'elenco dei subagenti con descrizione, l'elenco dei
   documenti disponibili (id, tipo, nome, pagine). **Valida il piano** (C25): subagente sconosciuto,
   documento inesistente, più di 4 passi, JSON non valido → `ErroreDominio` leggibile, nessun passo
   eseguito.
3. esegue i passi in ordine chiamando il servizio con il prompt del subagente e il testo dei
   documenti (troncato a `max_caratteri_documento`, copertura dichiarata nel prompt **e** nel
   risultato), valida l'uscita, crea **proposte** (`proposte.crea`) — mai dati definitivi.
4. restituisce `{"piano": ..., "proposte": [...], "copertura": [{documento_id, pagine_incluse, pagine_totali, troncato}], "errori": [...]}`.

### ponte.py — per account gratuiti senza chiave API (nessuna rete)
- `prepara(a, percorso_id, subagente, istruzione, documenti_ids) -> {"messaggio": str, "copertura": [...]}`:
  testo unico da incollare in qualunque chat (ChatGPT, Claude, Gemini, ...), con: istruzioni del
  subagente, richiesta, schema JSON atteso con un esempio, testo dei documenti con intestazioni di
  pagina e la dichiarazione di copertura ("incluse le pagine X–Y su Z"), e la riga finale "Rispondi
  solo con il JSON". Richiede `ai_attiva` ma non chiave.
- `importa(a, ruolo, percorso_id, subagente, testo_incollato) -> {"proposte": [...]}`: estrae il
  primo oggetto JSON anche se racchiuso in ```json … ``` o preceduto da testo; JSON non valido o non
  conforme allo schema → `ErroreDominio` che elenca gli errori (C27); altrimenti crea proposte.

### proposte.py
- `crea(a, percorso_id, subagente, tipo, contenuto: dict, citazione: dict | None) -> dict` — calcola
  `verifica_citazione` (C23): normalizza spazi, a capo, trattini di sillabazione a fine riga,
  virgolette tipografiche, maiuscole; cerca il testo citato nel testo della **pagina indicata**;
  `trovata` / `non_trovata` / `assente` (nessuna citazione). Se il testo è presente in un'altra
  pagina, resta `non_trovata` e aggiungi in `contenuto["nota_verifica"]` "testo presente a pagina N".
- `elenco(a, percorso_id, stato=None)`, `approva(a, ruolo, proposta_id, modifiche: dict | None)`,
  `rifiuta(a, proposta_id)`. Approvazione di `nuovo_compito` → `dominio.crea_compito(..., origine="ai_approvato")`
  con fonte `"<nome documento> p. <pagina>: «<testo>»"` più `" [citazione non verificata]"` se la
  verifica non è `trovata` (C24); `natura_scadenza = "documento"` se c'è una scadenza. Approvazione di
  `punto_aperto` → `dominio.crea_punto`. Approvazione di `risposta` → solo cambio di stato.
  Una proposta già decisa non si decide di nuovo (errore leggibile). Le `modifiche` dell'utente si
  applicano al contenuto prima della creazione.

## Criteri da soddisfare
C22–C29. Per C26 avvia nei test un server HTTP finto su 127.0.0.1 (porta libera, thread) che
registra la richiesta ricevuta (percorso, intestazioni, corpo) e risponde nel formato del servizio:
verifica sia la richiesta costruita sia l'estrazione del testo. Dichiara in ESITO che i servizi
reali **non** sono stati chiamati.
Per C29: dopo `imposta_chiave` con backend `fail`, scansiona tutti i file sotto la cartella dati
(fixture `cartella_dati`) e verifica che la stringa della chiave non compaia.

## Criterio di completamento
- I file esistono; suite completa verde dalla radice.
- Prove di discriminazione per C22–C29 riportate in ESITO.md.
- `LAVORI/W1C_ai/` contiene esattamente `INCARICO.md`, `ESITO.md` e, solo se servito, `BLOCCHI.md`.
