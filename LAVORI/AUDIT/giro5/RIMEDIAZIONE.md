# Rimediazione del giro 5 di audit

Base congelata: commit `a45a825` (codice di `04460e1`, rev10). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 7 (Critici 2, Alti 3, Medi 2, Bassi 0). Accettati: 7. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria (tutte tecniche, D-037).

## Arbitrato

- **E2:** superato. Il revisore ha confrontato tutti i 90 file con le impronte del §2; funzioni e righe citate
  esistono e corrispondono al commit inviato.
- **E10:** ogni rilievo «riprodotto» è stato riprodotto dall'autore prima di accettarlo, sul codice di `a45a825`, con
  un test scritto prima della correzione (`tests/test_giro5.py`, 19 test rossi su 21 prima della correzione, tutti
  per la ragione attesa; i 2 verdi sono protettivi, dichiarati come tali). Riproduzione separata con uno script fuori
  dal progetto per G5-01 (anno 2027/28 con N24 al 31/08/2027, `valida_integrita` fallita, esito `applicato`) e G5-03
  (documento con pagine = 0, backup rifiutato al ripristino).
- G5-01 nella variante dell'autore dà esito `applicato` anziché `parziale` (la vecchia N24 ha la stessa revisione di
  quella locale ed è ignorata, non sospesa): stesso difetto, conseguenza più grave.
- **G5-05** era dichiarato da analisi statica: riprodotto dall'autore in modo deterministico (thread fermato dopo
  `crea_percorso`; una modifica concorrente del percorso riusciva, e la cancellazione compensativa dopo l'errore la
  cancellava).

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su a45a825) | Prove di discriminazione |
|---|---|---|---|---|---|
| G5-01 | Critica | Corretto | `scambio.esporta` in una transazione (`@dominio.atomica`): istantanea coerente. Barriera `dominio.transazione_verificata` in `_applica_atomico`: se il file introduce violazioni nuove di `valida_integrita`, non si applica nulla; le violazioni preesistenti non bloccano | `test_g5_01_esportazione_istantanea`, `test_g5_01_fusione_non_lascia_scadenze_invalide`, `test_g5_01_barriera_non_blocca_per_errori_preesistenti` | G5-01-esporta, G5-01-barriera, G5-01-preesistenti |
| G5-02 | Alta | Corretto | `_id()` valida l'UUID4 di ogni record ricevuto (compiti, stati, attività, giorni, punti); `_leggi_documento` valida l'id dell'installazione mittente | `test_g5_02_uuid_tutor_nello_scambio` (4 gruppi), `test_g5_02_uuid_giorni_nello_scambio`, `test_g5_02_installazione_mittente` | G5-02-id, G5-02-giorni, G5-02-installazione |
| G5-03 | Critica | Corretto | `carica_documento` rifiuta il PDF senza pagine e rimuove la copia appena fatta | `test_g5_03_pdf_senza_pagine` | G5-03 |
| G5-04 | Media | Corretto | `_estrai_docx` salta la cella ripetuta per identità dell'elemento XML (`_tc`), non per testo uguale | `test_g5_04_docx_celle_distinte_identiche`; protettivo `test_g5_04_docx_celle_unite` (verde anche prima) | G5-04 |
| G5-05 | Alta | Corretto | `importa_percorso` in una sola transazione (`@dominio.atomica`; `crea_percorso` diventa un SAVEPOINT); tolta la cancellazione compensativa | `test_g5_05_importazione_atomica` | G5-05 |
| G5-06 | Alta | Corretto | `dominio.valida_storia_proprietario`, regola unica usata da `scambio._storia` e da `valida_integrita` (quindi dal ripristino). Stessa forma (§4.2): uno stato con revisione 0 deve essere `da_fare` con `rifdef` 0 | `test_g5_06_storia_senza_revisione_uno`, `test_g5_06_storia_incoerente_in_altri_modi` (2; «proprietario_finale» protettivo), `test_g5_06_stato_mai_impostato_canonico` (2), `test_g5_06_storia_scambio_e_ripristino_stessa_regola` | G5-06-regola, G5-06-integrita, G5-06-scambio, G5-06-stato0 |
| G5-07 | Media | Corretto | Giorni di un mese fuori dall'anno locale e stati di un compito non ancora arrivato contano come `sospesi` (esito `parziale`); messaggio transitorio di «Sincronizza ora» e dell'importazione distingue `parziale` | `test_g5_07_giorni_in_sospeso`, `test_g5_07_stato_di_compito_non_ancora_arrivato_e_in_sospeso`, `test_ui.py::test_g5_07_messaggio_sincronizzazione_parziale` | G5-07-giorni, G5-07-stati, G5-07-ui |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Nessun test sorvegliava il controllo della storia nello scambio.** Togliendo `_storia` la suite restava verde
   (prova G5-06-scambio: «non discrimina» al primo tentativo). Aggiunto
   `test_g5_06_scambio_rifiuta_storia_senza_revisione_uno` (protettivo: verde anche su a45a825).
2. **La barriera maschera i controlli puntuali.** Le prime prove G5-02-id e G5-02-giorni «non discriminavano»: senza
   il controllo dell'UUID il file veniva comunque rifiutato, dalla barriera (seconda difesa, che funziona). I test ora
   esigono il messaggio del controllo dello scambio, così sorvegliano la prima difesa; la barriera ha i suoi test.
   Lo stesso effetto su sei prove dei giri precedenti (R07, G2-01-scambio, G3-02, G3-03-giorni, G4-03,
   G4-03-sequenze), al primo giro completo delle 124 prove (118/124): togliendo il controllo puntuale il test resta
   rosso, ma perché il file intero è rifiutato dalla barriera, non più applicato con il record ignorato o sospeso.
   Per cinque la ragione attesa è stata aggiornata con una nota nel file delle prove (il rosso è la conseguenza
   osservabile della rimozione); per G3-03-giorni il test restava **verde** (esigeva solo un rifiuto qualsiasi): ora
   esige che il rifiuto venga dal controllo dello scambio, non dalla barriera.
3. **Due casi di test che non isolavano la causa** in `test_esporta.py` («giorni» 2019-05 e «febbraio 30» con id
   `g1`/`g2` e istante `x`): il ripristino li rifiutava per tre motivi insieme, quindi il test sarebbe rimasto verde
   anche senza il controllo sul mese. Ora id e istante sono validi e il test esige il mese nel messaggio.
4. **Due test con dati di prova non validi** in `test_scambio.py` (id `falso-punto-0001`, `gx`): con G5-02 sarebbero
   stati rifiutati per l'id, non per l'autore o il mese che volevano sorvegliare. Id resi validi.
5. Messaggio dell'importazione: anche «Percorso importato dal collega» diceva riuscita piena con aggiornamenti in
   sospeso; ora dice quanti sono.

## Numeri

- Suite: 278 test verdi su Linux (255 + 23 nuovi). Sequenze multiple con 80 semi: verdi (la barriera non rifiuta
  nessuna sequenza ammessa).
- Prove di discriminazione: 124 (108 + 16), esito nella sezione di STATO.
- Costo della barriera: `valida_integrita` 3,2 ms (4 percorsi, 96 compiti, 240 attività, 120 punti), due chiamate per
  sincronizzazione.

## Non eseguito

- Collaudo di livello C (H10, H11 nuove righe): a carico del committente.
- CI su Windows e macOS del nuovo commit: dopo il push (sezione di STATO).
