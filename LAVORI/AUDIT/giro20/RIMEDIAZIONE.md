# Rimediazione del giro 20 di audit

Base congelata: commit `0e5a772` (codice di `f650bf1`, rev25). Revisore: ChatGPT (sforzo Alto). Terzo dei 4 giri
autorizzati da D-050.
Rilievi ricevuti: 2 (Critici 1, Medi 1). Accettati: 2. Scartati: 0. Rimandati: 0.
Decisioni del committente: D-050 in vigore. Nessuna nuova decisione necessaria (correzioni tecniche, D-053). Restano
aperte, del committente: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (146/146 ancoraggi; SHA-256, dimensione e CRC).
- **E10:** entrambi i rilievi riprodotti con test rossi sul codice di f650bf1 (`ROSSO_SU_223b627.txt`: 16 falliti e
  3 passati), G20-01 fino al compito approvato con natura «documento».
- **Indicazione strutturale accolta nell'effetto:** il revisore proponeva due rappresentazioni del testo (da mostrare
  e da verificare). Ottengo la stessa proprietà con un testo solo e due segni distinti di inizio e fine: la verifica
  maschera ogni segmento alterato prima di cercare la citazione. Nessuna condizione aggiunta a `_attaccato` (il
  revisore lo sconsigliava).
- **Responsabilità:** G20-01 è un errore della correzione del giro 19 dell'autore (segnaposto uguali ai due lati:
  separano ma non escludono). G20-02 è un difetto originario del giro 10.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 223b627) | Prove di discriminazione |
|---|---|---|---|---|---|
| G20-01 | Critica | Corretto | `documenti`: segni `INIZIO_ALTERATO`/`FINE_ALTERATO` intorno ai run alterati; `proposte._senza_segmenti_alterati` nella verifica; citazioni con uno dei tre segni rifiutate | `test_g20_01_segmento_formattato_non_citabile` (6), `…_fino_al_compito_approvato`, `…_regola_dei_segmenti` (3), `…_citazione_con_un_segno_non_verificata` (3; FFFC già respinto dal giro 17); protettivo `…_testo_fuori_dai_segmenti_resta_citabile` | G20-01, -approvazione, -regola, -segni, -chiusura, -fuori, -estrazione |
| G20-02 | Media | Corretto | `_unisci_testi`: elemento non oggetto → 502; blocco scelto senza testo → 502 | `test_g20_02_blocchi_malformati_rifiutati` (4); protettivo `…_blocchi_non_scelti_ignorati` | G20-02, -testo |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Tutte le formattazioni del giro 19 che cambiano il valore** (doppio barrato, apice, pedice, posizione, barrato da
   stile), non solo il barrato del revisore: stessa forma, stessi test.
2. **Pezzo della frase alterata** («il 20 dicembre 2026», «Entro il 20 dicembre»): anche questi non citabili.
3. **Segmento non chiuso o segno di fine isolato** nel testo: regola dichiarata e testata.

## Test esistenti modificati

- `tests/test_giro19.py::test_g19_01_formato_che_cambia_il_valore`: esigeva la rappresentazione del giro 19 (due
  segnaposto), che G20-01 dimostra insufficiente; ora esige i segni di inizio e fine. La proprietà del giro 19 (mai
  «20») è invariata.
- `tests/test_giro17.py`, `test_giro18.py`, `test_giro19.py`: le costanti dei segni scritte come sequenze di escape
  (`"￼"`) invece del carattere invisibile; nessun cambiamento di comportamento. Lo stesso in
  `tutorprova/documenti.py` per `SEGNAPOSTO`.

## Prove di discriminazione ritirate o riposizionate

- Riposizionate (la riga perturbata è cambiata): G10-07-testi, G13-01, G13-01-approvazione, G17-02-citazione.
- Nessuna ritirata.

## Numeri

- Suite: 1048 test verdi su Linux (1029 + 19 in `tests/test_giro20.py`).
- Prove di discriminazione: 334 (325 + 9 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Non eseguito

- Collaudo di livello C: a carico del committente.
