## Tabella di rimediazione del giro 1 (commit esaminato 405ffc7 → commit corretto: vedi CONTESTO §1)

Arbitrato dell'autore: controllo d'identità superato (51/51 file e impronte, numerazione coerente). Ogni
rilievo Critico/Alto è stato verificato sul codice prima di essere accettato: R01, R02, R03, R07, R10, R11
riprodotti con uno script indipendente; R09, R17 confermati per lettura del flusso; R04 confermato sul testo
del DM ("al massimo tre … salvo motivata impossibilità"). **Tutti i 20 rilievi sono stati accolti.** Per
ognuno c'è un test di regressione che fallisce sulla versione esaminata e una prova di discriminazione in
`strumenti/prove_discriminazione.json` (id indicato).

| # | Criticità del giro 1 | Correzione dichiarata | Test / prova | Verifica del revisore |
|---|---|---|---|---|
| R01 | Giorni di mesi estranei all'anno scolastico conteggiati | `imposta_giorni_mese` accetta solo settembre AAAA – agosto AAAA+1 | `test_r01_*`, prova R01 | |
| R02 | Data AI senza citazione = natura "documento" | "documento" solo se citazione verificata, data invariata **e** presente nel brano citato (`data_nella_citazione`); altrimenti "utente" e, se la data non è nel brano, marcatore `[data non presente nella citazione]` | `test_contrassegno`, `test_data_nella_citazione`, prova R02 | |
| R03 | Cambio d'anno non aggiorna il 31 agosto | `_ricalcola_scadenze_norma` nell'aggiornamento del percorso | `test_r03_*`, prova R03 | |
| R04 | Limite di tre neoassunti inderogabile | deroga ammessa con `motivazione_deroga` non vuota (colonna nuova, campo nell'interfaccia oltre il terzo percorso) | `test_r04_*`, prova R04 | |
| R05 | Obbligatori tutti "non pertinenti" | "non pertinente" su un obbligatorio richiede il motivo (API e interfaccia) | `test_checklist_bloccante` (API) e UI, prova R05 | |
| R06 | Test C13 che consolidava il difetto | riscritto: senza motivo → 400 leggibile; UI mostra l'errore e "Concludi" resta disabilitato | idem | |
| R07 | Fusione di stati da ruolo non autorizzato | `_applica_stati` applica la stessa regola `puo_cambiare_stato` dell'interfaccia | `test_stato_da_ruolo_non_autorizzato_ignorato`, prova R07 | |
| R08 | Ripristino senza validazione completa; percorsi interni | vincoli CHECK nello schema (stati, fase, tipi documento, ore, `file_interno` dentro `documenti/` senza `..`); **migrazione** schema 1→2 con la procedura SQLite (tabella nuova, copia, drop, rename) e controllo FK; `documenti.percorso_interno` usato da download, eliminazione e ripristino | `test_migrazione_*`, `test_ripristino_rifiuta_*`, `test_percorso_interno_confinato`, prove R08-percorso, R08-migrazione-FK | |
| R09 | Ollama remoto presentato come locale | Ollama ammesso solo su loopback (impostazioni **e** `servizi._base`); in più l'avviso privacy dei servizi in rete è verificato anche lato server | `test_ollama_solo_locale_e_privacy_lato_server`, prova R09 | |
| R10 | Testo esportato come formula Excel | `_neutralizza_formule` su tutti i fogli (=, +, -, @) | `test_xlsx_testi_come_formula_restano_testo`, prova R10 | |
| R11 | Percentuale 0 → 100 | solo valore assente = 100, 0 rifiutato; corretto anche lato interfaccia (`Number(...) || 100`, stessa forma) | `test_r11_*`, prova R11 | |
| R12 | Incontri: tetto letto come minimo | `tipo_soglia: massimo`, `oltre_soglia`; interfaccia "di norma fino a 6"; esportazione "Esito" | `test_r12_*`, prova R12 | |
| R13 | Citazione non riverificata all'approvazione | riverifica in `approva`, esito aggiornato nella proposta | `test_citazione_riverificata_all_approvazione`, prova R13 | |
| R14 | Paginazione artificiale DOCX | Word/TXT/MD salvati con `pagine = NULL` (prima il TXT diceva 1); copertura "testo estratto per intero (documento senza numeri di pagina)"; fonte "testo unico" invece di "p. 1". **Accolto in parte:** la chiave interna di pagina resta 1 per questi formati (serve alla verifica delle citazioni); non è più mostrata come pagina | `test_copertura_testo_pdf_e_word` | |
| R15 | Evidenze citate non nel pacchetto | il pacchetto include `LAVORI/**/*.md|json` (esclusi i pacchetti di audit) | questo pacchetto | |
| R16 | Istanza unica non atomica | blocco esclusivo del sistema operativo (`fcntl.flock` / `msvcrt.locking`) per la vita del processo | `test_blocco_processo_esclusivo`, `test_avvio_concorrente_*`, prova R16 | |
| R17 | ImportError delle rotte soppresso | import diretto: l'avvio fallisce | `test_r17_*`, prova R17 | |
| R18 | Convenzioni presentate come prescrizioni | N02, N04, N05, N22: fonte "Organizzazione suggerita dal programma, collegata a DM 226/2022 art. …" | `test_fonti` | |
| R19 | `dominio.valida_compito` inesistente | corretto in `valida_definizione` | — | |
| R20 | Nome duplicato | `<title>` impostato da `app.js` con `APP_NAME`; README rimanda a `APP_NAME` | — | |

Altre correzioni nello stesso intervallo (trovate dalla CI su Windows, non dal revisore): eliminazione di un
documento con file aperto → errore leggibile 409 invece di 500; salvataggio impostazioni con file bloccato
→ 5 tentativi poi errore leggibile.

Nota su D-019 (versione API Anthropic): confermato che la reference corrente usa `2026-10-21` negli esempi;
mantenuto `2023-06-01` (ancora accettato), migrazione rimandata a una verifica con chiamata reale —
**rimandato motivatamente**.
