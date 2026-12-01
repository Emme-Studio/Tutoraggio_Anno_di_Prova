# Rimediazione del giro 21 di audit

Base congelata: commit `493a1d5` (codice di `3c9cc53`, rev26). Revisore: ChatGPT (sforzo Alto). Quarto e ultimo dei 4
giri autorizzati da D-050.
Rilievi ricevuti: 4 (Critici 1, Medi 3). Accettati: 4. Scartati: 0. Rimandati: 0.
Decisioni del committente: D-050 («dopo 4 giri di audit, se non si arriva a convergenza, passa a 1»). Il giro 21 non
converge (un Critico residuo), quindi si applica l'alternativa 1: **D-054**. Restano aperte, del committente: Gemini e
la firma degli eseguibili.

## Arbitrato

- **E2:** superato (150/150 file; SHA-256, dimensione e CRC dell'archivio).
- **E10:** tutti e quattro i rilievi riprodotti con test rossi sul codice di 3c9cc53 (`ROSSO_SU_a3d11e8.txt`: 25 falliti
  e 3 passati, più 2 falliti in un'aggiunta successiva allo stesso file).
- **Limite di D-050:** il revisore osserva che il limite di quattro giri è amministrativo e che il Critico resta
  riprodotto. È corretto, e D-054 non lo nasconde: il Critico G21-01 viene corretto *e* la natura «documento» esce
  dall'uscita dell'assistente, così che un eventuale difetto residuo della stessa classe non possa più produrre una
  data dichiarata «letta nel documento».
- **Responsabilità:** G21-01 è un errore della correzione del giro 20 dell'autore (segni scelti fra caratteri che un
  documento può contenere, senza neutralizzarli in ingresso). G21-02 e G21-03 sono difetti originari dei giri 10 e 6.
  G21-04 è originario del giro 2.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su a3d11e8) | Prove di discriminazione |
|---|---|---|---|---|---|
| G21-01 | Critica | Corretto | `documenti._NEUTRALIZZA`: ogni U+FFF9/FFFA/FFFB presente nel documento diventa un segnaposto, nel Word (w:t), nei file di testo e nelle pagine PDF; i segni del programma non sono più falsificabili dal contenuto | `test_g21_01_segno_di_fine_nel_documento_non_chiude_il_segmento`, `test_g21_01_segni_del_documento_neutralizzati` (8: 4 segni × docx/txt) | G21-01, G21-01-docx, G21-01-txt |
| G21-02 | Media | Corretto | Colonna `documento.avvisi` (schema 3, migrazione 2→3), scritta al caricamento e riletta da `leggi_documento`; nel backup (`tutorprova.backup/2` ancora ripristinabile); integrità con JSON canonico in `dominio.avvisi_validi`; l'interfaccia mostra gli avvisi del caricamento | `test_g21_02_avvisi_conservati_con_il_documento`, `…_avvisi_nel_backup`, `…_backup_di_schema_2_ripristinabile`, `…_migrazione_da_schema_2`, `…_integrita_degli_avvisi` (parametrizzato) | G21-02, -integrita, -canonico, -migrazione |
| G21-03 | Media | Corretto | `documenti.testo_leggibile` (almeno un carattere alfanumerico) per la copertura e per `subagenti._testo_documento`: un testo di soli segni non è testo disponibile | `test_g21_03_solo_segni_non_e_testo`, `…_regola_del_testo_leggibile` (parametrizzato) | G21-03 |
| G21-04 | Media | Corretto | `proposte.data_nella_citazione`: l'anno numerico si accetta solo a quattro cifre | `test_g21_04_anno_a_due_cifre_ambiguo` (parametrizzato) | G21-04 |
| D-054 | — | Applicata | `proposte.approva`: la data proposta dall'assistente si registra sempre con natura «utente»; il flag `conferma_data_documentale` è ignorato; la citazione resta nella fonte come riferimento; interfaccia e guida aggiornate | `test_d054_data_proposta_sempre_inserita_da_te` | D-054 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Tutti e tre i segni di segmento più il segnaposto**, non solo U+FFFB del revisore; e **tutti i formati di
   ingresso** (Word, testo, PDF), non solo il Word.
2. **Avvisi persi anche nel backup e nel ripristino**, oltre che nella rilettura segnalata dal revisore.
3. **JSON degli avvisi non canonico** (spazi, escape): l'integrità del backup lo rifiuta, come per le altre colonne
   JSON.

## Test esistenti modificati

- `tests/test_ai.py::test_contrassegno` e `::test_g2_06_senza_conferma_la_data_e_dell_utente`: esigevano natura
  «documento» con conferma; D-054 la toglie. Ora esigono «utente», con la citazione ancora nella fonte.
- `tests/test_ai.py::test_data_nella_citazione`: la forma «31-10-26» (anno a due cifre) non vale più (G21-04); usa
  «31-10-2026».
- `tests/test_ui.py::test_assistente_ponte_fino_all_approvazione`: la casella di conferma non esiste più; il test
  verifica la frase che la sostituisce e la natura «utente».
- `tests/test_dominio.py::test_migrazione_da_schema_1`: la catena delle migrazioni arriva ora allo schema 3; verifica
  anche gli avvisi vuoti dei documenti esistenti.

## Prove di discriminazione ritirate o riposizionate

- **Ritirata G2-06** (perturbava la condizione `and conferma_data` in `proposte.approva`, test
  `tests/test_ai.py::test_g2_06_senza_conferma_la_data_e_dell_utente`): con D-054 la proprietà sorvegliata — senza
  conferma la data non è «documento» — vale per costruzione, perché la natura «documento» non si assegna più; la riga
  perturbata non esiste. La proprietà più forte che la sostituisce è sorvegliata dalla prova D-054.
- Riposizionate (la riga perturbata è cambiata): R02 (sulla riga del contrassegno `if p["verifica_citazione"] ==
  "trovata" and invariata and not citata:`), G6-03-copertura e G7-02-incluse (su `testo_leggibile`).

## Numeri

- Suite: 1078 test verdi su Linux (1048 + 30 in `tests/test_giro21.py`).
- Prove di discriminazione: 343 (334 − 1 ritirata + 10 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati (invariati)

- La fedeltà del PDF dipende da pypdf; l'impaginazione delle intestazioni attive non è calcolata; gli stili di tabella
  non sono considerati. Con D-054 questi limiti non possono più produrre una data «letta nel documento»: al più una
  citazione mostrata come riferimento, che l'utente controlla sull'originale.

## Non eseguito

- Collaudo di livello C: a carico del committente.
