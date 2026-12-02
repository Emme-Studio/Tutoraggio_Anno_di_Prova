# Contratto dei dati — versione 27

> v27 (02/12/2026): D-077 e D-078, decisioni del committente. Nuova invariante I13 (nessuna risposta asincrona
> cancella o sostituisce ciò che l'utente ha inserito dopo l'avvio dell'operazione); una nuova attività oraria ha una
> data dell'anno scolastico del percorso. Modifiche marcate «(v27)».
> v26 (01/12/2026): D-059, correzioni del giro di audit 25: il documento di una citazione si cerca solo nel percorso
> della proposta; la richiesta all'assistente porta il servizio di destinazione visto dall'utente. Modifiche marcate
> «(v26)».
> v25 (01/12/2026): D-058, decisione del committente (verdetto solo in negativo): il programma non dichiara mai che
> una citazione dell'assistente è nel documento. Modifiche marcate «(v25)».
> v24 (01/12/2026): D-057, correzioni del giro di audit 24: la motivazione della deroga si può dare con il cambio
> d'anno di un percorso (dato locale). Le altre correzioni del giro riguardano l'interfaccia e non i dati. Modifiche
> marcate «(v24)».
> v23 (01/12/2026): D-056, correzioni del giro di audit 23: anni e mesi con le sole cifre 0-9; nome di chi crea il
> percorso obbligatorio (dal profilo se manca); scadenze prima del 1° marzo 1900 esportate in Excel come testo;
> correzione della formulazione v22 sui messaggi dei servizi AI. Modifiche marcate «(v23)».
> v22 (01/12/2026): D-055, correzioni del giro di audit 22: D-054 vale per ogni canale (natura riservata mai
> assegnata creando o modificando un compito); estensione del nome originale con regola unica, coerente col formato
> del file; codici di blocco dei servizi mostrati solo in forma chiusa. Modifiche marcate «(v22)».
> v21 (01/12/2026): D-054, applicazione della decisione del committente D-050 dopo i giri 18–21: le date proposte
> dall'assistente sono sempre «inserite dall'utente»; avvisi dell'estrazione conservati (schema 3); caratteri di
> controllo del documento neutralizzati; testo leggibile con regola unica; niente anni a due cifre. Modifiche marcate
> «(v21)».
> v20 (01/12/2026): allineato alle correzioni del giro di audit 20 (D-053: segmenti alterati non citabili, risposte
> dei servizi senza elementi saltati). Modifiche marcate «(v20)».
> v19 (01/12/2026): allineato alle correzioni del giro di audit 19 (D-052: formattazione che cambia il valore o la
> visibilità, cancellazioni dichiarate nelle proprietà di righe e celle). Modifiche marcate «(v19)».
> v18 (01/12/2026): allineato alle correzioni del giro di audit 18 (D-051: blocchi classificati come i paragrafi,
> una selezione sola delle alternative di compatibilità). Modifiche marcate «(v18)».
> v17 (01/12/2026): allineato alle correzioni del giro di audit 17 (D-049: estrazione dei Word con regola unica
> delle esclusioni, segnaposto invece di omissioni, controllo nei due sensi, solo intestazioni attive). Modifiche
> marcate «(v17)».
> v16 (01/12/2026): allineato alle correzioni del giro di audit 16 (D-048: testo dei Word senza buchi, legami
> numerici di qualunque lunghezza). Modifiche marcate «(v16)».
> v15 (01/12/2026): allineato alle correzioni del giro di audit 15 (D-047: confini della citazione come regola,
> scrittura nella cartella di scambio solo sul proprio nome). Modifiche marcate «(v15)».
> v14 (01/12/2026): allineato alle correzioni del giro di audit 14 (D-046: citazioni come unità intere, solo
> equivalenze tipografiche, nessun incremento oltre il massimo delle revisioni e degli ordini). Modifiche marcate
> «(v14)».
> v13 (01/12/2026): allineato alle correzioni del giro di audit 13 (D-045: citazioni senza equivalenze che cambiano
> il senso, interi nei limiti di SQLite con la regola unica, riverifica a ogni decisione, ore mostrate coerenti).
> Modifiche marcate «(v13)».
> v12 (01/12/2026): allineato alle correzioni del giro di audit 12 (D-044: verifica attuale delle proposte in attesa,
> numeri e natura della scadenza, date dell'interfaccia). Modifiche marcate «(v12)».
> v11 (01/12/2026): allineato alle correzioni del giro di audit 11 (D-043: proposte valide per tipo in creazione,
> approvazione e ripristino; chiusura dell'archivio dopo le operazioni dell'assistente). Modifiche marcate «(v11)».
> v10 (01/12/2026): allineato alle correzioni del giro di audit 10 (D-042: strutture annidate, revisioni e istanti,
> ingressi e risposte dell'assistente, atomicità delle proposte). Modifiche marcate «(v10)».
> v9 (30/11/2026): allineato alle correzioni del giro di audit 9 (D-041: ogni campo, ogni canale, solo valori del
> suo tipo). Modifiche marcate «(v9)».
> v8 (30/11/2026): allineato alle correzioni del giro di audit 8 (D-040: la stessa proprietà su tutti i canali).
> Modifiche marcate «(v8)».
> v7 (30/11/2026): allineato alle correzioni del giro di audit 7 (D-039: nessun esito positivo senza la proprietà
> vera). Modifiche marcate «(v7)».
> v6 (30/11/2026): allineato alle correzioni del giro di audit 6 (D-038: operazioni complete e relazioni).
> Modifiche marcate «(v6)».
> v5 (30/11/2026): allineato alle correzioni del giro di audit 5 (D-037: composizioni consolidate). Modifiche
> marcate «(v5)».
> v4 (30/11/2026): allineato alle correzioni del giro di audit 4 (D-035 e atomicità). Modifiche marcate «(v4)».
> v3 (30/11/2026): allineato alle correzioni del giro di audit 3 (D-030, D-031). Modifiche marcate «(v3)».
> v2 (30/11/2026): allineato alle correzioni dei giri di audit 1 e 2 (D-022…D-028). Le modifiche rispetto alla
> v1 sono marcate «(v2)».

> Tipo di documento: **decisione presa** (§3.6). Ogni modifica incrementa la versione e va nel
> registro `docs/DECISIONI.md`. Nome del programma provvisorio: costante `APP_NAME` in
> `tutorprova/__init__.py`, unico punto in cui compare.

## 0. Ambito

Programma locale per organizzare l'anno di formazione e prova (DM 226/2022) dal punto di vista
di **due ruoli**: docente **tutor** e docente **neoassunto** (in prova). Ogni installazione
appartiene a **una persona con un ruolo**. Un tutor può seguire fino a tre neoassunti
(DM 226/2022 art. 12 c. 1): quindi un'installazione tutor può contenere più **percorsi**;
un'installazione neoassunto ne contiene uno.

Il programma è **generico**: non contiene dati di alcuna scuola. Il modello nazionale contiene
solo regole del DM 226/2022; tutto ciò che è della singola scuola (date, indirizzi, moduli) viene
dai documenti caricati dall'utente o da lui inserito.

## 1. Entità

### 1.1 Profilo (uno per installazione)
| campo | tipo | vincoli |
|---|---|---|
| ruolo | `tutor` \| `neoassunto` | obbligatorio, immutabile dopo il primo avvio (cambiarlo = nuova installazione) |
| nome | testo | obbligatorio, non vuoto |
| id_installazione | uuid4 | generato al primo avvio, immutabile |

### 1.2 Percorso
| campo | tipo | vincoli |
|---|---|---|
| id | uuid4 | condiviso fra le due installazioni (lo crea chi avvia, l'altro lo importa dal file di scambio). (v3) Sempre in forma canonica (minuscolo, con trattini), verificata su creazione, importazione, file di scambio e ripristino: entra nel nome dei file di scambio |
| anno_scolastico | testo `AAAA/AA` | es. `2026/27`; (v23) solo cifre 0-9, `[0-9]{4}/[0-9]{2}` per intero (come il vincolo SQLite), secondo = (primo+1) mod 100 |
| scuola | testo | libero |
| nome_tutor, nome_neoassunto | testo | almeno quello del proprio ruolo: (v23) alla creazione, se manca, si prende dal profilo; chi ha creato il percorso non può svuotarlo. Percorsi di archivi, backup o file di scambio precedenti con il nome vuoto restano validi (il controllo d'integrità non lo richiede) |
| tipo_posto | `comune` \| `sostegno` | obbligatorio: sceglie i moduli pertinenti |
| classe_concorso | testo | facoltativo |
| motivazione_deroga | testo | (v2) obbligatoria per il quarto percorso e successivi dello **stesso anno scolastico** di un tutor (art. 12 c. 1: "salvo motivata impossibilità"); locale, non scambiata |
| data_presa_servizio | data | facoltativa; se presente genera la scadenza **stimata** del bilancio iniziale (art. 5 c. 1-2: entro il secondo mese) |
| percentuale_orario | intero 1..100 | default 100; riduce proporzionalmente 180/120 giorni (art. 3 c. 4) |
| cartella_scambio | percorso | facoltativa; senza, la condivisione è spenta (dichiarato in UI) |

### 1.3 Compito
| campo | tipo | vincoli |
|---|---|---|
| id | uuid4 | |
| percorso_id | uuid | esistente |
| fase | enum | `avvio`, `bilancio_patto`, `peer_to_peer`, `formazione`, `consegne_finali`, `valutazione` |
| titolo | testo | non vuoto |
| descrizione | testo | |
| proprietario | enum | `tutor`, `neoassunto`, `entrambi`, `scuola` |
| scadenza | data o nulla | nulla = "non indicata nei documenti" (mai inventata) |
| natura_scadenza | enum | `documento` (letta in un documento), `norma` (dal DM), `stimata` (calcolata dal programma), `utente` (inserita a mano), `nessuna` — **contrassegno nel dato** (§3.4) |
| fonte | testo | obbligatorio e non vuoto: articolo di norma, documento+pagina, oppure `inserito da <ruolo>` |
| origine | enum | `modello_nazionale`, `utente`, `ai_approvato` |
| creato_da | `tutor` \| `neoassunto` | ruolo dell'installazione che l'ha creato |
| stato_tutor | enum `da_fare`,`in_corso`,`fatto`,`non_applicabile` | significativo se proprietario ∈ {tutor, entrambi, scuola} |
| stato_neoassunto | stesso enum | significativo se proprietario ∈ {neoassunto, entrambi} |
| consegna_a, note | testo | |
| documento_tipo | enum tipo documento o nulla | modulo/documento da usare |
| ore | decimale ≥ 0 o nulla | ore formative associate, se pertinente |
| rev_definizione | intero ≥ 1 | incrementato a ogni modifica dei campi di definizione |
| rev_stato_tutor, rev_stato_neoassunto | intero ≥ 0 | incrementati a ogni cambio dello stato corrispondente |
| aggiornato_il | timestamp UTC ISO-8601 | |

**Stato complessivo** (derivato, mai salvato): per `tutor`/`scuola` = stato_tutor; per
`neoassunto` = stato_neoassunto; per `entrambi` = `fatto` solo se entrambi `fatto`,
`non_applicabile` solo se entrambi `non_applicabile`, `da_fare` se entrambi `da_fare`,
altrimenti `in_corso`.

### 1.4 Attività oraria
`id, percorso_id, categoria (incontri|laboratori|peer_to_peer|online), data, ore (decimale >0, ≤ 12), descrizione, registrata_da`.
(v27, D-078) **Inserimento:** la data di una nuova attività appartiene all'anno scolastico del percorso
(1° settembre AAAA – 31 agosto AAAA+1, `dominio.data_nell_anno`); altrimenti l'inserimento si rifiuta con il motivo.
**Dati già presenti:** un'attività fuori dall'anno che arriva dallo scambio o dal ripristino, o che resta fuori dopo un
cambio d'anno del percorso, non si rifiuta e non blocca il cambio d'anno: non concorre alle soglie e il contatore la
segnala (D-075).

### 1.5 Giorni di servizio
`id, percorso_id, mese (AAAA-MM), giorni_servizio (interi, 0..giorni del mese), giorni_didattici (interi, 0..giorni_servizio), eliminato (0/1, v3), registrata_da = neoassunto`.
(v2/v3) Il mese di un giorno non eliminato appartiene all'anno scolastico del percorso (settembre AAAA – agosto
AAAA+1). Regole uniche (`dominio.valida_giorni`, `dominio.mese_nell_anno`) per inserimento, scambio e ripristino.
(v3, D-030 — sostituisce D-029) L'anno scolastico di un percorso **non cambia** finché esistono giorni non
eliminati di mesi estranei al nuovo anno, sia nella modifica locale sia nel cambio ricevuto dallo scambio (che resta
in sospeso con un avviso). Il neoassunto può eliminare un mese: l'eliminazione è un contrassegno con revisione e
arriva anche al tutor. Soglie: 180 e 120 × percentuale_orario/100, arrotondate per eccesso (scelta dichiarata: D-012).

### 1.6 Documento
`id, percorso_id, tipo, nome_originale, sha256, byte, pagine (nulla per Word, testo e Markdown: niente pagine fisse — v2), caricato_il, caricato_da, file_interno (v2: sempre dentro `documenti/`, senza `..`; v9, D-041: sempre
`documenti/<id del documento>_<nome>` con nome di sole lettere, cifre, `.`, `_`, `-`: due documenti non possono
condividere un file, e l'eliminazione rifiuta se lo trova condiviso)` (copia nella cartella dati del programma; l'originale dell'utente non viene mai modificato). Testo estratto in cache con `pagine_estratte / pagine_totali` (copertura dichiarata).

Tipi documento (checklist di avvio, §4): `decreto_nomina`, `ptof`, `regolamento_istituto`,
`codice_comportamento`, `modulo_bilancio`, `modulo_patto`, `registro_peer`,
`griglia_osservazione`, `relazione_finale_tutor`, `circolare_altro`, `programmazione_annuale`,
`curriculum`.

Checklist (v2): esito `caricato` | `non_disponibile` (nota obbligatoria: a chi chiederlo) | `non_pertinente`
(nota obbligatoria se il documento è obbligatorio: il motivo). Regole anche come vincoli del database.

### 1.7 Punto aperto
`id, percorso_id, domanda, cosa_dicono_documenti, a_chi_chiedere, risposta, stato (aperto|chiuso), creato_da`.

### 1.8 Proposta AI
`id, percorso_id, subagente, tipo (nuovo_compito|punto_aperto|risposta), contenuto (JSON), citazione {documento_id, pagina, testo}, verifica_citazione (trovata|non_trovata|assente), stato (in_attesa|approvata|rifiutata), creata_il, decisa_il`.

## 2. Invarianti (ciascuna ha un test)

- **I1 — Nessuna data inventata.** Una scadenza non nulla ha `natura_scadenza ≠ nessuna`; una
  scadenza nulla ha `natura_scadenza = nessuna`.
- **I2 — Fonte obbligatoria.** `fonte` non vuota per ogni compito.
- **I3 — Proprietà degli stati.** Un'installazione con ruolo R modifica solo `stato_R`, e solo se
  il proprietario del compito lo consente (tabella §3). Ogni altro tentativo è rifiutato **con
  messaggio** (§4.5 della disciplina), mai ignorato. (v3) I3 riguarda chi può *cambiare* uno stato: lo stato
  conservato di un ruolo che non è (più) proprietario — per esempio dopo un cambio di proprietario — resta com'era
  ed è ignorato dai calcoli (`stato_complessivo`); il ripristino verifica che sia uno stato ammesso.
  (v4, D-035) Ogni stato impostato porta `rifdef_stato_R`, la revisione della definizione sotto cui è stato
  impostato; `storia_proprietario` registra il proprietario per revisione (la scrive il creatore e la trasmette).
  Nello scambio e nel ripristino uno stato vale se il ruolo poteva aggiornarlo **con il proprietario di quella
  revisione**: così le copie convergono in qualunque ordine di sincronizzazione e il controllo resta.
- **I4 — Proprietà delle definizioni.** I campi di definizione (titolo, descrizione, fase,
  proprietario, scadenza, natura_scadenza, fonte, consegna_a, note, documento_tipo, ore) li
  modifica solo l'installazione `creato_da`. I compiti del modello nazionale hanno
  `creato_da` = ruolo di chi ha creato il percorso; l'altro li riceve via scambio.
- **I5 — Proprietà delle attività orarie.** `peer_to_peer` le registra il tutor; `incontri`,
  `laboratori`, `online` il neoassunto. Giorni di servizio: solo il neoassunto.
- **I6 — Proposte AI.** Nessuna proposta diventa dato senza approvazione esplicita, una per una.
  Una proposta approvata con `verifica_citazione ≠ trovata` produce un compito la cui fonte
  contiene il contrassegno `[citazione non verificata]`.
  (v25, D-058) Con `verifica_citazione = trovata` la fonte contiene il contrassegno
  `[riferimento indicato dall'assistente, da controllare sull'originale]`: nessuna fonte presenta una citazione come
  verificata. Il valore `trovata` resta nei dati (compatibilità) con il significato «il brano compare nel testo letto
  dal programma», non «il brano è nel documento»; l'interfaccia non mostra mai «trovata» e la nota di un brano
  presente in un'altra pagina parla del testo letto dal programma.
  (v26, D-059) Il documento di una citazione si risolve solo fra i documenti del percorso della proposta
  (`proposte.documento_citato`): uno di un altro percorso è «documento non identificato» e il suo nome non compare
  nella proposta, nell'elenco dell'API né nella fonte. Una richiesta al coordinatore dall'API porta `servizio_atteso`
  (il servizio che l'utente vede); se diverso da quello delle impostazioni non parte nessuna chiamata (409).
- **I7 — Documenti originali intatti.** Il programma non scrive mai nel percorso del file scelto
  dall'utente; lavora su una copia con sha256 verificato dopo la copia.
- **I8 — Integrità dello scambio.** Un file di scambio con hash non corrispondente, schema
  sconosciuto o percorso diverso viene rifiutato con messaggio; nessun dato parziale viene
  applicato.
- **I10 — (v2) Stesse regole su ogni canale.** Interfaccia, API, file di scambio, ripristino di backup, approvazione
  delle proposte AI e aggiornamento del percorso applicano le stesse regole; il ripristino si conferma solo se
  `dominio.valida_integrita` non trova violazioni. Dove possibile le regole sono vincoli CHECK (schema v2).
  (v3) Ogni regola esiste una volta sola in `dominio` (`normalizza_percorso`, `controlla_limite_percorsi`,
  `controlla_cambio_anno`, `valida_giorni`, `valida_attivita`, `valida_uuid4`) ed è chiamata da tutti i canali.
  Vale anche l'inverso: **ogni archivio raggiungibile con operazioni ammesse supera `valida_integrita` e il suo
  backup si ripristina identico** (test di composizione). Nel ripristino i tipi dei valori JSON si controllano
  prima dell'inserimento (niente booleani al posto di interi, niente decimali dove servono interi).
  (v4) **Atomicità:** ogni operazione che controlla una precondizione e poi scrive si esegue tutta in una
  transazione (decoratore `dominio.atomica`; l'eliminazione di un documento tiene il blocco dell'archivio anche
  durante lo spostamento del file); il backup legge tutte le tabelle nella stessa transazione. Le scadenze che il
  programma calcola dal percorso (31 agosto, termine previsto dall'art. 14, comma 6, del DM 226/2022, con natura
  «norma»; secondo mese con natura «stimata») corrispondono sempre al percorso:
  nello scambio una definizione che non corrisponde resta in sospeso con il cambio d'anno. Ogni entità persistente
  ha il suo controllo nel ripristino (identificativi UUID4, istanti ISO, JSON delle proposte, documenti, punti).
  (v5, D-037) **Composizioni:** anche le operazioni composte sono una sola transazione: l'esportazione del file di
  scambio (istantanea coerente) e l'importazione iniziale (creazione del percorso e fusione insieme). Scambio e
  importazione passano da una barriera di consolidamento: se il file lascerebbe l'archivio con violazioni nuove di
  `valida_integrita`, non si applica nulla. Le regole uniche comprendono gli identificativi di ogni record ricevuto
  e la storia dei proprietari (`valida_storia_proprietario`: comincia dalla revisione 1, revisioni crescenti fino a
  quella attuale, ultimo proprietario = proprietario della definizione), usata da scambio e ripristino. Uno stato
  con revisione 0 è `da_fare` senza origine. Un documento ha almeno una pagina o pagine non note (PDF senza pagine
  rifiutato). Un aggiornamento che non si può ancora applicare (cambio d'anno, definizione con scadenza calcolata,
  giorni di un mese fuori dall'anno locale, stato di un compito non ancora arrivato) resta **in sospeso** ed è
  contato: l'esito della lettura è `parziale`, mai `applicato`.
  (v6, D-038) **Operazioni complete e relazioni:** la pubblicazione del file di scambio è serializzata (resta
  sempre l'istantanea più recente); le impostazioni si aggiornano con lettura e scrittura indivisibili. Le relazioni
  fra entità valgono come le entità: il testo estratto di un documento ha righe solo dentro le sue pagine
  (`dominio.limite_pagine_testo`), e la verifica delle citazioni considera solo quelle pagine; una voce di checklist
  «caricato» ha almeno un documento di quel tipo. Il nome originale di un documento è quello del file dell'utente.
  (v7, D-039) **Veridicità:** una citazione è «trovata» solo se resta probante dopo ogni normalizzazione; la copertura
  dichiarata al modello e all'utente segue la regola unica delle pagine (niente testo = documento non fornito; pagine
  senza testo elencate). Ogni ingresso dell'API e dello scambio con un tipo JSON inatteso è rifiutato con un messaggio
  (regole uniche anche per i punti aperti: `valida_punto`). Le chiavi API sono ASCII stampabile senza spazi e non
  compaiono mai in messaggi, registro o log. Un'esportazione non perde testo in silenzio.
  (v8, D-040) Una data è un testo AAAA-MM-GG o vuota in ogni canale; i testi dell'utente non hanno caratteri di
  controllo (`dominio.controlla_testo`); le esportazioni conservano i testi come testo (anche «#N/A») o si fermano con
  un messaggio. La descrizione di ciò che si legge di un documento è una sola per tutti i canali. Le chiamate ai
  servizi non seguono redirect.
  (v9, D-041) **Ogni campo, ogni canale:** ogni testo ricevuto passa da `dominio.valida_testo` (testo o assente;
  niente caratteri di controllo, surrogati isolati, U+FFFE, U+FFFF; spazi ai bordi tolti) e il ripristino accetta solo
  testi in quella forma (`testo_canonico`); ogni contrassegno sì/no (`eliminato`, `eliminata`) passa da
  `dominio.valida_flag` (solo 0, 1 o booleano JSON: "false", 2, 1.0 si rifiutano); una data è `AAAA-MM-GG` esatto
  (niente «20261031» né «2026-W44-6»); codice del modello assente o uno dei 24 codici, ordine intero non negativo. Il
  nome originale di un documento è un testo canonico su una riga sola, al massimo 255 caratteri.
  (v10, D-042) **Anche dentro le strutture:** revisioni intere (stati e riferimenti ≥ 0; definizione, percorso e
  record scambiati ≥ 1, `dominio.valida_revisione`); istanti solo nel formato del programma (data e ora ISO con il
  fuso); una proposta AI ha contenuto oggetto con testi ammessi a ogni livello e citazioni con `documento_id` testo
  non vuoto, `pagina` intera ≥ 1, `testo` testo (`dominio.valida_struttura_proposta`, alla creazione e nel ripristino);
  le proposte di una risposta AI si creano tutte o nessuna e con i soli campi dello schema; istruzione, richiesta,
  testo incollato, documenti scelti, nome del modello, cartelle e file degli ingressi dell'assistente e della
  condivisione passano dalle regole uniche; anno scolastico e presa di servizio devono permettere il calcolo delle
  scadenze derivate; una risposta di un servizio di forma inattesa è sempre «risposta inattesa».
  (v11, D-043) **Proposte per tipo e chiusura:** il contenuto di una proposta ha solo i campi del suo tipo
  (`dominio.CAMPI_PROPOSTA`), testi o vuoti dove l'interfaccia mostra un testo, il piano come elenco di
  `{compito_id (UUID4), nota (testo)}`; un esito «trovata» ha la citazione. La regola vale in creazione,
  approvazione e ripristino. Nell'approvazione si modificano solo i campi dell'editor (`proposte.MODIFICABILI`).
  Ogni archivio prodotto dalle operazioni dell'assistente (importazione, approvazione con e senza modifiche,
  rifiuto, coordinatore) supera `valida_integrita` e il suo backup si ripristina identico. Il calendario esporta ogni
  data ammessa (anni a quattro cifre; per il 31/12/9999 evento senza DTEND, RFC 5545 §3.6.1).
  (v12, D-044) Una proposta in attesa si presenta con l'esito della verifica della citazione calcolato al momento
  della lettura (l'esito salvato resta quello della creazione e si aggiorna alla decisione; la lettura non scrive). Un
  numero non rappresentabile (per esempio un intero di 400 cifre) si rifiuta con un messaggio. La natura della
  scadenza è un testo dell'elenco oppure assente/vuota (allora vale il predefinito); nessun altro tipo. L'interfaccia
  converte le date con la stessa regola del dominio (anni 0001–9999, quattro cifre).
  (v13, D-045) Una citazione è «trovata» solo se compare nella pagina dopo una normalizzazione che non cambia il
  senso (forma Unicode, virgolette e trattini tipografici, maiuscole, spazi, sillabazione di parole a fine riga):
  i trattini non si tolgono mai, la sillabazione non unisce cifre. Le revisioni ricevute da file di scambio e backup
  seguono la stessa regola (`valida_revisione`: intero vero fra il minimo e 2^62); ogni intero che va in SQLite è
  dentro i suoi limiti (ordine, pagina della citazione fino a 100 000). Anche il rifiuto di una proposta riverifica
  e salva l'esito. Le ore mostrate non contraddicono mai la soglia (per difetto sotto, per eccesso oltre).
  (v14, D-046) La citazione deve comparire come unità intera: non come pezzo di una parola o di un numero più
  grande («2 dicembre» non è in «12 dicembre», «1-2 dicembre», «1.2 dicembre»; «12» non è in «-12», «12,5», «12²»).
  Delle equivalenze di compatibilità Unicode valgono solo quelle tipografiche (legature, spazi non separabili,
  larghezza piena), non apici, pedici, frazioni, cifre cerchiate. Nessuna operazione produce una revisione oltre
  2^62 né un ordine oltre il massimo SQLite: al limite l'operazione è rifiutata (409) e l'archivio resta invariato e
  ripristinabile; il controllo d'integrità applica lo stesso massimo a ogni entità con revisione.
  (v15, D-047) Il confine della citazione è una regola, non un elenco: accanto a un estremo alfanumerico c'è solo
  un carattere neutro (spazio, parentesi, virgolette, apostrofo, punteggiatura di frase); un estremo numerico non è
  legato a un'altra cifra da un connettore (qualunque altro simbolo, con o senza spazi) o da punteggiatura senza
  spazi. Vale anche per la data «nel brano». Nella cartella di scambio il programma scrive solo il proprio file, sul
  suo nome nominale: mai attraverso un collegamento simbolico (rifiuto 409 con messaggio), mai aprendo un temporaneo
  già esistente.
  (v16, D-048) Il testo estratto da un Word contiene tutto il testo di ogni paragrafo fuori dalle esclusioni
  dichiarate (revisioni cancellate o spostate, copie di riserva, caselle lette a parte); se resta testo in una
  struttura non riconosciuta, il documento non ha testo (con avviso), mai un testo con buchi. Un estremo numerico
  della citazione non è legato a un'altra cifra da una sequenza di connettori di qualunque lunghezza («1 -- 2»,
  «1 / / 2», «1.-2»), né da punteggiatura senza spazi.
  (v17, D-049) Nel testo estratto da un Word non entra nulla di escluso (revisioni cancellate o spostate, copie
  di riserva: una regola sola per paragrafi, caselle e controllo) e nulla si omette in silenzio: ogni elemento che
  il programma non sa rendere come testo lascia il segnaposto U+FFFC, che separa ciò che ha accanto. Una citazione
  che contiene il segnaposto non è verificata. Entrano solo le intestazioni e i piè di pagina attivi, una volta.
  (v18, D-051) La regola «nulla si omette in silenzio» vale anche per i blocchi: un blocco che il programma non
  sa leggere (contenuto importato, sottodocumento, elemento sconosciuto) lascia una riga con il segnaposto. Delle
  alternative di compatibilità si legge l'unica scelta; se le scelte sono più d'una (o nessuna), il documento non ha
  testo, con avviso.
  (v19, D-052) Il testo estratto conserva la differenza fra testo ordinario e testo in apice, pedice, alzato,
  abbassato o barrato (fra due segnaposto) e non mostra il testo nascosto (segnaposto), con la formattazione diretta
  o ereditata dagli stili. Righe e celle cancellate con le revisioni non entrano.
  (v20, D-053) Nessun segmento con formattazione che ne cambia il valore è evidenza documentale: nel testo estratto
  sta fra i segni U+FFF9 e U+FFFB e la verifica non lo cita mai, né in tutto né in parte. Una risposta di un servizio
  con un elemento che non è un oggetto, o con un blocco di testo scelto senza testo, è rifiutata per intero.
  (v21, D-054) **Sostituisce, per le date proposte dall'assistente, le condizioni di I11 sulla natura «documento»:**
  nessun percorso del programma assegna più la natura «documento»; una data approvata da una proposta ha natura
  «utente», con la citazione e l'esito della verifica nella fonte. Il valore «documento» resta ammesso nei dati già
  esistenti. I caratteri U+FFF9, U+FFFA, U+FFFB del documento diventano U+FFFC (nessun carattere del documento è un
  segno di controllo). Il documento conserva gli avvisi dell'estrazione (`avvisi`, elenco JSON canonico di testi).
  Un testo è «disponibile» se contiene almeno una lettera o una cifra. Un anno a due cifre non rende una data «nel
  brano».
  (v22, D-055) **Nature riservate:** «documento», «norma» e «stimata» le assegna solo il programma (modello
  nazionale, scadenze calcolate dal percorso, archivi precedenti alla v21). Creando un compito (da interfaccia, API o
  proposta) la natura è «utente» o «nessuna»; modificandolo, una natura riservata si conserva solo se resta quella del
  compito con la stessa data (e, per «documento», la stessa fonte). **Estensione:** l'estensione del nome originale di
  un documento (`dominio.estensione_originale`, la regola usata anche dal controllo d'integrità) coincide con quella
  del file caricato; un nome la cui estensione la sanificazione cambierebbe si rifiuta. **Messaggi:** un valore
  ricevuto da un servizio AI entra in un messaggio d'errore solo se è un codice in forma chiusa e non contiene la
  chiave.
  (v24, D-057) **Deroga nel cambio d'anno:** cambiando l'anno scolastico di un percorso si può inviare
  `motivazione_deroga` (dato locale, non scambiato); è quella usata per il limite dei tre neoassunti per anno e, se
  diversa, si salva. Senza cambio d'anno la motivazione inviata non si usa. Senza motivazione, quando il limite la
  chiede, la modifica si rifiuta per intero.
  (v23, D-056) **Correzione della frase precedente**, scritta in v22 più larga della decisione D-055: la regola della
  forma chiusa vale per i campi della risposta che il programma interpreta (come il motivo del blocco di Gemini). La
  descrizione di un errore HTTP del servizio (`error.message`) resta mostrata come dal giro 7: ripulita della chiave,
  su una riga, al massimo 300 caratteri, solo a chi usa il programma e mai scritta nel registro (G7-03), perché dice
  all'utente che cosa correggere (un modello inesistente, una quota esaurita).
- **I12 — (v3) Avvio concluso = obbligatori risolti (D-031).** Dopo il primo avvio l'ultimo file di un documento
  obbligatorio non si elimina finché la voce non è risolta in altro modo (nuovo file, non disponibile con a chi
  chiederlo, non pertinente con il motivo).
- **I13 — (v27, D-077) Nessuna risposta asincrona cancella ciò che l'utente ha inserito dopo l'avvio
  dell'operazione.** Una risposta che arriva dopo (di una scrittura, di una rilettura, di una richiesta all'assistente)
  non può cancellare, sostituire o azzerare dati o testo che l'utente ha inserito o modificato dopo l'avvio di
  quell'operazione. Mezzi nell'interfaccia (D-061…D-076): controlli bloccati per chiave finché l'operazione è in corso,
  con il motivo; riletture ordinate (vale l'ultima avviata); una vista ridisegnata con campi in corso di modifica non
  si sostituisce, si avvisa; un esito che non trova più il suo riquadro diventa un avviso. Non comprende una
  precondizione di revisione nel server (opzione non scelta dal committente).
- **I11 — (v2; v21: D-054) Provenienza delle date AI.** **Da v21 il programma non assegna più la natura `documento`:
  una data proposta dall'assistente è sempre `utente` (vedi sopra).** Regola storica, valida fino a v20: natura `documento` solo se: citazione verificata (riverificata
  all'approvazione su **tutte** le citazioni), data invariata, data presente nel brano e conferma esplicita
  dell'utente che è la scadenza del compito. Altrimenti `utente`.
- **I9 — Fusione idempotente e commutativa.** Applicare lo stesso file di scambio due volte dà lo
  stesso stato; l'ordine in cui due installazioni si scambiano i file non cambia il risultato
  finale.

## 3. Chi modifica che cosa

| proprietario | stato_tutor modificabile da | stato_neoassunto modificabile da |
|---|---|---|
| tutor | tutor | — (non significativo) |
| neoassunto | — | neoassunto |
| entrambi | tutor | neoassunto |
| scuola (segreteria, dirigente) | tutor (D-005) | — |

## 4. File di scambio

Nome: `<percorso_id>__<ruolo>.tpx.json` nella `cartella_scambio`. Contenuto:
```json
{ "schema": "tutorprova.scambio/1", "app_versione": "…", "percorso_id": "…",
  "ruolo": "tutor|neoassunto", "id_installazione": "…", "scritto_il": "…",
  "sha256": "<hash del campo dati serializzato in forma canonica>",
  "dati": { "percorso": {…}, "compiti_definiti": [...], "stati": [...],
            "attivita": [...], "giorni": [...], "punti_aperti": [...] } }
```
Ogni installazione scrive **solo** i dati di cui è autorevole (§2 I3–I5) e legge il file
dell'altro ruolo. Regola di fusione per ogni gruppo di campi: vince la revisione più alta del
**solo** ruolo autorevole; i dati del proprio ruolo non vengono mai sovrascritti dal file altrui.
Scrittura atomica (file temporaneo + rinomina). Lettura: verifica hash prima di applicare.
(v3) L'impronta prova solo che il contenuto non è stato alterato: identificativo (UUID4 canonico) e valori sono
comunque validati con le regole del dominio; un valore impossibile rifiuta l'intero file; un conflitto con i dati
locali (cambio d'anno con mesi estranei, limite dei tre neoassunti) lascia in sospeso solo l'aggiornamento del
percorso, con avviso. Lettura e scrittura avvengono solo dentro la cartella di scambio.
(v4) Anche l'importazione iniziale legge solo dentro la cartella (collegamenti simbolici compresi) e controlla che
il nome del file corrisponda a percorso e ruolo. Ogni definizione di compito porta la sua `storia_proprietario`,
ogni stato il suo `rifdef_stato_R`. Una lettura con aggiornamenti in sospeso ha esito `parziale` (mai presentato
come sincronizzazione riuscita).

## 5. Vietato

- Inviare dati in rete senza un'azione esplicita dell'utente (solo assistente AI con servizio
  scelto da lui, e controllo aggiornamenti: **non presente** nella v1). (v2) Ollama richiede l'avviso privacy
  come gli altri servizi (può usare modelli cloud) ed è ammesso solo su indirizzo di loopback. (v3) Anche il ponte
  copia-incolla mostra l'avviso prima del primo messaggio (il messaggio è fatto per essere incollato in una chat
  esterna); il consenso vale solo come valore booleano `true` per quel servizio.
- Salvare chiavi API in chiaro: si usa il portachiavi del sistema (Gestione credenziali di
  Windows, Portachiavi di macOS); se non disponibile la chiave vale solo per la sessione.
- Ascoltare su interfacce diverse da `127.0.0.1`.
