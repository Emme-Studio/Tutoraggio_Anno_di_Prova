# Rimediazione del giro 22 di audit

Base congelata: commit `85da033` (codice di `fb3c64a`, rev27). Revisore: ChatGPT (sforzo Alto). Giro di verifica dopo
D-054 (lettura adottata in STATO.md: D-050 regolava il contratto dei giri 18–21, non il criterio di arresto).
Rilievi ricevuti: 4 (Critici 1, Alti 1, Medi 2; il revisore considera G22-04 non ostativo). Accettati: 4. Scartati: 0.
Rimandati: 0.
Decisioni del committente: nessuna nuova necessaria (correzioni tecniche, D-055; D-054 resta). Restano aperte, del
committente: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (154/154 file; SHA-256, dimensione e CRC dell'archivio; dieci ancoraggi citati con le impronte).
- **E10:** G22-01, G22-02 e G22-03 riprodotti con test rossi sul codice di fb3c64a (`ROSSO_SU_9129961.txt`, eseguito
  in un worktree separato di 9129961 con la versione finale dei test: 24 falliti e 10 passati, elencati sotto).
  G22-04 è un difetto di sorveglianza: il test nuovo è verde sul codice attuale; la sua discriminazione è la prova
  G22-04, che applica la perturbazione del revisore («art. 12» → «art. 99» in N01).
- **Indicazione strutturale accolta:** le tre correzioni rendono unica la regola che prima era doppia (estensione:
  una funzione per caricamento e integrità; natura: un solo insieme di nature riservate per tutti i canali; messaggi:
  forma chiusa per ogni valore ricevuto dal servizio in quell'adattatore).
- **Responsabilità:** G22-02 è un'applicazione incompleta di D-054 da parte dell'autore (giro 21: corretto il canale
  delle proposte, non gli altri). G22-01 è originario del giro 6 (G6-07, sanificazione del nome interno). G22-03 è
  originario della prima stesura degli adattatori. G22-04 è originario della prima stesura dei test del modello.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 9129961) | Prove di discriminazione |
|---|---|---|---|---|---|
| G22-01 | Critica | Corretto | `dominio.estensione_originale`: regola unica dell'estensione del nome originale, usata da `limite_pagine_testo` (integrità) e da `carica_documento`, che rifiuta un file la cui estensione non coincide con quella del nome originale (vale anche per `carica_da_bytes`, che ci passa) | `test_g22_01_estensione_che_la_sanificazione_cambierebbe` (6 di 7; «.doçx» era già rifiutato per il formato), `…_nome_originale_diverso_dal_file`, `…_regola_unica_dell_estensione`; protettivo `…_nomi_ammessi_restano_ammessi` (4, con backup e ripristino) | G22-01, -originale, -regola |
| G22-02 | Alta | Corretto | `dominio.NATURE_RISERVATE` («documento», «norma», «stimata»): `crea_compito` le rifiuta; `modifica_compito` le conserva solo se natura e data (e per «documento» la fonte) restano quelle del compito, dopo il controllo di coerenza esistente | `test_g22_02_creazione_con_natura_riservata` (3), `…_creazione_dall_api`, `…_modifica_verso_natura_riservata` (3), `…_natura_storica_non_si_sposta` (2); protettivi `…_natura_storica_conservata_se_invariata`, `…_cambio_data_dello_storico_diventa_utente`, `…_compiti_del_modello_invariati` | G22-02, -api, -modifica, -fonte |
| G22-03 | Media | Corretto | `servizi._gemini`: il motivo del blocco entra nel messaggio solo se è un codice in forma chiusa (`[A-Z][A-Z_]{0,39}`) che non contiene la chiave; altrimenti «richiesta bloccata dal servizio» | `test_g22_03_motivo_del_blocco_non_documentato` (6), `…_chiave_maiuscola_mai_mostrata`; protettivo `…_codice_documentato_mostrato` | G22-03, -chiave |
| G22-04 | Media | Corretto | Matrice dei riferimenti attesi per i 24 compiti, scritta nei test a parte dal codice di produzione | `test_g22_04_riferimenti_normativi_del_modello` (verde sul codice attuale; discrimina per perturbazione) | G22-04 |

Test passati su 9129961 (10): i 4 protettivi di G22-01, i 3 di G22-02, quello di G22-03, il test di G22-04 (vedi
sopra) e il caso «.doçx» di G22-01 (lì già rifiutato perché «.dox» non è un formato ammesso).

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altri caratteri nell'estensione** (`!`, `~`, accenti, spazio iniziale), non solo «.téxt» del revisore; e
   **`carica_documento` chiamata da sola** con un nome originale di altra estensione.
2. **Nature «norma» e «stimata»** su un compito fuori dal modello: nessun controllo di coerenza le riguardava; stessa
   forma di «documento».
3. **Spostamento di una natura storica:** cambiando la data o la fonte di un compito storico di natura «documento» la
   natura restava, e la provenienza passava a una data o a un brano mai letti.
4. **Altri adattatori:** OpenAI, Anthropic e Ollama non mettono nei messaggi testo ricevuto dal servizio (solo le
   descrizioni d'errore HTTP, già ripulite dalla chiave da `_pulisci`): nessuna correzione necessaria, verificato
   leggendo `servizi.py`.

Una correzione proposta dal revisore non è stata ripetuta: il controllo in `carica_da_bytes` era una seconda difesa
uguale a quella di `carica_documento` (che `carica_da_bytes` chiama sempre); con due difese uguali nessuna prova
avrebbe potuto mostrare che l'una o l'altra serve. Resta una regola sola, sorvegliata dalle prove G22-01.

## Test esistenti modificati

- `tests/test_dominio.py::test_ricalcolo_non_tocca_scadenze_documentate`: assegnava la natura «documento» a N07 con
  `modifica_compito`, che ora la rifiuta (G22-02). La proprietà sorvegliata (il ricalcolo non tocca una data di natura
  «documento») vale per gli archivi precedenti alla v21: il test scrive la natura direttamente, come la troverebbe in
  uno di quegli archivi.

## Prove di discriminazione ritirate o riposizionate

- Nessuna ritirata.
- **G4-03-modifica** riposizionata: perturbava solo il controllo di coerenza in `modifica_compito`; la nuova regola
  delle nature riservate, nel blocco adiacente, protegge la stessa proprietà nel caso del test (una data di natura
  «norma» spostata) e il test falliva con il suo messaggio. Le due difese si perturbano ora insieme (nota nel JSON).
- **D-054**: perturbando `proposte.approva` verso la natura «documento», da G22-02 l'approvazione fallisce in
  `crea_compito` invece di registrare la natura sbagliata. Dichiarate entrambe le ragioni del rosso (nota nel JSON).
- Nella prima esecuzione completa queste due risultavano «NON DISCRIMINA» (351/353); l'esito in
  `LAVORI/DISCRIMINAZIONE.md` è quello di una seconda esecuzione completa dopo la correzione del solo file delle prove.

## Numeri

- Suite: 1112 test verdi su Linux (1078 + 34 in `tests/test_giro22.py`).
- Prove di discriminazione: 353 (343 + 10 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- **Scambio fra tutor e neoassunto (nuovo, D-055):** le definizioni dei compiti dell'altra parte si importano come le
  ha prodotte il suo programma (integrità del file per I8); la regola delle nature riservate non si ripete
  nell'importazione, per non rifiutare compiti storici legittimi. L'impronta del file (I8) protegge dagli errori di
  trasferimento, non da chi modifica deliberatamente il file e ricalcola l'impronta: un file così modificato può
  portare una natura riservata in un compito dell'altra parte.
- Invariati: fedeltà del PDF dipendente da pypdf; impaginazione delle intestazioni attive non calcolata; stili di
  tabella non considerati (con D-054 non producono più una data «letta nel documento»).

## Non eseguito

- Collaudo di livello C: a carico del committente.
