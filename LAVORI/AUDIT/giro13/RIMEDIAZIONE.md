# Rimediazione del giro 13 di audit

Base congelata: commit `9e94cb6` (codice di `2e98314`, rev18). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 5 (Critici 1, Alti 1, Medi 2, Bassi oggettivi 1). Accettati: 5. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria per la correzione (tecniche, D-045, che corregge D-039 (a)). Restano
aperte, del committente: Gemini e firma degli eseguibili.

## Arbitrato

- **E2:** superato (118/118 nomi e impronte, SHA-256 e CRC).
- **E10:** ogni rilievo riprodotto con un test rosso sul codice di 2e98314 (`ROSSO_SU_b7bf0e7.txt`: 22 falliti,
  7 passati fra protettivi e parametri già respinti), G13-01 fino al compito approvato.
- **Responsabilità:** G13-01 nasce da una scelta dell'autore al giro 7 (D-039 (a): citazioni «anche senza
  trattini»), presa per tollerare le sillabazioni copiate dal modello. Era sbagliata: ha introdotto un falso positivo
  semantico. D-045 la corregge.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su b7bf0e7) | Prove di discriminazione |
|---|---|---|---|---|---|
| G13-01 | Critica | Corretto | `_normalizza` senza rimozione dei trattini e con sillabazione solo fra lettere; `_contiene` con una sola normalizzazione | `test_g13_01_trattini_che_cambiano_il_senso` (5), `…_approvazione_non_attribuisce_al_documento_una_data_falsa`; protettivo `…_normalizzazioni_legittime_restano` (4) | G13-01, G13-01-approvazione, G13-01-sillabazione |
| G13-02 | Alta | Corretto | `scambio._rev` e la storia usano `valida_revisione` (minimo 1 per definizioni e record, 0 per stati e riferimenti), con massimo `MAX_REVISIONE = 2^62`; `valida_ordine` con il massimo SQLite; `valida_intero_persistente` come base comune | `test_g13_02_revisioni_dello_scambio_con_la_regola_unica` (12: testo, decimale, booleano, 2^63, zero; storia; ordine), `…_revisione_massima_ammessa_e_incrementabile` | G13-02, G13-02-storia, G13-02-massimo |
| G13-03 | Media | Corretto | `valida_citazione`: pagina fino a `MAX_PAGINA = 100 000`; `_verifica_una` non lega la pagina citata nell'interrogazione delle altre pagine (confronto in Python) | `test_g13_03_pagina_non_rappresentabile` (3) | G13-03, G13-03-citazione |
| G13-04 | Media | Corretto | `_riverifica_alla_decisione`, usata da `approva` e `rifiuta` | `test_g13_04_rifiuto_riverifica` (anche l'esito salvato) | G13-04 |
| G13-05 | Bassa (oggettivo) | Corretto | `_ore_mostrate`: per difetto sotto la soglia, per eccesso oltre il limite, al centesimo altrimenti; anche il totale | `test_g13_05_ore_mostrate_coerenti_con_la_soglia`; protettivo `…_valori_esatti_invariati` | G13-05 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Sillabazione che univa cifre** («1-\n2 dicembre» → «12 dicembre»): corretta con G13-01.
2. **Ore degli incontri e totale** con la stessa contraddizione di G13-05 («6 ore … oltre il limite»; «50 su 50 —
   sotto la soglia»): corretti con lo stesso arrotondamento direzionale.
3. **Ordine dei compiti senza massimo** (2^63 → OverflowError nello scambio): massimo SQLite.

## Test esistenti modificati

- `tests/test_giro7.py::test_g7_01_citazioni_vere_restano_trovate`: esigeva che «peertopeer» fosse trovato in
  «peer-to-peer» (trattini ignorati), cioè il comportamento che G13-01 dimostra sbagliato. Ora esige il contrario.
- `tests/test_giro4.py::test_g4_08_…`: esigeva «12,0» mostrato per 11,999 sotto la soglia (G13-05); ora 11,99.

## Prove di discriminazione ritirate o riposizionate

- Ritirate **G7-01-compito** e **G7-01-dopo**: sorvegliavano la variante «senza trattini», che non esiste più (la
  forma che proteggevano non può più presentarsi). Testo delle due prove conservato qui sotto.
- **G7-01** riposizionata sul test delle citazioni senza lettere né cifre (la regola «probante» resta necessaria).
- Riposizionate sulle righe nuove (stessa perturbazione, stesso test): R12, G4-08 (ore), R13, G2-03-approva, G3-09
  (riverifica comune), G6-03-altrove, G10-02-pagina (pagina).

```json
[
 {
  "id": "G7-01-compito",
  "file": "tutorprova/ai/proposte.py",
  "da": "    return len(c) >= MIN_CARATTERI_CITAZIONE and sum(ch.isalnum() for ch in c) >= MIN_CARATTERI_CITAZIONE // 2",
  "a": "    return True",
  "test": "tests/test_giro7.py::test_g7_01_fino_al_compito_approvato",
  "atteso": "trovata",
  "nota": "giro 7: le due difese (lunghezza e lettere/cifre prima e dopo aver tolto i trattini) si coprono a vicenda; la prova toglie l'intera regola della citazione «probante»"
 },
 {
  "id": "G7-01-dopo",
  "file": "tutorprova/ai/proposte.py",
  "da": "    return _probante(senza) and senza in _normalizza(pagina, True)",
  "a": "    return senza in _normalizza(pagina, True)",
  "test": "tests/test_giro7.py::test_g7_01_lunghezza_controllata_anche_senza_trattini",
  "atteso": "assert"
 }
]```

## Numeri

- Suite: 613 test verdi su Linux (584 + 29 in `tests/test_giro13.py`).
- Prove di discriminazione: 256 (248 + 10 nuove − 2 ritirate), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Non eseguito

- Collaudo di livello C: a carico del committente.
