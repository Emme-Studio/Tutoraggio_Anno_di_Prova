# Rimediazione del giro 66 di audit

**Base congelata:** commit `1aabaf8`, cioè il codice di `57f2998` (rev72) più le evidenze CI.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 1 (Alto condizionato, oggettivo). Accettato 1, scartati 0, rimandati 0.

**Decisioni del committente:** nessuna nuova per il codice. Percorso: «vai avanti con i giri fino a domani alle 14».

## Arbitrato

- **E2: superato** (`_togli_precedente`: uscite anticipate sull'aggregato prima di guardare i componenti).
- **E10:** test sul commit congelato (`ROSSO_SU_1aabaf8.txt`), sul percorso reale: 4 test, 3 falliti per la ragione
  attesa (chiave precedente rimasta nel secondo componente con il primo illeggibile; idem con una voce vuota nel
  primo; voce vuota non tolta dall'eliminazione), 1 protettivo verde.
- **G66-01 viene dalle mie correzioni dei giri 61 e 63:** avevo reso componente per componente l'eliminazione e il
  salvataggio riuscito, ma non le due uscite anticipate del salvataggio fallito.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 1aabaf8) | Prove di discriminazione |
|---|---|---|---|---|---|
| G66-01 | Alta (cond.) | Corretto | `_togli_precedente` lavora componente per componente: legge ogni componente (uno illeggibile segna l'incertezza ma non ferma gli altri), toglie ogni voce presente (anche vuota), poi rilegge ogni componente; esiti «nessuna», «tolta», «rimasta», «incerta». Stessa forma: `_cancella_dove_presente` (eliminazione) toglie anche le voci vuote | `test_giro63.py::test_g66_01_primo_illeggibile_non_impedisce_di_togliere_dal_secondo`; `…_voce_vuota_nel_primo_non_nasconde_la_precedente`; `…_eliminazione_toglie_anche_la_voce_vuota`; protettivo `…_nessuna_chiave_resta_nessuna` | G66-01-illeggibile, G66-01-vuota, G66-01-elimina-vuota |

## Cercando la stessa forma (§4.2)

- **Tutte le operazioni che modificano il portachiavi ora lavorano per componente:** eliminazione
  (`_cancella_dove_presente`), salvataggio riuscito (`_togli_chiavi_diverse`), salvataggio fallito
  (`_togli_precedente`). Le letture che dicono «quale chiave è in uso» (`leggi_chiave`, `stato_chiave`) restano
  sull'aggregato, perché è l'aggregato che il programma usa.
- **Voce vuota:** `leggi_chiave` e `stato_chiave` trattano una voce vuota come assenza di una chiave utilizzabile,
  che è corretto per l'uso; le tre operazioni di modifica la trattano come voce salvata da togliere.

## Prove di discriminazione

- Nuove: 3. Riposizionate: 4 (G61-01 e G59-03 sulle nuove righe dell'esito; G63-01-precedente sulla cancellazione
  per componente di `_togli_precedente`; G65-01-rimasta con un'ancora più lunga, perché la riga ora compare due
  volte).
- Totale: 645 prove (642 + 3). Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- I portachiavi reali non sono eseguiti qui (componenti simulati dentro un vero `ChainerBackend`).

## Non eseguito

- **Collaudo di livello C**, a cura del committente.
