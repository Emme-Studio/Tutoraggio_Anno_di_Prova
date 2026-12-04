# Rimediazione del giro 61 di audit

**Base congelata:** commit `351b5af`, cioè il codice di `2bc5ca8` (rev67) più le evidenze CI.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 2 (2 Alti condizionati; entrambi oggettivi). Accettati 2, scartati 0, rimandati 0.

**Decisioni del committente:** nessuna nuova per il codice. Percorso: «vai avanti con i giri fino a domani alle 14».

## Arbitrato

- **E2: superato** (righe citate verificate: `chiavi.py` 130 e 153–159, `rotte.py` 525, `app.js` 1252 e 1258).
- **E10:** esito dei test sul commit congelato (`ROSSO_SU_351b5af.txt`, worktree separato): 12 test eseguiti, cioè
  gli 11 nuovi (8 in `test_giro61.py`, 3 in `test_ui.py`) più il test G60-01 aggiornato. 10 falliti, 2 verdi.
  - **Per il comportamento:** con «nessun portachiavi» durante il salvataggio l'esito non è incerto; lo stato non
    verificabile non esiste (API, interfaccia: «Nessuna chiave salvata.» e nessun «Elimina la chiave»); con una chiave
    di sessione e un'altra nel portachiavi non c'è avviso; dopo l'eliminazione senza portachiavi l'interfaccia
    dichiarava «Nessuna chiave salvata.».
  - **Per la forma:** `stato_chiave` e `stato_portachiavi` non esistevano (alcuni test falliscono per questo; la
    discriminazione sul comportamento è nelle prove).
  - **I 2 verdi sono protettivi:** lo stato non contiene mai la chiave (C29); assenza verificata mostrata come
    «Nessuna chiave salvata.» senza comando di eliminazione.
- **G61-01 e G61-02 vengono dalla mia correzione del giro 58** (`_senza_portachiavi` trattato come «nessuna») e da
  quella del giro 60, che aveva distinto la chiave di sessione ma non lo stato non verificabile.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 351b5af) | Prove di discriminazione |
|---|---|---|---|---|---|
| G61-01 | Alta (cond.) | Corretto | `_togli_precedente`: qualunque errore nella lettura della chiave precedente, compreso «nessun portachiavi», dà «incerta» (avviso e `precedente_incerta`) | `test_giro61.py::test_g61_01_nessun_portachiavi_durante_il_salvataggio_non_e_nessuna_precedente` | G61-01, G59-03 (riposizionata) |
| G61-02 | Alta (cond.) | Corretto | `chiavi.stato_chiave(servizio)` → `presente` (chiave utilizzabile adesso), `solo_sessione`, `stato_portachiavi` ∈ {presente, assente, non_verificabile}, letto sotto il blocco delle chiavi; portachiavi non raggiungibile, non sicuro o lettura fallita = non_verificabile. `GET /api/chiavi` aggiunge `stato_portachiavi` (i booleani per servizio restano). Interfaccia (`statoChiave`, `mostraEliminaChiave`): «Nessuna chiave salvata.» solo con assenza verificata; con stato non verificabile «Non è possibile verificare se una chiave è salvata…», avviso sulla chiave precedente e «Elimina la chiave» disponibile; con chiave di sessione e un'altra nel portachiavi, avviso che quella salvata tornerà alla chiusura | `test_giro61.py::test_g61_02_portachiavi_non_raggiungibile_e_non_verificabile`; `…_senza_portachiavi_e_non_verificabile`; `…_api_distingue_assenza_e_incertezza`; `…_sessione_e_portachiavi_indipendenti`; `test_ui.py::test_g61_02_portachiavi_non_leggibile_non_e_nessuna_chiave`; `…_sessione_con_chiave_salvata_avvisa_che_tornera`; protettivi `…_assenza_verificata`, `…_chiave_salvata_leggibile`, `…_mai_il_valore`, `test_ui.py::test_g61_02_assenza_verificata_resta_nessuna_chiave` | G61-02-lettura, G61-02-senza, G61-02-api, G61-02-elimina, G61-02-testo, G61-02-sessione |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Chiave di sessione con un'altra ancora nel portachiavi** (caso «rimasta» del giro 58): la frase del giro 60
   diceva solo che la chiave di sessione sparirà; ora si dice anche che quella salvata tornerà attiva.
2. **Il mio test d'interfaccia del giro 60** (`test_g60_01_elimina_senza_portachiavi_avvisa`) si aspettava
   «Nessuna chiave salvata.» dopo l'eliminazione senza portachiavi: era la forma di G61-02. Ora si aspetta lo stato
   non verificabile.
3. **`chiavi.solo_sessione`** (giro 60) non è più usata: tolta; l'informazione viene da `stato_chiave`.

## Restano invariati

- `leggi_chiave` (usata dal coordinatore per la richiesta): restituisce la chiave utilizzabile o None. Lì None vuol
  dire «nessuna chiave da usare adesso», che è vero anche con il portachiavi non verificabile; non dichiara nulla
  sul salvataggio.

## Prove di discriminazione

- Nuove: 7.
- Riposizionate: 4 (`chiavi-mai-restituite`, `G60-02-api`, `G60-02-interfaccia`: la rotta e l'interfaccia ora usano
  lo stato; `G59-03`: la riga dell'esito incerto è cambiata).
- Totale: 626 prove (619 + 7).
- Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- Portachiavi reali non eseguiti qui: «non raggiungibile» è simulato (backend che solleva `NoKeyringError` o un
  errore generico, oppure `_kr` None).
- Su un computer senza portachiavi sicuro l'interfaccia mostra sempre lo stato non verificabile e il comando di
  eliminazione: è vero (il programma non può sapere se una chiave fu salvata prima), anche se ripetitivo.

## Non eseguito

- **Collaudo di livello C**, a cura del committente (voce proposta nei giri 59–61: salvare, riavviare, eliminare,
  controllare nel portachiavi del sistema; aggiungere: con il portachiavi bloccato, verificare il testo «Non è
  possibile verificare…»).
