# Rimediazione del giro 15 di audit

Base congelata: commit `602f027` (codice di `3068759`, rev20). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 2 (Critici 1, Alti 1). Accettati: 2. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria per la correzione (tecniche, D-047, che sostituisce l'elenco di
D-046 (a)). Restano aperte, del committente: Gemini e firma degli eseguibili.

## Arbitrato

- **E2:** superato (126/126 nomi e impronte, SHA-256 e dimensione).
- **E10:** entrambi i rilievi riprodotti con test rossi sul codice di 3068759 (`ROSSO_SU_13facb0.txt`: 85 falliti e
  47 passati, più 3 falliti nell'aggiunta §4.2), G15-01 fino al compito approvato, G15-02 con due archivi reali e un
  collegamento simbolico.
- **Indicazione del revisore accolta nel principio, non nella lettera (G15-01):** il revisore proponeva di aggiungere
  alle espressioni regolari le barre ASCII e Unicode, e insieme indicava come problema strutturale proprio
  l'enumerazione delle eccezioni. Ho seguito la seconda indicazione: la regola ora distingue i caratteri neutri
  (elenco breve e chiuso: spazi, parentesi, virgolette, punteggiatura di frase) da tutti gli altri, che legano.
  Verificato con una matrice di 14 connettori × 4 spaziature × 2 posizioni, più la punteggiatura senza spazi, su
  `_contiene` e su `data_nella_citazione` (120 casi), e con 8 casi protettivi di separatori di frase legittimi.
- **G15-02:** accolta la correzione proposta (nome nominale, rifiuto dei collegamenti simbolici), con un controllo in
  più sugli elementi che non sono file. Il rifiuto è una scelta (D-047): sostituire il collegamento in silenzio
  preserverebbe l'identità ma agirebbe su un elemento creato da altri senza dirlo.
- **Responsabilità:** G15-01 è il secondo residuo della stessa scelta di metodo dell'autore (correggere i
  controesempi invece dell'invariante): G13-01 → G14-01 → G15-01. G15-02 è un difetto originario del giro 3/4:
  il confinamento (G3-05, G4-06) era stato preso per identità.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 13facb0) | Prove di discriminazione |
|---|---|---|---|---|---|
| G15-01 | Critica | Corretto | `_attaccato` (carattere adiacente: ogni non neutro lega) e `_numero_legato` (connettore fra cifre con o senza spazi; punteggiatura solo senza spazi) in `_occorrenza_intera`, usata da `_contiene` e `data_nella_citazione` | `test_g15_01_numero_legato_prima` (60, di cui 41 rossi), `…_dopo` (60, 41 rossi), `…_approvazione_non_attribuisce_al_documento_una_data_falsa`; protettivo `…_separatori_di_frase_restano_trovati` (8) | G15-01-connettore, -connettore-dopo, -punteggiatura, -spazi, -attaccato, -approvazione; G14-01-prima e -dopo riposizionate |
| G15-02 | Alta | Corretto | `_destinazione` per la scrittura (nome nominale, 409 su collegamento simbolico o non-file); temporaneo con O_EXCL/O_NOFOLLOW, eliminato solo se creato qui | `test_g15_02_proprio_file_collegato_a_quello_del_collega`, `…_temporaneo_collegato_a_quello_del_collega`; protettivo `…_pubblicazione_ordinaria_invariata` | G15-02, G15-02-identita, G15-02-temporaneo |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altri connettori** oltre alle barre: «×», «÷», «~», «|», «*», «^», «\», «+» e «−» con spazi, «:» e «;» senza
   spazi. Coperti dalla regola e dalla matrice.
2. **Simboli attaccati a un numero** con lettere o cifre dall'altra parte: «12%», «12°», «€12» lasciavano «12» come
   unità intera. Test `test_g15_01_simboli_attaccati_al_numero` (3, rossi su 13facb0).
3. **File temporaneo dello scambio** aperto con `open(…, "wb")`, che segue un collegamento simbolico già presente:
   il contenuto finiva nel file del collega. Corretto con O_EXCL.
4. **Altre scritture del programma:** impostazioni, registro, file della porta, copie dei documenti, esportazioni
   sono nella cartella dati privata dell'installazione, non in una cartella condivisa: fuori dalla forma del
   rilievo (nessun altro attore scrive lì).

## Riserve del revisore non classificate come rilievi

- **Ollama in cloud e `format: "json"`:** non riprodotta né dal revisore né dall'autore (nessuna chiamata reale ai
  servizi, limite già dichiarato in CONTESTO §3). Resta fra le verifiche del collaudo di livello C.
- **`test_fonti` accetta un articolo inesistente:** il criterio C02 chiede la presenza della fonte; la corrispondenza
  articolo per articolo è stata verificata dai revisori sul testo del DM (24/24 in questo giro). Non modificato.

## Test esistenti modificati

Nessuno.

## Prove di discriminazione ritirate o riposizionate

- Riposizionate (stessa perturbazione, stesso test): **G14-01-prima**, **G14-01-dopo**.
- Nessuna ritirata.

## Numeri

- Suite: 802 test verdi su Linux (667 + 135 in `tests/test_giro15.py`).
- Prove di discriminazione: 287 (278 + 9 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Non eseguito

- Collaudo di livello C: a carico del committente.
- Comportamento con collegamenti simbolici su un Windows senza privilegi di creazione dei collegamenti: lì i test
  G15-02 si saltano. Nella CI (rev21, dca7818) nessun test saltato su nessun sistema: «802 passed» anche su
  windows-latest, dove i collegamenti si sono potuti creare.
