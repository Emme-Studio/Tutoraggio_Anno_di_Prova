# Rimediazione del giro 25 di audit

Base congelata: commit `bb64fcf` (codice di `c75e5d0`, rev31). Revisore: ChatGPT (sforzo Alto). Primo giro dopo D-058.
Rilievi ricevuti: 4 (Critici 1, Alti 3). Accettati: 4. Scartati: 0. Rimandati: 0.
Decisioni del committente: D-058 confermata dal revisore. **Da sottoporre al committente:** il revisore propone di
aggiungere al contratto un'invariante sulle operazioni asincrone («ogni operazione con effetti persistenti conserva
l'identità dell'entità, il valore e il contesto confermati prima dell'attesa»), «previa approvazione del committente»;
la regola è applicata nel codice (D-059), l'invariante non è stata scritta. Restano aperte, del committente: Gemini e
la firma degli eseguibili.

## Arbitrato

- **E2:** superato (169/169 file; SHA-256, dimensione e CRC dell'archivio).
- **E10:** tutti e quattro riprodotti con test rossi sul codice di c75e5d0 (`ROSSO_SU_a7889c0.txt`, worktree separato
  di a7889c0 con la versione finale dei test nuovi: 8 falliti, 2 passati protettivi). Sul vecchio codice il test del
  coordinatore fallisce perché il parametro `servizio_atteso` non esiste: è il difetto (nessun controllo possibile).
- **Responsabilità:** G25-01 è un difetto originario della sezione Condivisione che **la mia rimediazione del giro 24
  aveva dichiarato inesistente** («gli altri gestori leggono il percorso al clic»): affermazione falsa, ora corretta
  con un controllo meno affrettato (sotto). G25-02 e G25-03 sono difetti originari; G25-04 originario della
  risoluzione dei nomi dei documenti.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su a7889c0) | Prove di discriminazione |
|---|---|---|---|---|---|
| G25-01 | Critica | Corretto | `vistaCondivisione`: percorso catturato all'apertura; «Salva la cartella» annullato con un messaggio se durante la verifica cambiano percorso, sezione o cartella; PATCH e spegnimento sul percorso della vista | `test_ui.py::test_g25_01_salva_cartella_dopo_cambio_di_percorso` | G25-01 |
| G25-02 | Alta | Corretto | `verificaLegata(cart, esito)`: numero della verifica e valore verificato; scrivere nel campo annulla; una risposta vecchia non conta. Passo 4: «Avanti» salva `verifica.valore()` sul percorso del passo | `test_ui.py::test_g25_02_avanti_solo_per_la_cartella_verificata` | G25-02 |
| G25-03 | Alta | Corretto | Interfaccia: percorso, richiesta e documenti catturati al clic, `servizio_atteso` nel corpo. Rotta: `servizio_atteso` obbligatorio e valido (400), consenso controllato su quello; coordinatore: 409 se diverso dal servizio delle impostazioni, prima di ogni chiamata | `test_giro25.py::test_g25_03_servizio_cambiato_nessun_invio`, `…_servizio_atteso_obbligatorio` (3), `…_coordinatore_controlla_il_servizio`; protettivo `…_servizio_uguale_procede` | G25-03, -coordinatore |
| G25-04 | Alta | Corretto | `proposte.documento_citato` (documento dello stesso percorso), usata da `_riga_proposta`, `_fonte` e dall'elenco delle proposte nell'API | `test_giro25.py::test_g25_04_documento_di_un_altro_percorso`; protettivo `…_documento_dello_stesso_percorso` | G25-04 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Gestori con un'attesa prima della lettura di `S.pid`:** questa volta ho letto ogni gestore con più di un `await`
   (non solo le righe con `S.pid`). Oltre a G25-01: la richiesta all'assistente e il «Prepara messaggio» del ponte
   passano dall'avviso privacy (una scrittura delle impostazioni e un `ricarica` prima della chiamata): ora catturano
   percorso e dati al clic. Gli altri gestori hanno la prima attesa nella chiamata stessa (il percorso si legge prima).
2. **Spegnimento della condivisione:** usa il percorso della vista e non ridisegna un'altra vista.
3. **Altre letture di documenti per identificativo:** `subagenti.blocco_documenti` è già vincolato al percorso
   (`ponte` legge i nomi dopo quel controllo); il download del file (`/api/documenti/<id>/file`) e le funzioni di
   `documenti` lavorano sull'archivio della sola installazione, senza mescolare percorsi in un dato: nessuna
   correzione.

## Test esistenti modificati

- `tests/test_api.py` (4 chiamate a `/ai/esegui`: `test_ai_spento_e_ponte`, il caso OpenAI di
  `test_ollama_solo_locale_e_privacy_lato_server`, i due casi di `test_g2_04_ollama_richiede_l_avviso_privacy`) e
  `tests/test_giro10.py::test_g10_04_matrice_api_assistente` (casi del coordinatore): aggiunto `servizio_atteso`, ora
  obbligatorio. Esiti attesi invariati («spento», «privacy», 400 sui campi mutati).

## Prove di discriminazione ritirate o riposizionate

- Nessuna ritirata, nessuna riposizionata.

## Numeri

- Suite: 1154 test verdi su Linux (1144 + 8 in `tests/test_giro25.py` + 2 in `tests/test_ui.py`).
- Prove di discriminazione: 379 (374 + 5 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- Invariati rispetto al giro 24.

## Non eseguito

- Collaudo di livello C: a carico del committente.
