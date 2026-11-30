# Rimediazione del giro 7 di audit

Base congelata: commit `beec6d5` (codice di `5e2ef0b`, rev12). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 5 (Critici 2, Alti 1, Medi 2). Accettati: 5. Scartati: 0. Rimandati: 0.
Osservazione non contata dal revisore (fonti del modello non fissate da un test): accolta.
Decisioni del committente: nessuna necessaria (tutte tecniche, D-039).

## Arbitrato

- **E2:** superato (96/96 impronte; funzioni citate presenti nel commit inviato).
- **E10:** ogni rilievo riprodotto dall'autore con un test rosso sul codice di `beec6d5` per la ragione attesa
  (`tests/test_giro7.py`, più test dell'API e dell'interfaccia). G7-03, la cui propagazione al registro era dichiarata
  da lettura del codice, è riprodotto fino al registro (`test_api.py::test_g7_03_chiave_mai_nel_registro…`).

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su beec6d5) | Prove di discriminazione |
|---|---|---|---|---|---|
| G7-01 | Critica | Corretto | `_probante`: almeno 10 caratteri di cui 5 lettere o cifre, controllato sia sulla citazione normalizzata sia su quella senza trattini | `test_g7_01_citazione_vuota_dopo_normalizzazione` (4), `…_senza_lettere_ne_cifre`, `…_lunghezza_controllata_anche_senza_trattini`, `…_fino_al_compito_approvato`; protettivo `…_citazioni_vere_restano_trovate` | G7-01, G7-01-compito, G7-01-lettere, G7-01-dopo |
| G7-02 | Critica | Corretto | `subagenti._testo_documento` usa `dominio.limite_pagine_testo`; solo pagine con testo sono «incluse»; `pagine_senza_testo` e `testo_disponibile`; `dichiarazione_copertura` dice «nessun testo disponibile … NON è stato fornito»; «troncato» solo per il limite di caratteri; la copertura restituita porta la frase (`dichiarazione`) che l'interfaccia mostra. Stessa forma: la copertura dei documenti diceva «formato senza estrazione» per un PDF illeggibile | `test_g7_02_pdf_illeggibile_non_dichiarato_incluso`, `…_documenti_senza_testo` (Word vuoto, PDF scansionato, immagine), `…_pagina_senza_testo_non_contata_come_inclusa`, `test_api.py::test_copertura_testo_pdf_e_word`, `test_ui.py::test_assistente_ponte_fino_all_approvazione`; protettivo `…_word_intero_resta_dichiarato_intero` | G7-02-assente, G7-02-senza-testo, G7-02-incluse, G7-02-ui, G7-02-file-illeggibile |
| G7-03 | Alta | Corretto | `servizi.chiave_ammessa` (ASCII stampabile, senza spazi) al salvataggio (`chiavi.imposta_chiave`) e prima dell'invio; `ValueError`/`UnicodeError` della libreria HTTP → messaggio senza valori; gestore degli errori imprevisti: nel registro e nel log tipo, rotta e punti del codice (file, riga, funzione), mai il testo dell'eccezione né le righe di codice | `test_g7_03_chiave_con_caratteri_non_ammessi_rifiutata` (5), `…_chiave_gia_salvata_non_passa_nell_errore`, `…_intestazione_non_valida_dalla_libreria`, `test_api.py::test_g7_03_chiave_mai_nel_registro_ne_nella_risposta` | G7-03-chiave, G7-03-salvata, G7-03-libreria, G7-03-registro |
| G7-04 | Media | Corretto | `_controlla_cella`: un testo oltre 32 767 caratteri ferma l'esportazione con foglio, riga e colonna (Scadenzario e Punti aperti), prima di scrivere il file | `test_g7_04_testo_oltre_il_limite_di_excel` (titolo, note, punto); protettivo `…_testo_al_limite_esportato_intero` | G7-04, G7-04-punti |
| G7-05 | Media | Corretto | Controllo del tipo del nome del subagente in `valida_piano`, `ponte._sub`, `valida_uscita`. Stessa forma, trovata provando **tutti** gli ingressi dell'API con tipi inattesi: tipo della checklist, testi, fase e tipo di documento del compito, anno scolastico, cartella di scambio, campi dei punti aperti (regola unica `valida_punto` usata anche da scambio e ripristino) | `test_g7_05_tipo_subagente_non_valido_nel_piano` (6), `…_nel_ponte` (4), `…_testi_del_compito_devono_essere_testo` (20), `…_tipo_di_documento_non_hashable` (3), `…_punto_dallo_scambio_con_tipi_inattesi`, `test_api.py::test_g7_05_tipi_json_inattesi_mai_errore_imprevisto` | G7-05-piano, G7-05-ponte, G7-05-testi, G7-05-checklist, G7-05-punto, G7-05-api |
| (oss.) | — | Accolta | Le 24 fonti del modello fissate in una tabella del test, scritta fuori dal modello | `test_fonti_del_modello_fissate` | G7-fonti |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Tipi JSON inattesi in tutta l'API.** Un test nuovo invia a ogni rotta che riceve dati, per ognuno dei campi che il
   programma legge (75), liste, oggetti, null, booleani e numeri: sul commit `beec6d5` sette ingressi davano un errore
   imprevisto (500) oltre a quello del rilievo. Ora nessuno.
2. **Punti aperti dallo scambio con tipi inattesi**: una domanda `true` era inserita come intero senza che la barriera
   se ne accorgesse. Regola unica `valida_punto` per interfaccia, scambio e ripristino.
3. **Copertura «formato senza estrazione» per un PDF illeggibile** (stessa famiglia di G7-02): ora «nessun testo
   estratto (file illeggibile, protetto o senza testo)».
4. **Un test che fissava un comportamento ora vietato**: `test_errore_imprevisto_senza_stack` esigeva il testo
   dell'eccezione nel registro. Aggiornato con la decisione D-039 (c), dichiarata come scelta consapevole.
5. **Righe di codice nel registro**: anche la riga sorgente di un frame può contenere un valore letterale; il registro
   ora riporta solo file, riga e funzione.
6. **Codice morto**: tolta la funzione `pagineSu` di `app.js`, non più usata.
7. **Due difese che si coprono**: le prime prove G7-01 non discriminavano (la regola «lettere o cifre» copriva quella
   «dopo i trattini» e viceversa); aggiunto un test che separa le due e una prova che toglie l'intera regola.

## Numeri

- Suite: 363 test verdi su Linux (molti parametrizzati). Prove di discriminazione: 164 (142 + 22), esito in
  `LAVORI/DISCRIMINAZIONE.md`. Schermate rigenerate.

## Non eseguito

- Collaudo di livello C (righe nuove H15–H17): a carico del committente.
