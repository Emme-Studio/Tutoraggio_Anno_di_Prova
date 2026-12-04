# Rimediazione del giro 64 di audit

**Base congelata:** commit `87697b7`, cioè il codice di `0092699` (rev70) più le evidenze CI.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 1 (Alto condizionato, oggettivo). Accettato 1, scartati 0, rimandati 0.

**Decisioni del committente:** nessuna nuova per il codice. Percorso: «vai avanti con i giri fino a domani alle 14».

## Arbitrato

- **E2: superato** (`chiavi.py` righe 51–64: `_kr_e_motivo` verifica `keyring.get_keyring()` ma restituisce il
  modulo `keyring`).
- **E10:** test sul commit congelato (`ROSSO_SU_87697b7.txt`): 4 test sul percorso reale (nessuna sostituzione di
  `_kr`, portachiavi impostato con `keyring.set_keyring`, controllo di sicurezza di produzione). 3 falliti per la
  ragione attesa (`_kr()` è il modulo; `PasswordDeleteError` dal primo componente; chiave precedente rimasta),
  1 protettivo verde (salvataggio riuscito).
- **G64-01 è un mio errore nella rimediazione del giro 63, e un errore di strato di test (§4.1):** i test del giro
  63 sostituivano `_kr` con l'oggetto catena, cioè con ciò che la funzione avrebbe dovuto ricevere, non con ciò che
  il programma le passa. La correzione del giro 63 era quindi verde nei test e inattiva in produzione.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 87697b7) | Prove di discriminazione |
|---|---|---|---|---|---|
| G64-01 | Alta (cond.) | Corretto | `_kr_e_motivo` restituisce il backend verificato (`keyring.get_keyring()`), non il modulo: le operazioni avvengono sull'oggetto controllato e un portachiavi composto viene scomposto da `_componenti` | `test_giro63.py::test_g64_01_kr_restituisce_il_backend_verificato`; `…_eliminazione_dal_secondo_componente_nel_percorso_reale`; `…_salvataggio_fallito_toglie_la_precedente_nel_percorso_reale`; protettivo `…_salvataggio_riuscito_nel_percorso_reale` | G64-01, G64-01-componenti, G64-01-precedente |

## Cercando la stessa forma (§4.2)

- **Altri test che sostituiscono `_kr`:** molti test dei giri 58–63 lo fanno. Ora `_kr()` restituisce un backend,
  cioè un oggetto con gli stessi metodi degli oggetti sostituiti: la differenza di tipo che ha nascosto G63-01 non
  c'è più. Per il portachiavi composto ci sono ora test sul percorso reale.
- **Verifica fatta dopo la correzione:** tutti i test delle chiavi (giri 2, 11, 31, 58–63, `test_ai`, `test_api`)
  verdi, 282 su 282, prima della suite completa.
- **Lezione registrata:** una correzione che dipende dal tipo di un oggetto va provata con l'oggetto che il
  programma produce, non con uno costruito nel test.

## Prove di discriminazione

- Nuove: 3 (una, G64-01-componenti, ripete la perturbazione di G63-01-componenti sul test del percorso reale).
- Totale: 638 prove (635 + 3). Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- I portachiavi reali non sono eseguiti qui; il portachiavi composto è un vero `ChainerBackend` con componenti
  simulati che `_backend_sicuro` riconosce come Secret Service.

## Non eseguito

- **Collaudo di livello C**, a cura del committente.
