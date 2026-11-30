# Rimediazione del giro 9 di audit

Base congelata: commit `dec1457` (codice di `2c57023`, rev14). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 10 (Critici 0, Alti 3, Medi 5, Bassi oggettivi 2). Accettati: 10. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria (tutte tecniche, D-041).

## Arbitrato

- **E2:** superato (102/102 impronte; funzioni e righe citate presenti nel commit inviato con il contenuto descritto).
- **E10:** ogni rilievo di codice riprodotto dall'autore con un test rosso sul codice di `dec1457`, per la ragione
  attesa: `tests/test_giro9.py` eseguito prima di ogni correzione, 26 falliti e 8 protettivi passati
  (`ROSSO_SU_dec1457.txt`; il commit `55e2169` aggiunge solo il pacchetto di audit, il codice è quello di `dec1457`).
  G9-07 verificato calcolando le scadenze del modello. **G9-10: la fonte «art. 14 c. 6» è quella già registrata nel
  modello nazionale per N24; il testo del decreto non è stato riletto dall'autore in questo giro.**

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su dec1457) | Prove di discriminazione |
|---|---|---|---|---|---|
| G9-01 | Alta | Corretto | `dominio.valida_flag` (0, 1 o booleano JSON; "false", 2, 1.0, liste si rifiutano) in `modifica_compito`, nello scambio (compito, attività, giorni) e nel controllo d'integrità (compito). Stessa forma (§4.2): `codice_modello` e `ordine` dei compiti ricevuti dallo scambio si validano (`valida_codice_modello`, `valida_ordine`: prima una lista dava un errore imprevisto e 1.5 diventava 1) anche nel ripristino | `test_g9_01_modifica_compito_flag_non_valido` (6), matrice API, `test_g9_01_03_05_06_matrice_scambio`, `test_g9_matrice_ripristino`; protettivo `…_flag_validi` | G9-01-dominio, G9-01-regola, G9-01-api, G9-01-scambio-compito, G9-01-scambio-attivita, G9-01-scambio-giorni, G9-01-ripristino, G9-01-codice-ordine-scambio, G9-01-codice-ordine-ripristino |
| G9-02 | Alta | Corretto | `dominio.valida_testo` (testo o assente; tipo, caratteri, spazi ai bordi; eventualmente obbligatorio), regola unica per profilo, percorso (testi e motivazione), compito, attività, punto aperto, checklist. Nel dominio non resta nessun `(x or "").strip()` su un valore ricevuto (lo verifica un test). Matrice API con corpo valido e un solo campo mutato: 400 con messaggio e archivio invariato (confronto canonico): 446 casi da 16 corpi di base su 9 rotte; un test protettivo controlla che ogni corpo di base sia accettato | `test_g9_02_matrice_api_corpo_valido_un_campo_mutato`, `test_g9_02_regole_uniche_dichiarate`; protettivo `test_g9_02_i_corpi_di_base_sono_validi` | G9-02-tipo, G9-02-profilo |
| G9-03 | Media | Corretto | Descrizione delle attività e nota della checklist passano da `valida_testo` (API e scambio); nel ripristino il controllo d'integrità accetta solo testi canonici (`testo_canonico`) per profilo, motivazione della deroga, cartella di scambio, testi dei compiti (anche spazi ai bordi), attività, checklist, nome dei documenti | matrice API, matrice scambio, matrice ripristino | G9-03-controllo, G9-03-attivita-api, G9-03-checklist-api, G9-03-attivita-scambio, G9-03-attivita-ripristino, G9-03-checklist-ripristino, G9-03-profilo-ripristino, G9-03-motivazione-ripristino |
| G9-04 | Alta | Corretto | `dominio.valida_file_interno`: il file è sempre «documenti/<id del documento>_<nome>» (unico per costruzione, quindi senza indice UNIQUE né modifica dello schema: scelta in D-041), controllato nel ripristino; l'eliminazione verifica forma e unicità prima di spostare il file e non sovrascrive mai un file in quarantena. Stessa forma (§4.2): un nome come «verbale..finale.txt» produceva un file interno con «..» e il caricamento falliva sul vincolo dello schema | `test_g9_04_ripristino_rifiuta_file_interno_condiviso`, `…_di_altro_documento` (3), `…_eliminazione_non_tocca_il_file_di_un_altro_documento`, `…_nome_con_punti_consecutivi_si_carica` | G9-04-ripristino, G9-04-regola, G9-04-elimina (le due difese dell'eliminazione si coprono: tolte insieme), G9-04-punti |
| G9-05 | Media | Corretto | `_data`: formato esatto `[0-9]{4}-[0-9]{2}-[0-9]{2}` prima di `date.fromisoformat` | `test_g9_05_data_solo_aaaa_mm_gg` (5), matrici API e scambio; protettivo `…_data_valida_resta_ammessa` | G9-05, G9-05-api |
| G9-06 | Media | Corretto | `RE_CONTROLLO` comprende surrogati isolati, U+FFFE, U+FFFF; messaggio aggiornato («caratteri non ammessi (invisibili o di controllo)», anche nelle esportazioni). I surrogati isolati davano inoltre un **errore imprevisto** (SQLite non li sa codificare: 500 su ogni rotta di testo) e, in un file di scambio alterato, un errore di codifica nel calcolo dell'impronta: l'impronta si calcola con `surrogatepass` (identica per ogni testo valido) e il testo si rifiuta con la regola dei testi. Il nome originale di un documento segue la stessa regola (`nome_file_valido`, una per caricamento e ripristino) | `test_g9_06_non_caratteri_e_surrogati_rifiutati` (4), matrici; protettivi `…_testo_normale_e_emoji_ammessi`, `…_esportazione_dopo_ogni_testo_ammesso` | G9-06, G9-06-hash, G9-06-nome-file |
| G9-07 | Media | Corretto | Collaudo C1: N06 e N07 al 31/10/2026 «stimata», N24 al 31/08/2027 «norma», gli altri 21 senza data (presa di servizio 01/09/2026); H15: per il Word la frase effettiva del ponte («testo unico …; testo letto da corpo, tabelle, …; note e commenti esclusi») | `test_g9_07_collaudo_c1_e_h15` | — |
| G9-08 | Media | Corretto | Etichetta «Google Gemini (piano gratuito disponibile; limiti e costi li decide Google)»; guida utente: il piano gratuito ha limiti e condizioni decisi da Google, oltre si paga al fornitore | `test_g9_08_gemini_senza_promessa_di_gratuita` | G9-08 |
| G9-09 | Bassa (oggettivo) | Corretto | Tolta `INIZI_FORMULA` | `test_g9_09_nessuna_costante_inutilizzata_in_esporta` | — |
| G9-10 | Bassa (oggettivo) | Corretto (vedi arbitrato) | CONTRATTO_DATI e docstring del dominio: «termine previsto dall'art. 14, comma 6, del DM 226/2022; natura «norma»» | `test_g9_10_termine_dell_art_14_non_di_norma` | — |

Indicazione del revisore sul test «per proprietà»: affiancato (non sostituito) dalle tre matrici Entità × Campo ×
Canale × Tipo non valido. Il test del giro 7/8 resta perché copre tutte le rotte con tutti i campi letti (anche quelli
non elencati nelle matrici); le matrici verificano la proprietà (400 e archivio invariato) dove il vecchio test
verificava solo l'assenza del 500.

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Surrogati isolati**: non accettati in silenzio come U+FFFE, ma causa di un errore imprevisto (500) su ogni rotta
   che scrive un testo e nella lettura di un file di scambio alterato.
2. **Codice del modello e ordine dei compiti dallo scambio**: `int(r.get("ordine") or 0)` troncava 1.5 e dava un
   errore imprevisto con "x"; un codice del modello di tipo lista dava un errore imprevisto nel calcolo della
   scadenza.
3. **Nome dei documenti con «..»**: caricamento impossibile (vincolo dello schema).
4. **Spazi ai bordi nei testi persistenti**: il ripristino accettava testi che il programma non scrive mai così
   (titolo « x »); ora li rifiuta come valori non canonici.
5. **Quarantena**: uno spostamento verso un nome già presente avrebbe sovrascritto il file precedente; ora il nome si
   rende unico.

## Test esistenti modificati

- `test_giro8.py` (5 punti) e `test_giro7.py` (1 punto): cambiato solo il testo atteso del messaggio, perché G9-06
  chiedeva di aggiornarlo («caratteri non ammessi» invece di «caratteri di controllo»; «Il campo «domanda» deve essere
  un testo» dalla regola unica). La proprietà verificata è la stessa.
- `strumenti/prove_discriminazione.json`: 8 prove dei giri precedenti riposizionate sulle righe nuove (il codice del
  loro criterio è passato alle regole uniche), ciascuna con una nota; G8-03-dominio e G6-07-nome perturbano ora la
  regola condivisa, perché le difese ora si coprono a vicenda.

## Numeri

- Suite: 437 test verdi su Linux (403 + 34 nuovi). Le tre matrici contano come tre test ma eseguono 446 casi (API),
  115 (scambio) e 35 (ripristino; 32 eseguiti, i 3 con testo vuoto ammesso sono saltati).
- Prove di discriminazione: 206 (177 + 29 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.
- CI e collaudo di livello C: vedi `docs/STATO.md`.

## Non eseguito

- Rilettura personale del testo dell'art. 14 c. 6 e dell'art. 5 del DM 226/2022 (G9-10, G8-08).
- Collaudo di livello C (righe C1 e H15 corrette): a carico del committente.
