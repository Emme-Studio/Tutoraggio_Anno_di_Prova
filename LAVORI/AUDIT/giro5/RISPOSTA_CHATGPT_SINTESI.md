# Audit giro 5 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0db746-1c0c-83eb-b8c8-653feb26d99d (sforzo Alto).
Commit esaminato: `a45a825` (codice di `04460e1`, rev10). Risposta letta per intero: 55 966 caratteri, in due parti
(40 000 + 15 966).

## Controlli d'arbitrato preliminari

- **E2 (identità dell'esame):** il revisore ha confrontato tutti i 90 file dell'archivio con le impronte del §2
  (90/90, ordine identico; sha256 dell'archivio 673c7f86… corretto). I riferimenti citati (`scambio.esporta`,
  `importa_percorso`, `_estrai_docx`, `_estrai_pdf`, `valida_integrita`) esistono e corrispondono. Superato.
- **E1:** non applicabile (7 rilievi, 2 Critici).
- **E10:** sei rilievi dichiarati «riprodotti», uno (G5-05) da analisi statica. Ciascuno va riprodotto dall'autore
  prima di accettarlo (vedi `RIMEDIAZIONE.md`).
- Limiti dichiarati dal revisore, non contati come rilievi: Flask non installabile nel suo ambiente; ha eseguito
  112 dei 255 test (7 file, tutti verdi); CI non autenticabile; collaudo HTTP/Playwright non eseguito.

## Verdetto

5,5/10, **non idoneo**, giro 6 necessario. 7 rilievi: 2 Critici, 3 Alti, 2 Medi. Tema unico: le singole funzioni
sono atomiche, le **composizioni** no; i validatori dei canali (dominio, scambio, ripristino) non coincidono ancora.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dichiarata |
|---|---|---|---|
| G5-01 | Critica | `scambio.esporta` legge percorso e compiti fuori da una transazione: un cambio d'anno concorrente produce un file incoerente; il ricevente applica l'anno nuovo e sospende la definizione N24 → scadenza derivata incoerente, `valida_integrita` fallisce | Riprodotto |
| G5-02 | Alta | `_applica_compiti`/`_applica_gruppo` usano `_req(r,"id")` senza `valida_uuid4`: un id «non-uuid» con hash ricalcolato viene applicato | Riprodotto |
| G5-03 | Critica | PDF valido con zero pagine accettato da `carica_documento` (pagine=0), ma `valida_integrita` lo rifiuta: il backup non si ripristina | Riprodotto |
| G5-04 | Media | `_estrai_docx` scarta celle consecutive con testo uguale (criterio sul testo, non sull'identità della cella): «A \| A \| B» diventa «A \| B» | Riprodotto |
| G5-05 | Alta | `importa_percorso` crea il percorso in una transazione e applica i dati in un'altra, con cancellazione compensativa: stato intermedio visibile | Analisi statica |
| G5-06 | Alta | Il ripristino accetta una storia dei proprietari priva della revisione 1 (controlla solo `proprietario_a` alla revisione corrente); lo scambio la rifiuta | Riprodotto |
| G5-07 | Media | Giorni di un mese fuori dall'anno locale «ignorati» ma esito `applicato`; il messaggio transitorio in `app.js` non distingue `parziale` | Riprodotto |

## Rimediazione del giro 4 secondo il revisore

Risolti: G4-02, G4-04, G4-06, G4-08. Parzialmente: G4-01, G4-03, G4-05, G4-07; G4-09 «parzialmente*»
(classificazione conservativa: test AI non rieseguito, nessun difetto dimostrato).

## Raccomandazioni

- Barriera di consolidamento: `transazione_verificata` che esegue `valida_integrita` prima del commit, nei punti
  d'ingresso compositi (non dopo ogni operazione minima).
- Validatore unico della storia dei proprietari in `dominio`, chiamato da ripristino e scambio.
- Test obbligatori per il giro 6 (11), da far fallire sul commit attuale prima della correzione; barriere
  `threading.Event` per i test concorrenti.
- Non abbandonare D-035 né l'architettura Flask/SQLite/revisioni.

## Fonti dal vivo

DM 226/2022 aperto (copia su Tecnica della Scuola, non USR Lazio): 21 regole del modello conformi, compreso
art. 13 cc. 2-3. Documentazione OpenAI/Anthropic/Gemini/Ollama aperta: verifica documentale, non end-to-end.
