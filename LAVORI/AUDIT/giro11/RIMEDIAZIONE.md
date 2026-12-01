# Rimediazione del giro 11 di audit

Base congelata: commit `e83585a` (codice di `c683050`, rev16). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 5 (Critici 0, Alti 2, Medi 2, Bassi oggettivi 1). Accettati: 5. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria per la correzione (tecniche, D-043). Resta da sottoporre al committente
la scelta su Gemini (giro 10).

## Arbitrato

- **E2:** superato (110/110 nomi e impronte, SHA-256 e CRC).
- **E10:** ogni rilievo riprodotto dall'autore con un test rosso sul codice del commit esaminato:
  `tests/test_giro11.py` eseguito prima di ogni correzione (10 falliti, 4 passati: il test di composizione e i
  protettivi), in `ROSSO_SU_2d5fbbd.txt`. Due test aggiunti dopo, cercando la stessa forma, visti rossi rimettendo il
  solo file di produzione di c683050 (`esporta.py`, `proposte.py`) e poi ripristinandolo con verifica sha256.
  G11-02: l'errore dell'interfaccia è dedotto dal codice (`x.nota` su un elemento null), non osservato nel browser.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 2d5fbbd) | Prove di discriminazione |
|---|---|---|---|---|---|
| G11-01 | Alta | Corretto | `proposte.MODIFICABILI` (campi dell'editor per tipo): ogni altro campo delle modifiche si rifiuta; il contenuto unito si valida per tipo prima di creare il compito o il punto, nella stessa transazione | `test_g11_01_approvazione_con_campi_non_modificabili` (6 forme, archivio invariato e chiusura); composizione `test_g11_01_chiusura_dopo_ogni_operazione_ammessa` (importazioni dai tre subagenti, approvazioni con e senza modifiche, rifiuto, coordinatore: valida e ripristinabile identica dopo ogni fase) | G11-01 (la regola per tipo copre i campi estranei: la prova discrimina sul campo «risposta», ammesso nel tipo ma non modificabile) |
| G11-02 | Alta | Corretto | `valida_struttura_proposta(contenuto, citazione, tipo, esito)`: campi ammessi per tipo (`CAMPI_PROPOSTA`), testi o vuoti, piano di `{compito_id (UUID4), nota (testo)}`, «trovata» con citazione; usata da `crea` (una sola chiamata con il tipo, prima della verifica della citazione), da `approva` e dal ripristino | `test_g11_02_ripristino_rifiuta_proposte_che_l_interfaccia_non_sa_mostrare` (17 forme), `…_crea_rifiuta_campi_non_previsti`; protettivo `…_backup_delle_proposte_valido_si_ripristina` | G11-02-tipo, G11-02-piano, G11-02-trovata, G11-02-testi, G11-02-ripristino, G11-02-crea |
| G11-03 | Media | Corretto | ICS: date con `isoformat()` (otto cifre sempre); per `date.max` nessun DTEND (RFC 5545 §3.6.1, verificata dal revisore; l'autore non ha riaperto la RFC) | `test_g11_03_calendario_con_scadenza_al_31_12_9999`, `…_anni_sotto_il_mille_a_otto_cifre`; protettivo `…_eventi_ordinari_con_dtend` | G11-03, G11-03-cifre |
| G11-04 | Media | Corretto | Elementi del piano proiettati su `compito_id` e `nota` | `test_g11_04_campi_estranei_del_piano_non_salvati`, `…_risposta_documentale_senza_campi_estranei` (protettivo: già corretto al giro 10) | G11-04 |
| G11-05 | Bassa (oggettivo) | Corretto | `presente` calcolato da `leggi_chiave` | `test_g11_05_chiave_per_servizio_senza_chiave_non_dichiarata_presente` | G11-05 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Anni sotto il 1000 nel calendario**: `strftime('%Y')` su Linux non completa a quattro cifre («0001-01-01» →
   «10101»), data ICS non valida.
2. **`crea` salvava contenuti con campi non previsti**: otto test esistenti di `tests/test_ai.py` passavano a `crea`
   l'elemento grezzo della risposta del modello (con la citazione dentro il contenuto), forma che il programma non
   scrive mai (`proposte_da_uscita` la separa): i test consolidavano una forma non producibile. Aggiunto
   `_contenuto_ai` e corrette le chiamate.

## Non adottato

- Test generativi con Hypothesis (proposta del revisore): richiederebbero una dipendenza nuova; le matrici esplicite
  e il test di composizione coprono le forme note. Possibile evoluzione, da decidere.
- Una prova di discriminazione propria per la validazione per tipo dentro `approva`: ogni campo modificabile è già
  validato dalla creazione del compito o del punto, quindi togliere quella sola chiamata non cambia l'esito di
  nessun caso; resta come difesa in profondità.

## Numeri

- Suite: 555 test verdi su Linux (539 + 16 casi in `tests/test_giro11.py`).
- Prove di discriminazione: 240 (229 + 11), esito in `LAVORI/DISCRIMINAZIONE.md`. Quattro prove dei giri 8 e 10
  riposizionate perché le difese nuove le coprivano (G8-03 ora toglie insieme la regola per tipo dell'approvazione e
  quella della data; G10-03-campi accetta come rosso anche il rifiuto per tipo; G10-02-crea e G10-02-ripristino sulle
  righe nuove), ciascuna con una nota.

## Non eseguito

- Osservazione nel browser dell'errore G11-02 sul codice vecchio (dedotto dal codice).
- Collaudo di livello C: a carico del committente.
