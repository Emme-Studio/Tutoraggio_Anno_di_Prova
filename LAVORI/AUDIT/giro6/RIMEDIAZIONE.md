# Rimediazione del giro 6 di audit

Base congelata: commit `96190be` (codice di `6c412d8`, rev11). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 9 (Critici 2, Alti 2, Medi 3, Bassi oggettivi 2). Accettati: 9. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria (tutte tecniche, D-038).

## Arbitrato

- **E2:** superato (93/93 impronte; funzioni e righe citate presenti nel commit inviato).
- **E10:** ogni rilievo riprodotto dall'autore con un test scritto prima della correzione, rosso sul codice di
  `96190be` per la ragione attesa (`tests/test_giro6.py`, più due test dell'API e due dell'interfaccia). I test
  dichiarati protettivi sono verdi anche prima e lo dicono nel loro commento.
- G6-06 e G6-09, dichiarati dal revisore da codice/schermata e da analisi statica, confermati: la schermata 16 diceva
  davvero «riuscita» con il file del collega assente; la riga `dominio.imposta_giorni_mese` della fixture non faceva
  nulla.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 96190be) | Prove di discriminazione |
|---|---|---|---|---|---|
| G6-01 | Alta | Corretto | `scambio.scrivi` sotto `Archivio.pubblicazione()`, blocco dedicato (non quello del database): la seconda scrittura costruisce l'istantanea dopo che la prima ha finito | `test_g6_01_pubblicazione_concorrente_ordinata` | G6-01 |
| G6-02 | Critica | Corretto | `config.scrivi_impostazioni` sotto un `RLock` di modulo; file temporaneo con nome unico, rimosso in ogni caso | `test_g6_02_disattivazione_ai_non_annullata`, `test_g6_02_revoca_privacy_non_annullata`; protettivo `test_g6_02_nessun_file_temporaneo_condiviso` | G6-02, G6-02-privacy |
| G6-03 | Critica | Corretto | `dominio.limite_pagine_testo` (regola unica): `valida_integrita` rifiuta righe di testo fuori dalle pagine; `_verifica_una` considera solo quelle pagine (anche nella ricerca «altrove»); la copertura non conta righe inesistenti. Stessa forma (§4.2): voce di checklist «caricato» senza documenti rifiutata nel ripristino | `test_g6_03_ripristino_pagina_fuori_intervallo` (txt, pdf), `test_g6_03_citazione_pagina_inesistente` (txt, pdf), `test_g6_03_copertura_non_supera_le_pagine`, `test_g6_03_checklist_caricata_senza_documenti_rifiutata` | G6-03-integrita, G6-03-citazione, G6-03-altrove, G6-03-copertura, G6-03-checklist |
| G6-04 | Alta | Corretto | `_estrai_docx` riscritta: corpo, tabelle anche annidate, controlli di contenuto, caselle di testo (la copia `mc:Fallback` non si legge), intestazioni e piè di pagina di ogni sezione. Copertura del Word: «testo estratto da corpo, tabelle, caselle di testo, intestazioni e piè di pagina (…; note e commenti esclusi)» | `test_g6_04_word_intestazioni_tabelle_nidificate`, `test_api.py::test_copertura_testo_pdf_e_word`; protettivo `test_g6_04_word_celle_del_giro5_restano` | G6-04-annidate, G6-04-intestazioni, G6-04-caselle, G6-04-riserva, G6-04-copertura |
| G6-05 | Media | Corretto | Riga TOTALE del foglio Ore con esito in parole (`_esito_ore`: «sotto la soglia» / «soglia raggiunta») | `test_g6_05_esito_totale_ore_xlsx` (0; 49,5; 50; 51) | G6-05 |
| G6-06 | Media | Corretto | `esitoSincronizzazione()` in `app.js` per il dettaglio della Condivisione (in attesa / parziale con il numero dei sospesi / completata / NON riuscita); il registro della rotta conserva `sospesi`. Schermata 16 rigenerata | `test_ui.py::test_g6_06_dettaglio_sincronizzazione_senza_file_del_collega`; asserzione aggiunta a `test_g5_07_messaggio_sincronizzazione_parziale` | G6-06-assente, G6-06-parziale |
| G6-07 | Media | Corretto | `carica_da_bytes` conserva il nome originale (senza cartelle; rifiuta caratteri di controllo e nomi oltre 255 caratteri) e lo passa a `carica_documento(nome_originale=…)`; il file interno resta sanificato. Asserzione permissiva di `test_documenti.py` resa esatta | `test_g6_07_nome_originale_conservato`, `test_g6_07_nome_non_valido_rifiutato` | G6-07, G6-07-nome |
| G6-08 | Bassa (oggettivo) | Corretto | C4 del collaudo: natura «inserita a mano»; la natura «documento» si prova nelle righe G | — (documento) | — |
| G6-09 | Bassa (oggettivo) | Corretto | Fixture `pieno`: docstring vera, riga inerte tolta; giorni di servizio nel backup provati da `test_g6_09_backup_con_giorni_di_servizio` (protettivo) | `test_g6_09_backup_con_giorni_di_servizio` | — |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Relazione checklist-documenti nel ripristino** (stessa classe di G6-03): una voce «caricato» senza documenti,
   che `imposta_checklist` rifiuta, era accettata. Corretta e provata.
2. **Un test che fissava il difetto** (quarta volta in questo progetto): `test_ui.py::test_primo_avvio` esigeva il
   nome sanificato «decreto_nomina.txt» per un file chiamato «decreto nomina.txt». Ora esige il nome vero.
3. **Messaggio di verifica della citazione**: con la nuova regola delle pagine si perdeva l'indicazione utile «testo
   presente nel testo unico del documento» per una citazione a pagina 2 di un Word (`test_g3_09…` rosso). Ripristinata:
   se la pagina citata non esiste si cerca comunque nelle pagine vere; se il testo non c'è, la nota dice «il documento
   non ha una pagina N».
4. **Testo ripetuto nella schermata rigenerata**: «in attesa del file del collega (nulla da applicare)» seguito dal
   messaggio «… nulla da applicare.»; tolta la parentesi.

## Numeri

- Suite: 301 test verdi su Linux (278 + 23). Prove di discriminazione: 142/142 (124 + 18).
- Le 18 nuove prove: 18/18 discriminano al primo tentativo.

## Non eseguito

- Una prova di discriminazione per il nome unico del file temporaneo delle impostazioni: con il blocco, due scritture
  non si sovrappongono più, quindi il nome unico non è osservabile da un test; resta come difesa in profondità, il
  test protettivo controlla solo che non resti alcun file temporaneo.
- Collaudo di livello C (righe nuove H12–H14, C4 corretta): a carico del committente.
