# Rimediazione del giro 69 di audit

**Base congelata:** commit `7d79d8c`, cioè il codice di `4e774c3` (rev75) più le evidenze CI.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 3 (0 Alti, 2 Medi, 1 Basso; tutti oggettivi). Accettati 3, scartati 0, rimandati 0.

**Decisione del committente:** 4 dicembre, 14:16, opzione A: correggere i tre rilievi e fare un giro 70 di conferma.

## Arbitrato

- **E1 ed E2:** vedi `RISPOSTA_CHATGPT_SINTESI.md` (citazioni verificate; due rilievi su tre riprodotti dal
  revisore eseguendo le funzioni del programma).
- **E10:** test sul commit congelato (`ROSSO_SU_7d79d8c.txt`): 7 test. 6 falliti, 1 protettivo verde.
  - **Per il comportamento:** voce con spazio «utilizzabile»; `FileExistsError` grezzo; avviso privacy di Ollama
    come «servizio esterno su internet»; «tornerà attiva» detto anche di una voce inutilizzabile.
  - **Per la forma del contratto:** due test falliscono per il campo nuovo `salvata_utilizzabile`, che sul commit
    congelato non c'era. Uno dei due, `…_chiave_valida_resta_utilizzabile`, l'avevo scritto come protettivo, ma su
    7d79d8c fallisce per questo stesso motivo.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 7d79d8c) | Prove di discriminazione |
|---|---|---|---|---|---|
| G69-01 | Media | Corretto | `stato_chiave`: «utilizzabile» usa lo stesso controllo dei servizi (`chiave_ammessa`); nuovo campo `salvata_utilizzabile` (anche nell'API). Interfaccia: con una chiave di sessione, «tornerà attiva» solo se la voce salvata è utilizzabile; altrimenti si dice che il programma non riesce a usarla e di eliminarla | `test_giro69.py::test_g69_01_chiave_con_caratteri_non_ammessi_non_e_utilizzabile`; `…_api_dice_se_la_voce_salvata_e_utilizzabile`; `…_chiave_valida_resta_utilizzabile`; `test_ui.py::test_g69_01_sessione_con_voce_salvata_inutilizzabile_non_tornera` | G69-01, G69-01-api, G69-01-interfaccia |
| G69-02 | Media | Corretto | `config.cartella_dati`: un errore nel creare la cartella dei dati o «documenti» diventa `ErroreDominio` (503) che spiega. Vale per impostazioni, archivio e documenti, e all'avvio arriva come «Errore di avvio: …» | `…_cartella_documenti_sostituita_da_un_file_e_errore_che_spiega`; protettivo `…_cartella_regolare_invariata` | G69-02 |
| G69-03 | Bassa | Corretto | Avviso privacy: per Ollama si dice che l'elaborazione avviene sul computer, salvo i modelli «cloud», che inviano i dati ai server di Ollama; l'avviso resta obbligatorio | `test_ui.py::test_g69_03_avviso_privacy_di_ollama_distingue_locale_e_cloud` | G69-03 |

## Test esistenti modificati

- `test_giro61.py` (3 confronti) e `test_giro68.py` (1 confronto) confrontavano l'intero risultato di `stato_chiave`:
  ora includono anche `salvata_utilizzabile`, con i valori attesi per ciascun caso.

## Cercando la stessa forma (§4.2)

- **Altri punti che dicono «chiave utilizzabile»:** `leggi_chiave` restituisce la voce così com'è e il controllo
  avviene in `servizi._post`, con un messaggio che chiede di reinserirla (G7-03). Ora l'interfaccia e quel controllo
  dicono la stessa cosa.
- **Altre preparazioni di cartelle:** `cartella_dati` è il punto da cui passano archivio, impostazioni, documenti,
  registro e file del blocco d'avvio. La cartella di scambio ha la sua gestione degli errori (`scambio`).
- **Errore mio trovato durante le prove, corretto prima del commit:** `cartella_dati` ora solleva `ErroreDominio`
  invece di `OSError`. `avvio.scrivi_registro`, `leggi_blocco` e `rimuovi_blocco` intercettavano solo `OSError`:
  con la cartella rotta il registro avrebbe sollevato proprio mentre `principale` mostra l'errore d'avvio, e il
  messaggio non sarebbe uscito. Ho fermato le prove complete già partite, ripristinato i file dalla copia verificata
  (`sha256sum -c` coincidente) e corretto le tre funzioni. Ho aggiunto due test
  (`test_g69_02_registro_con_cartella_rotta_non_solleva`, `test_g69_02_avvio_con_cartella_rotta_mostra_il_motivo`)
  e due prove (G69-02-registro, G69-02-avvio), poi ho rifatto le prove complete da capo. Sul commit congelato il
  primo test passa, perché lì la cartella rotta dava `OSError`, che il registro intercettava. Il secondo fallisce:
  il messaggio d'avvio riportava l'errore grezzo `[Errno 17]` senza spiegare.

## Prove di discriminazione

- Nuove: 7. Riposizionate: 3 (G61-02-sessione, vedi sotto; G60-02-api, per la riga di `stato_chiave` allungata; G58-03-ritorno, per l'`except`
  del registro cambiato).
- Totale: 662 prove (655 + 7).
- **Nell'esecuzione completa G61-02-sessione non ha discriminato:** la sua ancora, dopo la correzione di G69-01,
  coincideva con il ramo nuovo (voce inutilizzabile) invece che con quello di «tornerà attiva». L'unicità
  dell'ancora era rispettata, quindi il controllo non l'ha segnalato. Riposizionata e rieseguita da sola: discrimina.
  Lezione: quando una modifica duplica una riga quasi uguale, un'ancora unica può spostarsi sul ramo sbagliato senza
  errori; solo l'esecuzione della prova lo rivela. Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- I portachiavi reali non sono eseguiti qui.
- Il testo su Ollama riprende la distinzione fra locale e cloud della guida. La pagina di Ollama citata dal revisore
  non l'ho aperta io.

## Non eseguito

- **Collaudo di livello C**, a cura del committente.
