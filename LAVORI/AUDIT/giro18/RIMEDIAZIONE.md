# Rimediazione del giro 18 di audit

Base congelata: commit `eebc209` (codice di `4091647`, rev23). Revisore: ChatGPT (sforzo Alto). Primo dei 4 giri
autorizzati da D-050.
Rilievi ricevuti: 2 (Critici 2). Accettati: 2. Scartati: 0. Rimandati: 0.
Decisioni del committente: D-050 (contratto invariato per i giri 18–21). Nessuna nuova decisione necessaria
(correzioni tecniche, D-051). Restano aperte, del committente: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (138/138 nomi, posizioni, impronte e righe; SHA-256, dimensione e CRC).
- **E10:** entrambi i rilievi riprodotti con test rossi sul codice di 4091647 (`ROSSO_SU_2db1e16.txt`: 8 falliti e
  2 passati), entrambi fino al compito approvato con natura «documento».
- **Indicazioni strutturali accolte:** la classificazione dei paragrafi del giro 17 estesa ai blocchi, con un ramo
  finale che lascia il segnaposto invece di omettere; una regola sola di selezione delle alternative, applicata
  prima dell'estrazione a corpo e intestazioni attive (quindi condivisa da paragrafi, caselle e controllo). Per le
  scelte multiple è stata adottata la variante prudenziale proposta dal revisore (nessun testo con avviso), non una
  selezione per profilo di compatibilità, che non è determinabile senza sapere quali spazi dei nomi Word conosce.
- **Responsabilità:** G18-01 è la metà mancante della regola del giro 17 (applicata ai paragrafi, non ai blocchi).
  G18-02 è un errore dell'autore al giro 17: `mc:Choice` messo fra i contenitori senza la regola «una sola».

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 2db1e16) | Prove di discriminazione |
|---|---|---|---|---|---|
| G18-01 | Critica | Corretto | `_blocchi_docx`: `_METADATI_BLOCCO` saltati, `_CONTENITORI_BLOCCO` attraversati, ramo finale con segnaposto e avviso | `test_g18_01_blocco_importato_lascia_un_segnaposto`, `…_blocco_sconosciuto_senza_testo`, `…_fino_al_compito_approvato`; protettivo `…_metadati_di_blocco_non_separano` | G18-01, -sconosciuto, -approvazione, -metadati |
| G18-02 | Critica | Corretto | `_alternative_ambigue` (esattamente una scelta) su corpo e intestazioni attive prima dell'estrazione; alternative di blocco attraversate | `test_g18_02_alternative_multiple_nessun_testo` (corpo, casella, intestazione), `…_alternativa_di_blocco`, `…_fino_al_compito_approvato`; protettivo `…_una_scelta_letta_una_volta_senza_riserva` | G18-02, -intestazione, -blocco, -approvazione |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Qualunque blocco sconosciuto senza testo** (non solo `w:altChunk`): stessa omissione; ora segnaposto.
2. **Alternativa al livello dei blocchi** (fra i paragrafi del corpo): spariva anche con una sola scelta; ora si
   legge la scelta.
3. **Alternative multiple nelle caselle e nelle intestazioni:** stessa concatenazione; il controllo si applica a
   tutte le parti lette.

## Test esistenti modificati

Nessuno.

## Prove di discriminazione ritirate o riposizionate

Nessuna.

## Numeri

- Suite: 1013 test verdi su Linux (1003 + 10 in `tests/test_giro18.py`).
- Prove di discriminazione: 314 (306 + 8 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Non eseguito

- Collaudo di livello C: a carico del committente.
- Rendering con Microsoft Word dei documenti di prova (né l'autore né il revisore lo hanno a disposizione qui): i
  test controllano la semantica dichiarata dei costrutti, non la resa grafica.
