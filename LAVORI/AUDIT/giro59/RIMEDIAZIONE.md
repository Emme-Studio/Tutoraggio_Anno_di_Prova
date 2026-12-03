# Rimediazione del giro 59 di audit

**Base congelata:** commit `b63f72d`, cioè il codice di `423a5fa` più le evidenze CI.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 3 (1 Alto condizionato, 1 Medio, 1 Basso; tutti oggettivi). Accettati 3, scartati 0, rimandati 0.

**Decisioni del committente:** nessuna nuova per il codice. Opzione A scelta alle 17:40 per il percorso (D-096).

## Arbitrato

- **E2: superato.**
- **E10:**
  - G59-02 riprodotto a mano dall'autore con il backend nullo, prima dei test (vedi la sintesi).
  - Esito dei test sul commit congelato (`ROSSO_SU_b63f72d.txt`, worktree separato): 6 su 6 falliti.
    - **Per il comportamento:** la chiave finisce nel backend non di sistema; il backend nullo risulta persistente;
      la chiave precedente non verificabile viene dichiarata rimasta.
    - **Anche perché la funzione di controllo non esisteva:** backend di sistema riconosciuti, catena, salvataggio
      non conservato. Per questi la discriminazione sul comportamento è nelle prove.
- **G59-03 è un difetto della mia correzione G58-02.** Avevo trattato «non verificabile» come «rimasta».

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su b63f72d) | Prove di discriminazione |
|---|---|---|---|---|---|
| G59-01 | Alta (cond.) | Corretto | Sono ammessi solo i portachiavi del sistema operativo (`MODULI_PORTACHIAVI_SICURI`: Windows, macOS, Secret Service, libsecret, KWallet). Un backend composto (`ChainerBackend`) è ammesso solo se lo sono tutti i suoi componenti, e almeno uno c'è. Con un altro backend, la chiave resta nella memoria della sessione e l'avviso dice perché | `test_giro59.py::test_g59_01_backend_non_di_sistema_non_riceve_la_chiave`; `…_backend_nullo_non_ammesso`; `…_backend_di_sistema_riconosciuti`; `…_catena_ammessa_solo_se_tutti_i_componenti_lo_sono` | G59-01, G59-01-catena, G59-01-kr |
| G59-02 | Media | Corretto | Dopo `set_password` la chiave si rilegge: vale come salvata solo se coincide. Altrimenti si segue il percorso del salvataggio fallito (sessione, chiave precedente, avviso) | `…_salvataggio_non_conservato_non_e_persistente` | G59-02 |
| G59-03 | Bassa | Corretto | `_togli_precedente` restituisce quattro esiti: nessuna, tolta, rimasta (accertato), incerta (non verificabile). Con «incerta» l'avviso dice che non è stato possibile verificare (`precedente_incerta`) e non dichiara nulla come certo | `…_precedente_non_verificabile_non_dichiarata_rimasta` | G59-03, G59-03-avviso |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Lettura ed eliminazione** usano lo stesso controllo (`_kr()`): da un backend non di sistema non si legge e non si
   elimina; vale la memoria della sessione.
2. **Errore mio durante la correzione, corretto prima dei test definitivi:** `imposta_chiave` chiamava direttamente
   il controllo del backend invece di `_kr()`. Così i test che sostituiscono `_kr` non avevano effetto, e una chiave
   restava nella sessione da un test all'altro.

## Test esistenti modificati

- `tests/test_ai.py::test_chiave_portachiavi_disponibile` e `::test_g2_10_eliminazione_chiave_verificata`: usano un
  backend definito nel test, che non è un portachiavi di sistema. Ora lo dichiarano sicuro con
  `monkeypatch.setattr(chiavi, "_backend_sicuro", ...)`, per continuare a provare salvataggio ed eliminazione.

## Prove di discriminazione

- Nuove: 6.
- Riposizionate: 2 (G58-02 e G58-02-avviso: le righe ora usano l'esito a quattro valori).
- Totale: 612 prove (606 + 6).
- Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Numeri

- Suite: 1539 test verdi su Linux (1533 + 6 in `tests/test_giro59.py`).

## Limiti dichiarati

- **Backend reali non eseguiti qui:**
  - i portachiavi di sistema (Windows, macOS) sono riconosciuti dal nome del modulo di `keyring`;
  - un backend in chiaro (`keyrings.alt`) è simulato.
  La CI su Windows e macOS esegue la suite, ma non salva davvero una chiave nel portachiavi del sistema: da
  verificare nel collaudo di livello C.
- **Utenti Linux** con un backend diverso da Secret Service, libsecret o KWallet: avranno la chiave solo per la
  sessione.

## Non eseguito

- **Collaudo di livello C**: a cura del committente. Aggiungerei una voce: salvare una chiave, chiudere e riaprire il
  programma, controllare che la chiave ci sia e che sia nel portachiavi del sistema.
