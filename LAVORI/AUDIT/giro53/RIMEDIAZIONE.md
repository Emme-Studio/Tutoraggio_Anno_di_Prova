# Rimediazione del giro 53 di audit

**Base congelata:** commit `91e77d8`, cioè il codice di `5982d6b` più le evidenze CI. I test rossi sono stati
eseguiti su questo commit.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 5 (3 Medi e 2 Bassi, tutti oggettivi). Accettati 5, scartati 0, rimandati 0.

**Decisioni del committente:**
- Nessuna nuova decisione necessaria (D-090).
- Restano aperte, e sono sue: Gemini, la firma degli eseguibili, la proposta del giro 51 su Ollama e quella del
  giro 52 sul limite di caratteri modificabile dall'interfaccia.

## Arbitrato

- **E2: superato.** 273 file su 273, SHA-256 esatto.
- **E10: i rilievi sono riprodotti con test rossi** sul codice di `91e77d8` (`ROSSO_SU_91e77d8.txt`, in un worktree
  separato, con l'esito di ogni test). I test falliti per la ragione attesa sono 25. I 12 verdi sono di controllo:
  - 5 indirizzi validi che devono restare ammessi;
  - il modello e il consenso dei servizi veri;
  - una risposta con `"ok": false`, già rifiutata;
  - il controllo dell'istanza con un proxy nell'ambiente: già giusto su Linux, resta come protezione;
  - 3 contenuti del file di blocco già rifiutati (`null`, `[]`, intero di 5000 cifre);
  - la lettura di una porta valida.
- Il test `test_g53_03_stessi_servizi_in_scrittura_e_in_lettura` è stato aggiunto dopo l'esecuzione sul commit
  congelato. È verde anche lì: lega le due liste di servizi, perché non torni l'asimmetria.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 91e77d8) | Prove di discriminazione |
|---|---|---|---|---|---|
| G53-01 | Media | Corretto | `url_locale` richiede un percorso conforme alla RFC 3986: solo caratteri ammessi, quindi ASCII, e sequenze `%HH` complete (`_PERCORSO_URI`). Un prefisso di percorso valido resta ammesso | `test_giro53.py::test_g53_01_percorso_non_valido_rifiutato` (7); `…_indirizzi_validi_restano_ammessi` (5, protettivo) | G53-01-percorso |
| G53-02 | Bassa | Corretto | `_non_raggiungibile` riceve l'indirizzo della richiesta fallita e mostra schema, host e porta di quello. Il messaggio dice che Ollama «non è raggiungibile» e chiede di controllare che sia avviato e che indirizzo e porta siano corretti | `…_messaggio_con_l_indirizzo_della_richiesta` (le impostazioni cambiano durante la richiesta) | G53-02 |
| G53-03 | Bassa | Corretto | La rotta accetta il modello solo per `servizi.SERVIZI` (OpenAI, Anthropic, Gemini, Ollama), come la lettura; il consenso resta ammesso anche per il ponte | `…_nessun_modello_per_il_ponte`; `…_modello_e_consenso_dei_servizi_restano_ammessi` (protettivo); `…_stessi_servizi_in_scrittura_e_in_lettura` | G53-03 |
| G53-04 | Media | Corretto | Nuova `avvio.leggi_salute`: la risposta vale solo con `ok` vero, `app` uguale al nome del programma e una versione non vuota. Decodifica rigorosa, richiesta diretta a 127.0.0.1 senza proxy, nessuna redirezione seguita. `risponde_salute` e l'autotest la usano; l'autotest richiede anche che la versione coincida con quella del programma | `…_servizio_estraneo_non_e_un_istanza` (7, di cui 6 rossi); `…_redirezione_non_seguita`; `…_autotest_rifiuta_una_versione_diversa`; `…_controllo_locale_senza_proxy` (protettivo) | G53-04-app, -versione, -redirezione, -autotest |
| G53-05 | Media | Corretto | `leggi_blocco` usa la decodifica rigorosa e accetta solo un intero JSON vero fra 1 e 65535, senza conversioni; ogni altro contenuto rende il blocco orfano | `…_blocco_non_valido_e_orfano` (11, di cui 8 rossi); `…_blocco_valido_letto` (protettivo) | G53-05-tipo, -intervallo, -rigorosa |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altre richieste HTTP a servizi locali:** l'unica altra è quella a Ollama (`servizi._apri`), che già non usa
   proxy e non segue redirezioni.
2. **Altre letture di file esterni con conversione coercitiva a intero:** nessuna. `max_caratteri_documento` si
   legge già con `type(...) is int`. Le altre `json.loads` del programma leggono dati interni dell'archivio, scritti
   dal programma stesso.
3. **Altri messaggi costruiti rileggendo le impostazioni dopo un errore:** nessuno. `_base` ora si usa solo per
   costruire la richiesta.
4. **Altre voci accettate in scrittura e scartate in lettura:** confrontate le cinque voci pubbliche della rotta
   con `_valore_salvato`:
   - interruttore, servizio e consenso: stesse regole e stesso insieme di servizi (verificato: ponte, OpenAI,
     Anthropic, Gemini, Ollama in entrambi);
   - `ai_modello`: era l'unica divergenza;
   - `ollama_url`: è la sola asimmetria rimasta, ed è voluta. La rotta rifiuta un indirizzo non locale; la lettura
     conserva quello salvato, perché sia visibile, e lo rifiuta al momento dell'uso (D-088, arbitrato del giro 51).
     Non si perde nulla in silenzio.

## Test esistenti modificati

- `tests/test_avvio.py`, `_SaluteFinta`: ora risponde con il nome e la versione del programma. Prima rispondeva
  `"app": "finta"` e richiedeva che un'applicazione estranea fosse presa per un'istanza, cioè codificava il difetto
  G53-04 come atteso (indicazione del revisore). Il caso estraneo è in `test_giro53.py`.
- `tests/test_ai.py::test_provider_non_raggiungibile`: il testo atteso diventa «Ollama non è raggiungibile
  all'indirizzo …» (G53-02).

## Prove di discriminazione

- Nuove: 10.
- Riposizionata: 1 (G52-03-credenziali, la riga della condizione ora prosegue con il controllo del percorso).
- Scartata: G53-01-ascii, perché non discriminava. Il controllo `isascii()` che perturbava era ridondante: un carattere
  non ASCII può stare solo nel percorso, che l'espressione della RFC 3986 rifiuta già; nell'host e nella porta lo
  escludono i controlli esistenti. Il controllo è stato tolto, e resta un solo meccanismo.
- Totale: 577 prove (567 + 10).
- Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Numeri

- Suite: 1491 test verdi su Linux (1453 + 38 in `tests/test_giro53.py`).

## Limiti dichiarati

- **Il controllo dell'istanza verifica l'identità dichiarata nella risposta.** Non è un'autenticazione: un processo
  locale deliberatamente ostile può imitarla. Il revisore lo dice esplicitamente della correzione che propone.
- **Un'altra versione del programma già aperta è riconosciuta come istanza.** Se ne apre l'indirizzo, invece di
  avviarne una seconda. Solo l'autotest richiede la versione esatta.

## Non eseguito

- **Collaudo di livello C** (A2, H1–H34), compreso il ponte con una risposta vera: da eseguire a cura del committente.
- **Test su macOS e Windows per questo commit:** dipendono dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
