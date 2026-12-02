# Rimediazione del giro 39 di audit

Base congelata: commit `cc9de9c` (codice di `4d93a43`). I test rossi sono stati eseguiti su `86c7ebc`, che registra
soltanto il pacchetto del giro 39 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto).

Rilievi ricevuti: 2 (Alto 1, Medio 1). Accettati: 2. Scartati: 0. Rimandati: 0. Osservazioni non contate dal
revisore: 2 (una accolta, una non accolta, con motivo).

Decisioni del committente:
- Nessuna nuova decisione necessaria (D-073).
- Invariante «I13» e precondizione di revisione nel server: in attesa della risposta del committente.
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (217 file).
- **E10:** entrambi i rilievi sono riprodotti con test rossi sul codice di 4d93a43 (`ROSSO_SU_86c7ebc.txt`, worktree
  separato: 2 falliti, per la ragione attesa).
- **Responsabilità:** entrambi i difetti li ho introdotti io con la correzione G38-01.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 86c7ebc) | Prove di discriminazione |
|---|---|---|---|---|---|
| G39-01 | Alta | Corretto | I messaggi conservati si dimenticano con `dimenticaMessaggiPonte`, che cambia anche l'«epoca» del ponte. Una preparazione conserva e mostra il suo messaggio solo se l'epoca non è cambiata nel frattempo. La funzione è chiamata dal pulsante «Spegni l'assistente» e da ogni rilettura dello stato che trova l'assistente spento, qualunque sia la via da cui è stato spento | `test_ui.py::test_g39_01_preparazione_tardiva_non_riporta_il_messaggio_dopo_lo_spegnimento` | G39-01, G39-01-epoca, G38-01-spegni (riposizionata) |
| G39-02 | Media | Corretto | Il messaggio conservato porta il subagente con cui è stato preparato. L'intestazione lo dice («Messaggio pronto per «…»», «Ultimo messaggio preparato … per «…»»), e la vista riaperta ripropone quel subagente nel selettore, così la risposta si importa con il suo schema | `…_messaggio_conservato_con_il_suo_subagente` | G39-02, G39-02-memoria |

## Osservazioni del revisore (§8.3)

| Osservazione | Esito | Motivo |
|---|---|---|
| A2: una data annuale aggiunta alla descrizione di un compito non fa fallire nessun test del modello | Accolta | Nuovo test `test_modello.py::test_nessuna_data_annuale_nei_testi_del_modello`: titoli, descrizioni, fonti e consegne dei compiti, e i testi dei tipi di documento, non contengono date di un anno determinato. Prova A2-testi (la perturbazione del revisore) |
| C02: «art. 999» nella fonte di un compito non fa fallire `test_fonti` | Non accolta in questo giro | Un controllo sull'intervallo degli articoli richiede il numero di articoli del DM 226/2022 letto sul testo primario. Gli articoli del DM non li ho verificati di persona: il limite è già dichiarato. Un elenco atteso ricavato dal modello stesso sarebbe circolare |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altri risultati conservati oltre la vita della pagina:** l'unico deposito a livello di modulo è `messaggiPonte`.
   Le proposte e le chiavi stanno nell'archivio o nel portachiavi, e una rilettura le ritrova.
2. **Altre operazioni che possono finire dopo lo spegnimento dell'assistente:** la richiesta diretta. Il server l'ha
   già eseguita mentre l'assistente era acceso e le proposte create sono dati dell'archivio, in attesa di
   approvazione. L'esito diventa un avviso. Nessuna modifica.

## Test esistenti modificati

- Nessuno.

## Prove di discriminazione

- Nuove (5): G39-01, G39-01-epoca, G39-02, G39-02-memoria, A2-testi.
- Riposizionate:
  - G36-02 (nuove righe nel blocco della preparazione);
  - G38-01-vista e G38-01-percorso (nuova apertura della vista con il subagente);
  - G38-01-spegni: dal giro 39 la cancellazione passa da `dimenticaMessaggiPonte`, chiamata da due punti. Si perturba
    la cancellazione dentro la funzione.
- Totale: 447 prove (442 + 5 nuove).

## Numeri

- Suite: 1206 test verdi su Linux (1203 + 2 in `tests/test_ui.py` + 1 in `tests/test_modello.py`).
- Prove di discriminazione: 447, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- La rilettura dello stato che dimentica i messaggi quando trova l'assistente spento (per esempio dopo un ripristino o
  una sincronizzazione) non ha un test dedicato. Nell'interfaccia l'assistente si spegne solo dal suo pulsante, che è
  provato.

## Non eseguito

- Test su macOS e Windows per questo commit: dipende dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- Collaudo di livello C (H22–H32): da eseguire a cura del committente.
