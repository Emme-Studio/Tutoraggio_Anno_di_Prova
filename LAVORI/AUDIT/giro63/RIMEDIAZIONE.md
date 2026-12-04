# Rimediazione del giro 63 di audit

**Base congelata:** commit `369d47b`, cioè il codice di `633756b` (rev69) più le evidenze CI.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 1 (Alto condizionato, oggettivo). Accettato 1, scartati 0, rimandati 0.

**Decisioni del committente:** nessuna nuova per il codice. Percorso: «vai avanti con i giri fino a domani alle 14».

## Arbitrato

- **E2: superato** (`_backend_sicuro` ammette il `ChainerBackend`; `_elimina` e `_togli_precedente` cancellano
  sull'aggregato).
- **E10:** la semantica della libreria dichiarata dal revisore l'ho verificata sul codice di keyring installato qui
  (25.7.0, `keyring/backends/chainer.py`): `delete_password` agisce sul primo componente e prosegue solo con
  `NotImplementedError`; `get_password` restituisce la prima chiave trovata. Il progetto richiede `keyring>=25,<26`.
  Test sul commit congelato (`ROSSO_SU_369d47b.txt`): 5 test, 4 falliti per la ragione attesa
  (`PasswordDeleteError` dal primo componente; 503 «ancora nel portachiavi»; chiave precedente rimasta nel secondo
  componente), 1 protettivo verde (portachiavi semplice).
- **G63-01 viene dalla mia correzione del giro 59**, che ha ammesso il portachiavi composto senza adeguare
  l'eliminazione.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 369d47b) | Prove di discriminazione |
|---|---|---|---|---|---|
| G63-01 | Alta (cond.) | Corretto | `_componenti(kr)` scompone un `ChainerBackend` nei portachiavi semplici; `_cancella_dove_presente(kr, servizio)` cancella la chiave in ogni componente che la contiene, prosegue anche se un componente fallisce e alla fine rilancia il primo errore. Usata da `_elimina` e da `_togli_precedente`; resta la verifica finale sull'aggregato | `test_giro63.py::test_g63_01_eliminazione_dal_secondo_componente`; `…_da_entrambi_i_componenti`; `…_salvataggio_fallito_toglie_la_precedente_dal_secondo_componente`; `…_un_componente_che_rifiuta_non_ferma_gli_altri`; protettivo `…_portachiavi_semplice_invariato` | G63-01-componenti, G63-01-prosegue, G63-01-precedente, G63-01-elimina |

## Cercando la stessa forma (§4.2)

- **Lettura e salvataggio sull'aggregato:** `get_password` della catena restituisce la prima chiave trovata, che è
  quella che il programma userebbe: coerente con «chiave in uso». `set_password` scrive nel primo componente e la
  rilettura sull'aggregato (G59-02) restituisce la chiave appena scritta, perché il primo componente viene letto per
  primo. Nessuna modifica.

## Limiti dichiarati

- Fra portachiavi diversi l'eliminazione non è transazionale: se un componente rifiuta, gli altri vengono puliti e
  l'esito è un errore che dice che la chiave potrebbe essere ancora salvata (rilettura dell'interfaccia del giro 62).
- I portachiavi reali non sono eseguiti qui; la semantica è riprodotta con componenti simulati dentro un vero
  `ChainerBackend` di keyring.

## Prove di discriminazione

- Nuove: 4. Riposizionate: 0. Totale: 635 prove (631 + 4). Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Non eseguito

- **Collaudo di livello C**, a cura del committente.
