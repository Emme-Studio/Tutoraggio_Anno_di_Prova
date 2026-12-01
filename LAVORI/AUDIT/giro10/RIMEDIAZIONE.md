# Rimediazione del giro 10 di audit

Base congelata: commit `72a0188` (codice di `c5fe807`, rev15). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 8 (Critici 0, Alti 5, Medi 2, Bassi oggettivi 1). Accettati: 8. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria per la correzione (tecniche, D-042). **Da sottoporre al committente:**
la lettura giuridica dei termini di Gemini API per questo programma (vedi G10-06) e l'eventuale scelta di togliere
Gemini dai servizi proposti.

## Arbitrato

- **E2:** superato (105/105 impronte, SHA-256 e CRC; funzioni e righe citate presenti nel commit inviato).
- **E10:** ogni rilievo di codice riprodotto dall'autore con un test rosso sul codice di `72a0188`:
  `tests/test_giro10.py` eseguito prima di ogni correzione, 45 falliti e 50 passati (protettivi, e parametri già
  respinti dal vecchio codice), in `ROSSO_SU_72a0188.txt`; il test delle cartelle, aggiunto dopo cercando la stessa
  forma, è stato visto rosso rimettendo `rotte.py` di `c5fe807` (7 falliti) e poi ripristinando il file con verifica
  sha256. **G10-06** verificato sulle pagine dei termini aggiuntivi di Gemini API (versioni del 2025 archiviate su
  ai.google.dev, stessa clausola); la versione del 23/03/2026 citata dal revisore non è stata aperta dall'autore.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 72a0188) | Prove di discriminazione |
|---|---|---|---|---|---|
| G10-01 | Alta | Corretto | `dominio.valida_revisione` (intero, non booleano, ≥ minimo) per `rev` del percorso (≥ 1), `rev_definizione` (≥ 1), `rev_stato_*` e `rifdef_stato_*` (≥ 0) nel controllo d'integrità; `_istante` accetta solo data e ora ISO con fuso (il formato di `adesso()`), quindi anche per tutti gli istanti già controllati (giorni, attività, punti, documenti, proposte); controllato ora anche `aggiornato_il` di percorso e compito | `test_g10_01_ripristino_rifiuta_revisioni_e_istanti_non_validi` (26 casi, archivio di destinazione vuoto), `…_istante_solo_nel_formato_del_programma`; protettivo `…_backup_non_alterato_si_ripristina` | G10-01-istante, G10-01-istante-ripristino, G10-01-compito, G10-01-percorso, G10-01-stati |
| G10-02 | Alta | Corretto | `dominio.valida_struttura_proposta` (contenuto oggetto, testi ammessi a ogni livello con `valida_testi_annidati`, citazione e citazioni con `valida_citazione`: id testo non vuoto, pagina intera ≥ 1, testo testo), usata da `proposte.crea` e dal ripristino. Validità strutturale distinta dalla verifica documentale (un id inesistente resta «non trovata») | `test_g10_02_ripristino_rifiuta_proposte_inutilizzabili` (19 casi), `…_crea_usa_la_stessa_regola`; composizione `…_proposta_ripristinata_si_legge` | G10-02-ripristino, G10-02-crea, G10-02-pagina, G10-02-annidati |
| G10-03 | Alta | Corretto | `proposte_da_uscita` con `@dominio.atomica` (tutte le proposte o nessuna, anche nel coordinatore per ogni passo); `subagenti._controlla` applica la regola dei testi a ogni stringa della risposta (errore con il punto esatto); di ogni elemento si salvano solo i campi dello schema (punti aperti e citazioni) | `test_g10_03_risposta_con_testo_non_ammesso_rifiutata_senza_scritture` (3), `…_importazione_atomica_con_errore_alla_seconda_scrittura` (indipendente dalla validazione), `…_campi_estranei_del_modello_non_salvati`; protettivo `…_risposta_valida_resta_importabile` | G10-03-atomica, G10-03-controllo (il test esige il rifiuto dal controllo della risposta: la regola di creazione lo coprirebbe), G10-03-campi |
| G10-04 | Alta | Corretto | `valida_testo` per istruzione (ponte), richiesta (coordinatore, prima di ogni chiamata al servizio), testo incollato (`estrai_json`), nome del modello nelle impostazioni; `dominio.valida_elenco_documenti` per i documenti scelti; `servizi.url_locale` rifiuta valori non testuali o con caratteri non ammessi. Matrice API dell'assistente con corpo valido e un solo campo mutato: 400, archivio e impostazioni invariati | `test_g10_04_prepara_*`, `…_importa_testo_non_valido`, `…_coordinatore_ingressi_non_validi` (nessuna chiamata al servizio), `…_matrice_api_assistente` (51 casi); protettivo `…_modifiche_in_approvazione` (21) | G10-04-ponte, G10-04-elenco, G10-04-coordinatore, G10-04-modello |
| G10-05 | Media | Corretto | `_valida_anno`: anno di inizio fra 1 e 9998; `normalizza_percorso`: la presa di servizio deve permettere il calcolo del secondo mese (vale per creazione, modifica, scambio e ripristino) | `test_g10_05_percorso_con_date_non_calcolabili` (4), `…_modifica_e_scambio_stessa_regola`; protettivo `…_date_ordinarie_ammesse` | G10-05-anno, G10-05-presa |
| G10-06 | Alta | Corretto (informazione) | Etichetta «Google Gemini (nel SEE i termini Google chiedono i servizi a pagamento: vedi la guida)»; guida: solo servizi a pagamento per applicazioni messe a disposizione di utenti nel SEE, in Svizzera, nel Regno Unito (progetto con fatturazione attiva), la quota gratuita non va considerata utilizzabile, verificare i termini in vigore; commento di `config.py` corretto (D-018 diceva «free tier»). Il test del giro 9 sull'etichetta aggiornato | `test_g10_06_gemini_condizioni_nel_see_dichiarate`; `test_giro9.py::test_g9_08_…` adeguato | G10-06, G9-08 (riposizionata) |
| G10-07 | Media | Corretto | `servizi._unisci_testi`: l'elenco dei blocchi deve essere un elenco e ogni testo scelto un testo; Anthropic controlla che la risposta sia un oggetto; Gemini legge `promptFeedback.blockReason` solo da un oggetto | `test_g10_07_risposte_anomale_dei_servizi` (10 forme); protettivo `…_risposte_normali` (2) | G10-07-testi, G10-07-feedback |
| G10-08 | Bassa (oggettivo) | Corretto | `pacchetto_audit.file_inclusi` include anche i `.txt` di LAVORI (i registri dei test rossi); un test verifica che ogni file di LAVORI citato da STATO e dalle rimediazioni sia nel pacchetto | `test_g10_08_evidenze_dei_test_rossi_nel_pacchetto` | G10-08 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Cartelle, file e motivazione della condivisione**: `/api/verifica-cartella` e `/api/scambio/importa` facevano
   `str(valore)`: una lista diventava il percorso «[]» o la motivazione «['…']». Ora testo o 400
   (`test_g10_04_cartelle_e_file_solo_testo`, 7 casi; prova G10-04-cartella).
2. **Indirizzo di Ollama**: `url_locale` convertiva in testo qualunque valore; ora solo testo senza caratteri non
   ammessi.
3. **Campi estranei nelle risposte del modello**: un punto aperto proposto conservava ogni campo inviato dal modello,
   anche annidato; ora solo quelli dello schema.
4. **Fixture con un istante non canonico**: `tests/test_esporta.py` inseriva a mano una proposta con
   «2026-10-01T10:00:00» (senza fuso), valore che il programma non scrive mai; il test lo consolidava. Corretta la
   fixture («+00:00»).

## Test esistenti modificati

- `tests/test_esporta.py`: istante della fixture (vedi sopra).
- `tests/test_giro9.py::test_g9_08_gemini_senza_promessa_di_gratuita`: l'etichetta non contiene più «disponibile»
  (G10-06); il test verifica ora che non prometta un «piano gratuito».

## Numeri

- Suite: 539 test verdi su Linux (437 + 102 casi nuovi in `tests/test_giro10.py`, 24 funzioni).
- Prove di discriminazione: 229 (206 + 23 nuove; G9-08 riposizionata), esito in `LAVORI/DISCRIMINAZIONE.md`.
- CI e collaudo di livello C: vedi `docs/STATO.md`.

## Non eseguito

- Apertura personale della versione del 23/03/2026 dei termini aggiuntivi di Gemini API (verificate le versioni
  archiviate del 2025 con la stessa clausola).
- Collaudo di livello C: a carico del committente.
