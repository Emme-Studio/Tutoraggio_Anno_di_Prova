# Audit giro 55 — sintesi della risposta di ChatGPT

- **Conversazione:** https://chatgpt.com/c/6b112ee1-c9f8-83eb-9d07-f447d930e4ae
- **Commit esaminato:** `68456c6`, cioè il codice di `0db6dc4` più le evidenze CI. Contratto v27.
- **Risposta:** letta per intero (§0–12 e T1–T8). Il testo integrale **non è salvato in questa cartella**: l'estrazione
  della pagina non si salva su file oltre i 50 000 caratteri. Resta nella conversazione indicata.
- **Errore mio durante la lettura:** alla prima lettura la risposta era ancora in corso, e l'ho presa per interrotta.
  Ho scritto una richiesta di completamento, che non è partita perché la generazione era attiva; l'ho cancellata dalla
  casella. La risposta si è completata da sola.
- **Allegato del revisore non aperto:** il registro dei 282 file.

## Controlli d'arbitrato preliminari

- **E2: superato.** 282 file su 282, impronte, ordine e righe coincidenti, SHA-256 esatto (`66d7b8b5…c7b7`).
- **E1: non applicabile.** C'è un rilievo Alto.
- **E10: i due rilievi sono riprodotti dall'autore** con test rossi sul commit congelato (`ROSSO_SU_68456c6.txt`).
  G55-01 l'ho riprodotto anche a mano, prima dei test: dopo il COMMIT negato, un'operazione successiva «riuscita»
  lascia 0 righe visibili da un'altra connessione.

## Verdetto

- **Voto:** 8,0/10 provvisorio (giro 54: 9,3). **Non ancora idoneo.**
- **Rilievi:** 1 Alto, 1 Basso; nessun Critico. Il criterio di stop non è raggiunto; il revisore chiede un giro 56.
- **Suite:** non installabile nel suo ambiente. Selezione indipendente: 99 test verdi.
- **Verifiche dal vivo dichiarate:**
  - il DM 226/2022, articolo per articolo: tutto conforme;
  - le API e i modelli dei quattro servizi;
  - le condizioni di Gemini in vigore dal 23/03/2026: la restrizione nel SEE c'è, quindi la precauzione G10-06 ha
    fondamento;
  - la documentazione SQLite sulle transazioni, su cui poggia G55-01;
  - la RFC 5545 e il DPR 62/2013.
- **Rimediazioni del giro 54:** tutte riscontrate. G54-02 non è riaperto: G55-02 riguarda una fase precedente.

Indicazione strutturale del revisore: le risorse non si gestiscono per intero quando fallisce un'operazione
intermedia o conclusiva dell'infrastruttura. È la stessa famiglia di G54-02, su un percorso diverso.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G55-01 | Alta | Se il COMMIT fallisce, la transazione SQLite resta aperta. L'operazione successiva è presa per annidata (SAVEPOINT): sembra riuscire, ma non si salva mai. Riguarda ogni scrittura del programma | Riprodotto a mano e con i test. Nella stessa forma: ROLLBACK fallito; e, dopo la mia prima correzione, ROLLBACK TO interno fallito con l'operazione esterna che intercetta l'errore |
| G55-02 | Bassa (oggettivo) | Se la costruzione dell'app o del server fallisce dentro `avvia_server`, l'archivio già aperto non si chiude | Riprodotto (create_app e create_server) |

## Altro

- **Patch proposta dal revisore per G55-01:** se anche il ROLLBACK fallisce, chiudere la connessione e chiedere di
  riavviare il programma. La mia scelta, diversa, è nella rimediazione.
- **Il revisore indica anche i guasti di SAVEPOINT, ROLLBACK TO e RELEASE.** Li ho esaminati, e c'è un caso (vedi
  sopra).
- **Test di fallimento:**
  - T1: sì.
  - T2–T7: no, non accertato.
  - T4: non riprodotto integralmente, per le dipendenze mancanti.
  - T8: con i limiti dichiarati.
