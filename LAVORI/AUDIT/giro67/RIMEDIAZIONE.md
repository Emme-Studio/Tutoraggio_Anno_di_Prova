# Rimediazione del giro 67 di audit

**Base congelata:** commit `b98abfa`, cioè il codice di `73122e8` (rev73) più le evidenze CI.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 2 (1 Alto condizionato, 1 Medio; entrambi oggettivi). Accettati 2, scartati 0, rimandati 0.

**Decisioni del committente:** nessuna nuova per il codice. Percorso: «vai avanti con i giri fino a domani alle 14».

## Arbitrato

- **E2: superato** (`chiavi.py`, `_elimina`: verifica finale `ancora = kr.get_password(...)`, `if ancora:`;
  `docs/COLLAUDO_LIVELLO_C.md` righe 38 e 114).
- **E10:** test sul commit congelato (`ROSSO_SU_b98abfa.txt`): 4 test, 3 falliti per la ragione attesa (due
  eliminazioni con voce vuota rimasta dichiarate riuscite; protocollo C4 con «citazione verificata»), 1 protettivo
  verde (eliminazione effettiva).
- **G67-01 viene dalla mia correzione del giro 66** (verifica finale lasciata sull'aggregato); **G67-02 da righe del
  protocollo scritte ai giri 6 e 41** e non aggiornate dopo D-054, D-058 e D-078.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su b98abfa) | Prove di discriminazione |
|---|---|---|---|---|---|
| G67-01 | Alta (cond.) | Corretto | La verifica finale di `_elimina` è per componente e considera presente anche una voce vuota (`is not None`) | `test_giro67.py::test_g67_01_voce_vuota_rimasta_non_nasconde_la_chiave_nel_secondo`; `…_voce_vuota_rimasta_da_sola_non_e_eliminazione_riuscita`; protettivo `…_eliminazione_effettiva_resta_riuscita` | G67-01, G67-01-vuota |
| G67-02 | Media | Corretto | C4: le proposte approvate hanno natura «inserita a mano» (D-054) e nessuna citazione è dichiarata verificata (D-058). H33: l'attività fuori anno non si registra a mano (D-078); la preparazione passa da un backup modificato e ripristinato su un archivio vuoto, dichiarata come non eseguita dall'autore nell'interfaccia | `…_collaudo_coerente_con_d054_d058_d078` | G67-02 |

## Cercando la stessa forma (§4.2)

- **Verifiche finali sul portachiavi:** l'eliminazione ora verifica per componente; il salvataggio riuscito
  (`_togli_chiavi_diverse`) e quello fallito (`_togli_precedente`) già rileggevano per componente. Le letture «chiave
  in uso» restano sull'aggregato (D-103).
- **Protocollo di collaudo:** ricerca nel file di «verificata», «documento», «fuori dall'anno» e «registra»: nessun'altra
  riga contraddice D-054, D-058 o D-078 fra quelle trovate. Non ho riletto riga per riga tutto il protocollo
  (118 righe) contro tutte le 103 decisioni: dichiarato come non fatto.

## Prove di discriminazione

- Nuove: 3 (una su `docs/COLLAUDO_LIVELLO_C.md`, che diventa il 23° file perturbabile). Riposizionata: 1
  (G63-01-elimina, per la riga di commento aggiunta).
- Totale: 648 prove (645 + 3). Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- I portachiavi reali non sono eseguiti qui.
- La nuova preparazione di H33 (backup modificato a mano) non l'ho eseguita nell'interfaccia: la eseguirà il
  collaudo; se non funzionasse, la riga va corretta.

## Non eseguito

- **Collaudo di livello C**, a cura del committente.
