# Rimediazione del giro 52 di audit

**Base congelata:** commit `f9c53f7`, cioè il codice di `cbd9bfb` più le evidenze CI. I test rossi sono stati
eseguiti su questo commit.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 4 (2 Medi e 2 Bassi, tutti oggettivi). Accettati 4, scartati 0, rimandati 0.

**Decisioni del committente:**
- Nessuna nuova decisione necessaria (D-089).
- Per G52-04 il revisore lascia al committente una scelta funzionale: rendere il limite di caratteri modificabile
  dall'interfaccia. Non è stata fatta. È stato corretto solo il messaggio.
- Restano aperte, e sono sue: Gemini, la firma degli eseguibili e la proposta del giro 51 su Ollama.

## Arbitrato

- **E2: superato.** 269 file su 269, SHA-256 esatto.
- **E10: i rilievi sono riprodotti con test rossi** sul codice di `f9c53f7` (`ROSSO_SU_f9c53f7.txt`, in un worktree
  separato, con l'esito di ogni test). I test falliti per la ragione attesa sono 12. I 10 verdi sono di controllo:
  - 3 casi del limite di caratteri che erano già giusti;
  - 2 indirizzi già rifiutati;
  - 5 indirizzi validi che devono restare accettati.
- **G52-01 e G52-04 sono difetti introdotti dalla mia rimediazione del giro 51.**
  - Per G52-01: avevo tolto `testo_estratto` dalla copertura pubblica, controllando che il ponte riusasse la frase
    già costruita. Non avevo controllato il coordinatore, che invece la ricalcolava.
  - Per G52-04: avevo scritto un'istruzione che l'interfaccia non permette di eseguire.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su f9c53f7) | Prove di discriminazione |
|---|---|---|---|---|---|
| G52-01 | Media | Corretto | Il coordinatore restituisce `c["dichiarazione"]`, cioè la frase inviata all'assistente, come già faceva il ponte (D-039) | `test_giro52.py::test_g52_01_copertura_uguale_fra_assistente_e_interfaccia`: esecuzione completa del coordinatore, con la frase cercata nel testo davvero inviato | G52-01 |
| G52-02 | Bassa | Corretto | Il costo di ogni pagina dopo la prima comprende l'a capo che la separa dalla precedente | `…_limite_rispettato_con_i_separatori` (limiti 29, 30, 31, 40; misura la lunghezza del testo effettivo) | G52-02 |
| G52-03 | Media | Corretto | `url_locale` accetta solo un indirizzo base completo: niente spazi, query, frammento o credenziali; la porta, se c'è, deve essere un numero valido diverso da 0. `_base` usa l'indirizzo salvato così com'è (anche vuoto); il predefinito vale solo se la voce manca. Il messaggio dice di controllare indirizzo e porta e che nessuna richiesta è stata inviata. La rotta usa la stessa funzione | `…_indirizzi_non_validi` (9); `…_indirizzi_validi` (5, protettivo); `…_indirizzo_vuoto_non_sostituito`; `…_rotta_rifiuta_porta_non_valida` | G52-03-porta, -porta-intervallo, -query, -frammento, -credenziali, -porta-zero, -vuoto; R09 riposizionata |
| G52-04 | Bassa | Corretto | La dichiarazione dice dov'è il limite («max_caratteri_documento nel file delle impostazioni») e che è troppo basso, senza un'istruzione che l'interfaccia non permette | `…_nessuna_istruzione_impossibile` | G52-04 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altri consumatori che ricalcolano la frase di copertura:** nessuno. `dichiarazione_copertura` si chiama solo in
   `blocco_documenti`.
2. **Altri punti in cui l'indirizzo Ollama vuoto veniva sostituito:** nessuno, oltre a `_base`.
3. **Altre forme di indirizzo non valido accettate:** credenziali nell'indirizzo, «:» senza porta, porta 0. Sono
   nei test.
4. **Isolamento dei test (difetto dell'infrastruttura di prova, non del programma).**
   - *Come è emerso:* la prima esecuzione della suite completa ha dato 1 fallito: `test_giro40.py::test_g40_01`.
   - *Causa:* solo i test con la fixture `cartella_dati` avevano una cartella dei dati propria. Gli altri, come quelli
     che usano solo `archivio`, scrivevano le impostazioni nella cartella reale dell'utente. Il mio
     `test_g52_04` vi aveva lasciato `max_caratteri_documento: 5`, che restava fra un test e l'altro e fra
     un'esecuzione e l'altra.
   - *Correzione:* in `tests/conftest.py` la fixture `_dati_isolati` è automatica (`autouse`) e dà a ogni test la
     propria cartella; `cartella_dati` la riusa.
   - *Test e prova:* `test_g52_autore_impostazioni_dei_test_mai_nella_cartella_reale`, con la prova
     `G52-autore-isolamento` (perturba `conftest.py`).
   - *Esecuzioni da rifare:* le prove complete già avviate sono state fermate e rifatte da capo, perché anche una prova
     poteva leggere il valore lasciato da un'altra. Gli esiti parziali sono fuori dal conteggio. Il file
     delle impostazioni lasciato dai test nella cartella reale del contenitore è stato spostato in quarantena.
   - *Dopo la correzione:* la cartella reale non viene più ricreata.

## Test esistenti modificati

- `tests/conftest.py`: isolamento automatico della cartella dei dati (vedi sopra). Nessuna asserzione esistente
  cambiata.

## Prove di discriminazione

- Nuove: 11, cioè 10 per i rilievi e 1 per l'isolamento dei test.
- Riposizionata: 1 (R09, la condizione ora controlla anche porta e credenziali).
- Totale: 567 prove (556 + 11).
- Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Numeri

- Suite: 1453 test verdi su Linux (1430 + 23 in `tests/test_giro52.py`), eseguita sull'albero di lavoro dopo la
  correzione dell'isolamento.

## Limiti dichiarati

- **Il limite di caratteri per documento non si cambia dall'interfaccia.** Il valore predefinito (60 000) non provoca
  mai questo caso: succede solo se qualcuno modifica il file a mano. Il messaggio lo dice.
- **Ollama dietro un prefisso di percorso.** Un indirizzo locale come `https://127.0.0.1:8443/ollama` resta ammesso.
  Il revisore lascia al progetto la scelta di ammettere solo schema, host e porta.

## Non eseguito

- **Collaudo di livello C** (A2, H1–H34), compreso il ponte con una risposta vera: da eseguire a cura del committente.
- **Test su macOS e Windows per questo commit:** dipendono dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
