# Rimediazione del giro 65 di audit

**Base congelata:** commit `d6e1314`, cioè il codice di `297ef97` (rev71) più le evidenze CI.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 1 (Alto condizionato, oggettivo). Accettato 1, scartati 0, rimandati 0.

**Decisioni del committente:** nessuna nuova per il codice. Percorso: «vai avanti con i giri fino a domani alle 14».

## Arbitrato

- **E2: superato** (ramo riuscito di `imposta_chiave`: nessuna verifica degli altri componenti).
- **E10:** test sul commit congelato (`ROSSO_SU_d6e1314.txt`), tutti sul percorso reale (portachiavi impostato con
  `keyring.set_keyring`, nessuna sostituzione di `_kr`): 4 test, 3 falliti per la ragione attesa (chiave precedente
  rimasta nel secondo componente; nessun `precedente_rimasta`; nessun `precedente_incerta`), 1 protettivo verde
  (copia uguale alla nuova chiave non toccata).
- **G65-01 è un mio errore di analisi del giro 63:** in «stessa forma» avevo concluso che il salvataggio non andava
  toccato, guardando solo quale chiave viene usata e non che cosa resta salvato.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su d6e1314) | Prove di discriminazione |
|---|---|---|---|---|---|
| G65-01 | Alta (cond.) | Corretto | Dopo un salvataggio riuscito e verificato, `_togli_chiavi_diverse` toglie da ogni componente le chiavi diverse dalla nuova e rilegge ogni componente: «pulito» (nessun avviso), «rimasta» (`precedente_rimasta` e avviso con dove rimuoverla), «incerta» (`precedente_incerta` e avviso). La nuova chiave resta persistente | `test_giro63.py::test_g65_01_salvataggio_riuscito_toglie_la_precedente_dagli_altri_componenti`; `…_precedente_che_non_si_toglie_e_dichiarata`; `…_componente_non_leggibile_e_dichiarato_incerto`; protettivo `…_stessa_chiave_in_piu_componenti_non_si_tocca` | G65-01, G65-01-rimasta, G65-01-incerta, G65-01-diverse |

## Errore mio durante la correzione, corretto prima delle prove definitive

- Avevo aggiunto, dopo la pulizia, una seconda rilettura della chiave in uso. Riposizionando la prova G59-02 è
  risultata **non discriminante**: la seconda rilettura copriva da sola il caso del giro 59, cioè i due controlli
  erano ridondanti e uno dei due non era sorvegliato. La pulizia tocca solo valori diversi dalla nuova chiave,
  componente per componente, quindi non può togliere la nuova: ho tolto la seconda rilettura. G59-02 è tornata a
  discriminare.

## Prove di discriminazione

- Nuove: 4. Riposizionate: 1 (G59-02: la riga della rilettura ora ha un'ancora più lunga).
- Totale: 642 prove (638 + 4). Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- I portachiavi reali non sono eseguiti qui (componenti simulati dentro un vero `ChainerBackend`).
- Fra portachiavi diversi l'operazione non è transazionale: se un componente non si lascia pulire, lo si dice.

## Non eseguito

- **Collaudo di livello C**, a cura del committente.
