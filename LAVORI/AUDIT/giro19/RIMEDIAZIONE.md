# Rimediazione del giro 19 di audit

Base congelata: commit `6ff9141` (codice di `f5a6630`, rev24). Revisore: ChatGPT (sforzo Alto), secondo invio dopo
un primo invio bloccato dal filtro della piattaforma. Secondo dei 4 giri autorizzati da D-050.
Rilievi ricevuti: 2 (Critici 2). Accettati: 2. Scartati: 0. Rimandati: 0.
Decisioni del committente: D-050 in vigore. Nessuna nuova decisione necessaria (correzioni tecniche, D-052). Restano
aperte, del committente: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (142/142 nomi, posizioni, impronte e righe; SHA-256, dimensione e CRC).
- **E10:** entrambi i rilievi riprodotti con test rossi sul codice di f5a6630 (`ROSSO_SU_19f1298.txt`: 13 falliti e
  2 passati, più 1 fallito nell'aggiunta), entrambi fino al compito approvato con natura «documento».
- **Indicazione strutturale accolta:** il revisore indicava tre proprietà (completezza, esclusione, conservazione
  della semantica) e l'errore comune ai due termini del controllo. Sulla terza proprietà: un risolutore delle
  proprietà effettive dei run (diretta, stili con le catene di base, predefiniti) e una regola per categoria
  (nascosto → segnaposto; valore cambiato → testo fra segnaposto), non un elenco di casi. Sulla seconda: la regola
  unica delle esclusioni riconosce anche le cancellazioni dichiarate come proprietà.
- **Responsabilità:** G19-01 è un errore di classificazione dell'autore al giro 17 (`w:rPr` messo fra i marcatori
  senza contenuto). G19-02 è un residuo della regola delle esclusioni del giro 17 (solo involucri).

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 19f1298) | Prove di discriminazione |
|---|---|---|---|---|---|
| G19-01 | Critica | Corretto | `_Formati` (proprietà effettive dei run) e `_modo_run` in `_testo_paragrafo`: nascosto → segnaposto; apice, pedice, posizione, barrato → testo fra segnaposto | `test_g19_01_formato_che_cambia_il_valore` (6), `…_testo_nascosto` (2), `…_paragrafo_nascosto_per_stile`, `…_stile_di_paragrafo_predefinito_con_nome_diverso`, `…_fino_al_compito_approvato`; protettivo `…_formati_ordinari_non_separano` | G19-01, -approvazione, -nascosto, -stile, -base, -predefinito, -baseline |
| G19-02 | Critica | Corretto | `_cancellato` nella regola unica `_escluso` (elemento e antenati); il ciclo delle tabelle salta righe e celle escluse | `test_g19_02_cancellazione_di_riga_o_cella` (2), `…_fino_al_compito_approvato`; protettivo `…_riga_inserita_resta` | G19-02, -approvazione, -riga, -cella |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altre formattazioni che cambiano il valore:** posizione alzata o abbassata, barrato, doppio barrato.
2. **Formattazione ereditata:** stile di carattere, catena degli stili di base, stile di paragrafo, stile
   predefinito riconosciuto da `w:default` (nei Word italiani lo stile si chiama spesso «Normale», non «Normal»).
3. **Celle cancellate** (`w:tcPr/w:cellDel`): stessa forma delle righe.
4. **Stili di tabella:** non considerati; dichiarato come limite in CONTESTO §3 (D-052).

## Test esistenti modificati

Nessuno.

## Prove di discriminazione ritirate o riposizionate

- Riposizionate (la riga perturbata è cambiata): G17-01, G17-01-approvazione (regola unica con `_cancellato`), G17-02,
  G17-02-approvazione (l'aggiunta del segnaposto ora compare in più punti: ancoraggio sul ramo finale).
- Nessuna ritirata.

## Numeri

- Suite: 1029 test verdi su Linux (1013 + 16 in `tests/test_giro19.py`).
- Prove di discriminazione: 325 (314 + 11 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Non eseguito

- Collaudo di livello C: a carico del committente.
- Rendering con Microsoft Word dei documenti di prova.
- Regola XOR delle proprietà a interruttore negli stili: non applicata per scelta (un livello attivo basta a separare).
