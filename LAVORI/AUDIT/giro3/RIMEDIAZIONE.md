## Tabella di rimediazione del giro 3 (commit esaminato b5ea5d3 → commit corretto: vedi CONTESTO §1)

Arbitrato dell'autore, prima di entrare nel merito:

- **E2, identità dell'esame:** superato (84/84 file e impronte; numerazione e funzioni citate esistenti).
- **E1:** non applicabile (14 rilievi, 4 Critici e 4 Alti).
- **E10, verifiche dichiarate:** G3-01 e G3-05 **riprodotti dall'autore** con uno script indipendente prima di
  correggere; G3-02, G3-03, G3-04 e G3-07 confermati per lettura del codice esaminato e poi da test che falliscono
  sulla versione esaminata (ogni prova di discriminazione G3-* riporta il codice al comportamento esaminato e
  osserva il rosso). G3-06 confermato per lettura (`inWizard` copre tutto quando manca il profilo).
  G3-10 confermato sulla schermata consegnata (campo data vuoto con «dd/mm/yyyy»).
- **G3-01 è un errore dell'autore**: D-029 era stata applicata al riepilogo ma non a `valida_integrita`.
- **Raccomandazione strutturale del revisore accolta prima delle correzioni puntuali:** ogni regola sui dati
  persistenti ora esiste una volta sola in `dominio` ed è chiamata da tutti i canali (contratto v3, I10), e c'è un
  test di composizione: dopo ogni passo di una sequenza di operazioni ammesse, sincronizzazione compresa, entrambe
  le installazioni superano `valida_integrita` e il loro backup si ripristina identico.

Due scelte di comportamento sono state chieste al committente (quesiti uno per uno, con opzioni):
D-030 per G3-01 (opzione A: cambio d'anno rifiutato con mesi estranei) e D-031 per G3-07 (opzione A: rifiuto
dell'eliminazione dell'ultimo file di un obbligatorio). Le altre scelte tecniche sono D-032…D-034.

### Nuovi rilievi G3-01 … G3-14

| # | Gravità | Correzione | Test / prova | Verifica del revisore |
|---|---|---|---|---|
| G3-01 | Critica | **D-030 (sostituisce D-029, scelta del committente):** `controlla_cambio_anno` rifiuta il cambio d'anno con giorni non eliminati di mesi estranei, nella modifica locale e nel cambio ricevuto dallo scambio (che resta in sospeso con avviso). Eliminazione di un mese: contrassegno `eliminato` con revisione, propagato al collega; pulsante «Elimina» nella sezione Giorni. Il riepilogo non ha più «mesi esclusi» | `test_g3_01_*` (dominio, scambio, UI), test di composizione; prove G3-01-cambio, G3-01-propagazione, G3-01-ui, G3-composizione, G2-01-regola | |
| G3-02 | Alta | Lo scambio applica al cambio d'anno le stesse regole del dominio (`controlla_limite_percorsi` con la motivazione locale, `controlla_cambio_anno`); in conflitto l'aggiornamento resta in sospeso con avviso e si riapplica dopo la correzione | `test_g3_02_cambio_anno_dallo_scambio_rispetta_le_regole`; prova G3-02 | |
| G3-03 | Critica | Lo scambio usa `valida_giorni` (interi, entro la durata del mese), `valida_attivita` (ore finite, niente booleani), `normalizza_percorso` (percentuale intera, senza troncamenti) e revisioni intere; un valore impossibile rifiuta l'intero file. Schema: vincoli `typeof` su percentuale e giorni | `test_g3_03_valori_impossibili_dallo_scambio_rifiutati`; prove G3-03-giorni, G3-03-percorso | |
| G3-04 | Alta | `valida_integrita` copre il contratto: UUID e valori canonici del percorso, un solo percorso per il neoassunto, giorni con `valida_giorni`, attività con `valida_attivita`, profilo, origini e autori dei compiti. Nel ripristino i tipi JSON si controllano prima dell'inserimento (niente booleani, niente decimali al posto di interi). **Divergenza dichiarata:** lo stato del ruolo non proprietario non si esige `da_fare` (D-032: renderebbe non ripristinabile uno stato raggiungibile cambiando il proprietario) | `test_g3_04_ripristino_rifiuta_cio_che_il_programma_non_scriverebbe` (7 casi, ciascuno verificato per la sua ragione); prove G3-04-tipi, G3-04-neoassunto | |
| G3-05 | Critica | `valida_uuid4` (UUID4 canonico) su creazione con id esterno, lettura e importazione dei file di scambio, nome del file e ripristino; seconda difesa: `_dentro` rifiuta ogni destinazione fuori dalla cartella di scambio, in lettura e scrittura | `test_g3_05_identificativo_non_uuid_rifiutato`; prove G3-05-uuid, G3-05-cartella | |
| G3-06 | Critica | Il ripristino è nel primo avvio («Oppure: ripristina un backup», passo 1); in Impostazioni solo la spiegazione, nessun pulsante destinato al rifiuto | `test_g3_06_ripristino_dal_primo_avvio` (UI); prova G3-06 | |
| G3-07 | Alta | **D-031 (scelta del committente):** dopo il primo avvio l'ultimo file di un obbligatorio non si elimina se la voce non è già risolta in altro modo; messaggio con cosa fare | `test_g3_07_ultimo_file_obbligatorio_dopo_l_avvio`; prova G3-07 | |
| G3-08 | Alta | Consenso privacy accettato solo come booleano per un servizio esistente (API) e letto solo come `True` (server e interfaccia); il ponte ha il suo avviso prima del primo messaggio, verificato anche dal server; l'avviso dice che oltre ai documenti può esserci l'elenco dei compiti | `test_ai_spento_e_ponte`, `test_g2_04_*` (consenso "false" nel file), test UI del ponte; prove G3-08-booleano, G3-08-ponte, G3-08-consenso, G3-08-ui | |
| G3-09 | Media | All'approvazione esito e nota della verifica si aggiornano insieme (nota tolta se non c'è più) | `test_g3_09_nota_aggiornata_con_l_esito_e_testo_unico`; prova G3-09 | |
| G3-10 | Bassa | Date come testo `gg/mm/aaaa` validate (D-033); mese da elenco dei mesi dell'anno; schermate rigenerate | asserzioni nel test UI dello scadenzario; prova G3-10; `docs/schermate/12_ore.jpg` | |
| G3-11 | Media | «Ultima lettura» aggiornata solo se il file del collega è stato letto e applicato; **stessa forma trovata dall'autore nell'intestazione** («sincronizzata alle…» anche senza il file del collega) e corretta; il test che fissava «sincronizzata» è stato riscritto | test UI delle sezioni; prove G3-11-lettura, G3-11-intestazione | |
| G3-12 | Media | `stato_git` controlla l'intero ambito (cartelle incluse e `LAVORI`, file non tracciati compresi): un file tracciato eliminato blocca il pacchetto | `test_g3_12_file_tracciato_eliminato_blocca_il_pacchetto` (repository git temporaneo); prova G3-12 | |
| G3-13 | Media | `annoCorrente`: nuovo anno da settembre (`getMonth() >= 8`), come la finestra del dominio | `test_g3_13_anno_corrente_da_settembre` (orologio simulato); prova G3-13 | |
| G3-14 | Bassa | N23: «Colloquio e test finale davanti al Comitato di valutazione»; descrizione con art. 13 c. 2 e c. 3 | `test_g3_14_colloquio_e_test_finale_distinti`; prova G3-14 | |

### Residui e osservazioni del giro 3

| Voce | Correzione |
|---|---|
| Residuo G2-07 (nota «testo presente a pagina 1» per documenti senza pagine) | «testo presente nel testo unico del documento»; test e prova G2-07-residuo |
| C08 (criterio scritto male) | criterio riscritto: avvisi distinti per soglie minime, monte ore e tetto ordinario degli incontri |
| T2 («modello più economico») | commento corretto in `config.py`: valore proposto a basso costo, non un confronto con tutti i modelli |
| R11 (interi e numeri finiti non usati da ogni canale) | chiuso da G3-03 e G3-04 |
| G2-10 (solo limite probatorio) | nessuna modifica; resta da collaudare con un portachiavi reale (Livello B in CI, C dal committente) |
| D-019 | invariato: compatibilità reale con `2023-06-01` non certificata (Livello C) |

### Trovati dall'autore durante la rimediazione

- Intestazione «Condivisione: sincronizzata» senza il file del collega (stessa forma di G3-11).
- Messaggi dello scambio con accenti scritti come apostrofi («non c'e'», «gia'»): corretti in 28 righe.
- Transazioni non rientranti: le funzioni di dominio ora transazionali non si potevano chiamare dentro scambio
  e approvazione; risolto con SAVEPOINT (D-034).
- Test dei sottoinsiemi del revisore: le due verifiche che falliscono nel suo ambiente dipendono da `keyring`
  assente; in CI `keyring` è installato e i test girano (vedi `LAVORI/CI_EVIDENZE.md`).
