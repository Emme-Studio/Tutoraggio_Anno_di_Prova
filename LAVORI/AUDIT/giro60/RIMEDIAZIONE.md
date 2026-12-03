# Rimediazione del giro 60 di audit

**Base congelata:** commit `5b5f478`, cioè il codice di `64acd3c` (rev66) più le evidenze CI.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 2 (1 Alto condizionato, 1 Basso; entrambi oggettivi). Accettati 2, scartati 0, rimandati 0.

**Decisioni del committente:** nessuna nuova per il codice. Percorso: «vai avanti con i giri fino a domani alle 14»
(3 dicembre, 22:58).

## Arbitrato

- **E2: superato** (le righe e le funzioni citate corrispondono a `chiavi.py`, `rotte.py` e `app.js` del commit
  esaminato).
- **E10:** esito dei test sul commit congelato (`ROSSO_SU_5b5f478.txt`, worktree separato): 9 falliti, 2 verdi.
  - **Per il comportamento:** l'eliminazione senza portachiavi non restituisce alcun avviso; la rotta DELETE non lo
    porta; il salvataggio senza portachiavi non segnala la chiave precedente non verificata (anche con un backend
    non sicuro); l'interfaccia scrive «Una chiave è salvata» per una chiave di sola sessione e non mostra nulla
    dopo l'eliminazione.
  - **Per la forma del contratto:** `elimina_chiave` restituiva `None` (ora una stringa, vuota se l'eliminazione è
    verificata); `GET /api/chiavi` non aveva `solo_sessione`.
  - **I 2 verdi sono protettivi:** salvataggio riuscito con un portachiavi sicuro (nessun avviso) e frase
    «Una chiave è salvata» con un portachiavi che conserva la chiave. Devono restare verdi.
- **G60-01 è un caso che le mie correzioni dei giri 58–59 non coprivano:** avevo trattato il portachiavi non
  raggiungibile come «nessuna chiave precedente».

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 5b5f478) | Prove di discriminazione |
|---|---|---|---|---|---|
| G60-01 | Alta (cond.) | Corretto | Senza portachiavi raggiungibile (`_kr()` None, anche per un backend non sicuro) l'eliminazione toglie la chiave della sessione e restituisce l'avviso `AVVISO_PRECEDENTE_NON_VERIFICABILE` (una chiave salvata prima potrebbe essere ancora nel portachiavi e tornare; dove controllare). La rotta DELETE lo porta nel campo `avviso` e l'interfaccia lo mostra come avviso d'errore. Il salvataggio, nello stesso caso, segna `precedente_incerta` e aggiunge la stessa frase agli avvisi «non disponibile» e «non sicuro», che continuano a dire «reinserita al prossimo avvio» | `test_giro60.py::test_g60_01_elimina_senza_portachiavi_non_si_dichiara_verificata`; `…_rotta_delete_riporta_l_avviso`; `…_salva_senza_portachiavi_dice_che_la_precedente_non_e_verificata`; `…_salva_con_backend_non_sicuro_…`; `test_ui.py::test_g60_01_elimina_senza_portachiavi_avvisa`; protettivi `…_elimina_con_portachiavi_verificata_senza_avviso`, `…_salva_con_portachiavi_nessun_avviso_sulla_precedente` | G60-01-elimina, G60-01-rotta, G60-01-interfaccia, G60-01-salva, G60-01-coda |
| G60-02 | Bassa | Corretto | `chiavi.solo_sessione(servizio)`; `GET /api/chiavi` aggiunge `solo_sessione` (per servizio, vero solo se la chiave in uso è nella memoria della sessione). L'interfaccia scrive «Una chiave è in uso solo per questa sessione (non viene mai mostrata): non è nel portachiavi del sistema e sparirà alla chiusura del programma.»; «Una chiave è salvata» solo per una chiave nel portachiavi. I campi booleani per servizio restano com'erano | `test_giro60.py::test_g60_02_api_distingue_la_chiave_di_sessione`; `…_api_chiave_nel_portachiavi_non_e_di_sessione`; `test_ui.py::test_g60_02_chiave_di_sessione_non_dichiarata_salvata`; protettivo `test_ui.py::test_g60_02_chiave_nel_portachiavi_dichiarata_salvata` | G60-02-api, G60-02-interfaccia |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **L'eliminazione con un errore «senza portachiavi»** (`_senza_portachiavi(e)` nel blocco get/delete) usciva in
   silenzio come il caso `_kr()` None: ora restituisce lo stesso avviso.
2. **Test esistenti che confermavano la frase inesatta di G60-02:** `test_ui.py::test_assistente_servizio_in_rete_avviso_privacy`,
   `::test_g28_02_chiave_scritta_dopo_il_clic_non_si_perde`, `::test_g31_01_elimina_chiave_non_si_sovrappone_al_salvataggio`.
   Nell'ambiente di prova non c'è un portachiavi sicuro, quindi la chiave è di sola sessione: si aspettavano
   «Una chiave è salvata», cioè il difetto. Ora si aspettano la frase di sessione (costante `SOLO_SESSIONE`).
3. **Errore mio nella prima stesura del test d'interfaccia di G60-01, corretto prima delle prove definitive:** anche
   l'avviso del salvataggio contiene la frase cercata, quindi la prova G60-01-interfaccia non discriminava. Il test
   ora toglie i messaggi presenti prima di «Elimina la chiave»; ripetuto il rosso sul commit congelato (in coda a
   `ROSSO_SU_5b5f478.txt`).

## Prove di discriminazione

- Nuove: 7.
- Riposizionate: 2 (`chiavi-mai-restituite`: la rotta GET ora costruisce `presenti`; `G31-01-portachiavi`:
  `elimina_chiave` restituisce l'esito di `_elimina`).
- Totale: 619 prove (612 + 7).
- Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- **Portachiavi reali non eseguiti qui:** il caso «non raggiungibile» è simulato sostituendo `_kr`. Su Windows e
  macOS la CI esegue la suite ma non salva una chiave nel portachiavi del sistema.
- **Il programma non può sapere** se nel portachiavi irraggiungibile c'è davvero una chiave: l'avviso lo dice come
  possibilità e indica dove controllare. Non lo afferma e non lo esclude.

## Non eseguito

- **Collaudo di livello C**, a cura del committente. Voce proposta (giri 59–60): salvare una chiave, chiudere e
  riaprire il programma, controllare che la chiave ci sia e sia nel portachiavi del sistema; eliminarla e
  controllare che non ci sia più.
