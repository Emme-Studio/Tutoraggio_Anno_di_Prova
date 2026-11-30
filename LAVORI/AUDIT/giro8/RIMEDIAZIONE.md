# Rimediazione del giro 8 di audit

Base congelata: commit `9a46942` (codice di `6c66ce8`, rev13). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 9 (Critici 1, Alti 2, Medi 4, Bassi oggettivi 2). Accettati: 9. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria (tutte tecniche, D-040).

## Arbitrato

- **E2:** superato (99/99 impronte, CRC; funzioni citate presenti nel commit inviato).
- **E10:** ogni rilievo riprodotto dall'autore con un test rosso sul codice di `9a46942` per la ragione attesa
  (`tests/test_giro8.py`, un test dell'interfaccia, test esistenti corretti). G8-07, riprodotto dal revisore in Node.js,
  è riprodotto nel browser vero (Playwright). **G8-08 non verificato personalmente dall'autore** (la lettura del PDF
  dell'USR Lazio richiedeva un'approvazione non disponibile): D-016 ora cita «art. 5 cc. 1-2», corretto in ogni caso
  (i commi di N06/N07, confermati dai revisori), con la nota che il revisore colloca il termine al c. 2.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 9a46942) | Prove di discriminazione |
|---|---|---|---|---|---|
| G8-01 | Critica | Corretto | `documenti.AMBITO_WORD`, unica descrizione di ciò che si legge del Word, usata da `rotte` (Documenti) e da `subagenti.dichiarazione_copertura` (assistente); un Word non è mai «incluso per intero». Collaudo B4 allineato. **Il test protettivo del giro 7 che esigeva «incluso per intero» per un Word fissava il difetto** (quinta volta in questo progetto): riscritto | `test_g8_01_word_mai_incluso_per_intero_per_l_assistente` (DOCX vero con commento), `…_stessa_descrizione_in_documenti_e_assistente`, `test_giro7.py::test_g7_02_word_con_testo_dichiarato_con_il_suo_ambito`; protettivo `…_testo_semplice_resta_per_intero` | G8-01, G8-01-ponte |
| G8-02 | Alta | Corretto | `_RifiutaRedirect` in `servizi._apri` (sempre, anche in locale); un 3xx diventa «redirezione … non seguita» | `test_g8_02_redirect_non_seguito_e_credenziali_non_inoltrate` (due server locali) | G8-02, G8-02-messaggio |
| G8-03 | Alta | Corretto | In `approva` la scadenza si valida per prima (tipo testo o null, poi `dominio._data`); `data_nella_citazione` non solleva mai. Stessa forma: `dominio._data` accettava un numero (20261031 → 31/10/2026). Test generale dei tipi rifatto: id veri di ogni tipo (una proposta nuova per ogni richiesta), campi anche in `modifiche`, e alla fine `valida_integrita` sull'archivio | `test_g8_03_approvazione_rifiuta_date_non_valide` (9), `…_data_nella_citazione_mai_eccezioni` (5), `…_dominio_accetta_solo_date_scritte_come_testo` (3); protettivo `…_approvazione_senza_scadenza_resta_ammessa` | G8-03, G8-03-citazione, G8-03-dominio |
| G8-04 | Media | Corretto | Ogni cella di testo dell'Excel con tipo «s» | `test_g8_04_codici_di_errore_restano_testo` (7 codici, Scadenzario e Punti) | G8-04 |
| G8-05 | Media | Corretto | Regola unica d'ingresso `dominio.controlla_testo` (compito, punto, percorso; a capo e tabulazioni ammessi), quindi anche scambio e ripristino; seconda difesa nelle esportazioni Excel e ICS con messaggio | `test_g8_05_caratteri_di_controllo_rifiutati_all_ingresso` (4), `…_esportazioni_difese_anche_con_dati_gia_presenti`; protettivo `…_a_capo_e_tabulazioni_restano_ammessi` | G8-05-ingresso, G8-05-excel, G8-05-ics |
| G8-06 | Media | Corretto | `prova_discriminazione.main` rifiuta id inesistenti (anche in selezioni miste) e selezioni vuote, codice 2 | `test_g8_06_identificativi_inesistenti_rifiutati` (2); protettivo `…_selezione_valida_eseguita` | G8-06 |
| G8-07 | Media | Corretto | «Copiato» solo se `writeText` o `execCommand("copy")` riescono; altrimenti messaggio rosso e testo selezionato | `test_ui.py::test_g8_07_copia_non_riuscita_dichiarata` | G8-07 |
| G8-08 | Bassa (oggettivo) | Corretto (vedi arbitrato) | D-016: «art. 5 cc. 1-2» | — | — |
| G8-09 | Bassa (oggettivo) | Corretto | Tolta la regola `pre.messaggio-ponte` | — | — |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Date numeriche nel dominio**: `_data` convertiva in testo e accettava «20261031» come data ISO compatta.
2. **Il test generale dei tipi del giro 7 non raggiungeva l'approvazione** (id sbagliato, corpo non annidato) e non
   controllava la proprietà: rifatto come indicato dal revisore. Limite dichiarato: «False → nessuna scadenza» non
   lascia dati non validi, quindi la verifica finale dell'archivio non lo vede; lo sorveglia il test di dominio (la
   prova G8-03-api, tentata, non discriminava ed è stata tolta).
3. **Caratteri di controllo anche nei testi del percorso** (scuola, nomi), non solo nei compiti: stessa regola.

## Numeri

- Suite: 403 test verdi su Linux. Prove di discriminazione: 177 (164 + 13), esito in `LAVORI/DISCRIMINAZIONE.md`.
  Schermate rigenerate.

## Non eseguito

- Verifica personale del comma di art. 5 (G8-08).
- Collaudo di livello C (righe nuove H18–H20, B4 corretta): a carico del committente.
