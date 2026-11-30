## Tabella di rimediazione del giro 4 (commit esaminato 3c6bc7c → commit corretto: vedi CONTESTO §1)

Arbitrato dell'autore, prima di entrare nel merito:

- **E2, identità dell'esame:** superato (87/87 file e impronte; righe e funzioni citate esistenti).
- **E1:** non applicabile (9 rilievi, 4 Critici e 4 Alti).
- **E10, verifiche dichiarate:** G4-03 e il punto «a capo» di G4-06 **riprodotti dall'autore** con uno script
  indipendente prima di correggere; G4-07 confermato leggendo `_applica_stati` (proprietario corrente invece di
  quello valido quando lo stato fu impostato). G4-01, G4-02, G4-04 (concorrenza) confermati con test deterministici
  che fermano un thread fra controllo e scrittura e osservano l'interferenza sulla versione esaminata (ogni prova
  di discriminazione G4-* riporta il codice al comportamento esaminato e osserva il rosso). G4-05, G4-08, G4-09
  confermati per lettura e da test che falliscono sulla versione esaminata.
- **Raccomandazione strutturale accolta:** confine transazionale unico per ogni operazione di dominio
  (D-036), istantanea del backup, validatori per tutte le entità persistenti, consenso nel punto della chiamata,
  test di concorrenza deterministici e sequenze multiple riproducibili.

Una scelta architetturale è stata chiesta al committente: D-035 per G4-07 (opzione B, consigliata: stati con la
revisione d'origine e storia dei proprietari).

| # | Gravità | Correzione | Test / prova | Verifica del revisore |
|---|---|---|---|---|
| G4-01 | Critica | `dominio.atomica` su ogni funzione che controlla una precondizione e poi scrive (giorni, eliminazione mese, aggiornamento percorso, compiti, stati, ore, punti, checklist, profilo, conclusione dell'avvio); la transazione tiene il blocco dell'archivio: nessuna richiesta concorrente si inserisce | `test_g4_01_giorni_e_cambio_anno_concorrenti` (thread A fermato dopo il controllo del mese; B deve restare in attesa); prova G4-01 | |
| G4-02 | Critica | `elimina_documento` tiene il blocco dell'archivio per tutta l'operazione (controllo dell'ultimo file, spostamento in quarantena, cancellazione, compensazione) | `test_g4_02_eliminazioni_concorrenti_dell_ultimo_obbligatorio`; prova G4-02 | |
| G4-03 | Critica | Regola unica `scadenza_derivata_coerente`: le scadenze calcolate dal percorso (N24 «norma», bilancio «stimata») corrispondono al percorso. Nello scambio una definizione che non corrisponde resta in sospeso (revisione locale invariata); la lettura ha esito `parziale` e l'intestazione lo dice; la stessa regola vale per la modifica a mano e per il ripristino | `test_g4_03_scadenza_di_norma_resta_con_l_anno_in_sospeso`, `test_g4_03_intestazione_sincronizzazione_parziale` (UI); prove G4-03, G4-03-modifica, G4-03-ui, G4-03-sequenze | |
| G4-04 | Critica | `backup_json` legge tutte le tabelle nella stessa transazione; nel ripristino il controllo «archivio vuoto» è dentro la transazione delle scritture | `test_g4_04_backup_come_istantanea` (caricamento fermato a metà backup); prova G4-04 | |
| G4-05 | Alta | `_valida_altre_entita`: UUID4 di installazione, compiti, giorni, attività, punti, documenti e proposte; istanti ISO; JSON delle proposte (oggetti), coerenza stato/decisione; documenti (tipo, SHA-256, byte, pagine, autore); pagine del testo; storia dei proprietari e origine degli stati (D-035) | `test_g4_05_ripristino_verifica_tutte_le_entita` (6 casi); prove G4-05, G4-05-origine | |
| G4-06 | Alta | `valida_uuid4` con `fullmatch`; l'importazione iniziale legge tramite `_dentro` (risolve anche i collegamenti simbolici), rifiuta percorsi assoluti esterni e controlla che il nome del file corrisponda a percorso e ruolo | `test_g4_06_importazione_dentro_la_cartella_e_uuid_esatto` (salta dove i collegamenti simbolici non sono disponibili); prove G4-06-uuid, G4-06-importazione | |
| G4-07 | Alta | **D-035 (scelta del committente):** `rifdef_stato_R` su ogni stato e `storia_proprietario` per revisione, scritta dal creatore e trasmessa con la definizione; nello scambio lo stato si valuta con il proprietario della sua revisione; uno stato che si riferisce a una definizione non ancora arrivata resta in sospeso. Il controllo di R07 resta | `test_g4_07_convergenza_in_ogni_ordine`, `test_g4_07_stato_non_autorizzato_resta_rifiutato`; prove G4-07, G4-07-sequenze, R07 | |
| G4-08 | Media | Confronti sulle ore effettive; l'arrotondamento a due decimali serve solo a mostrarle; totale calcolato dalle somme effettive | `test_g4_08_soglie_confrontate_sul_valore_effettivo`; prove G4-08, R12 | |
| G4-09 | Alta | `servizi.richiedi_consenso` nel punto in cui i dati partono, per il servizio chiamato e con le impostazioni lette in quel momento; i test dei server finti danno il consenso esplicitamente | `test_g4_09_consenso_verificato_per_il_servizio_chiamato`; prova G4-09 | |

### Test di composizione esteso

`test_g4_sequenze_multiple_valide_ripristinabili_e_convergenti`: 12 sequenze di 20 passi (semi fissi, quindi
riproducibili; con `TUTORPROVA_SEMI=N` se ne eseguono N) con operazioni ammesse dei due ruoli (stati, cambi di
proprietario, giorni ed eliminazioni, cambi d'anno con percentuale e presa di servizio, proposte AI approvate o
rifiutate, ore, punti aperti) e sincronizzazioni in ordine casuale, spesso assenti per far incrociare le modifiche.
Dopo ogni passo entrambe le installazioni sono valide e il loro backup si ripristina identico; alla fine le due
copie coincidono su tutti i dati scambiati, revisioni comprese. Eseguito anche con 80 semi: tutti verdi.

**Capacità discriminante misurata (§1):** riportando G4-07 al comportamento esaminato, su 60 semi falliscono i semi
2, 35 e 56 (3/60); il seme 2 è fra i 12 predefiniti, quindi la prova G4-07-sequenze discrimina. Le prove
G4-03-sequenze e G3-01-sequenze discriminano anch'esse. Il test mirato `test_g4_07_*` resta la difesa principale
per G4-07; il generatore è una rete in più, non una dimostrazione universale.

**Difetto del test trovato e corretto durante la misura:** la prima versione del generatore sceglieva i compiti in
ordine di id, che sono casuali: le sequenze non erano riproducibili (3 o 4 fallimenti su 60 a seconda
dell'esecuzione). Ora l'ordine è per `ordine` e titolo.

### Residui del giro 3 secondo il revisore

G3-01, G3-02, G3-04, G3-05, G3-07, G3-08, G3-11 (parziali) sono chiusi dalle righe G4 corrispondenti
(G4-01, G4-03, G4-05, G4-06, G4-02, G4-09, G4-03).
