# Rimediazione del giro 27 di audit

Base congelata: commit `4905921` (codice di `4a6b7ca`). I test rossi sono stati eseguiti su `8fa039c`, che registra
soltanto il pacchetto del giro 27 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto).

Rilievi ricevuti: 4 (Critici 1, Alti 3). Accettati: 4. Scartati: 0. Rimandati: 0.

Decisioni del committente:
- Nessuna nuova decisione necessaria: sono correzioni tecniche (D-061).
- Resta da sottoporre al committente l'invariante sulle operazioni asincrone, riproposta dal revisore anche in questo
  giro.
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato. Il revisore ha confrontato tutti i 177 file del pacchetto.
- **E10:** tutti e quattro i rilievi sono riprodotti con test rossi sul codice di 4a6b7ca (`ROSSO_SU_8fa039c.txt`,
  worktree separato: 6 falliti). Due dei sei test sono miei: uno per G27-03 nella stessa vista, uno per la stessa forma
  nella checklist.
- **Responsabilità:** tutti e quattro sono difetti delle mie protezioni trasversali del giro 26 (D-060):
  - G27-01 e G27-04 vengono dalla chiave di deduplicazione;
  - G27-02 viene dal segnale di bozza, limitato ai moduli;
  - G27-03 viene dalle ricostruzioni dopo una scrittura, che non guardavano il contesto. Questa la D-060 non l'aveva
    toccata, e così il difetto è rimasto.
- **Indicazione strutturale accolta:** l'identità di una richiesta HTTP non è l'identità dell'operazione dell'utente.
  Un file conta per identità dell'oggetto. Le richieste senza contenuto non si accorpano. Una scrittura porta con sé
  il proprio contesto (vista, percorso, generazione, revisione, ambito) e alla risposta ridisegna solo se quel
  contesto vale ancora.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 8fa039c) | Prove di discriminazione |
|---|---|---|---|---|---|
| G27-01 | Critica | Corretto | Nella chiave di `api()` un file è identificato dall'oggetto scelto (`WeakMap` → `idFile`), non da nome, dimensione e data | `test_ui.py::test_g27_01_file_diversi_con_metadati_uguali_si_caricano_entrambi` | G27-01 |
| G27-02 | Alta | Corretto | Ogni `input`, `textarea` o `select` modificato nella vista entra nell'insieme `campiModificati`, anche fuori da un modulo. Esclusi i controlli `data-non-bozza` (filtri dello scadenzario, stato del compito). Il segnale tiene conto solo dei campi ancora presenti | `test_ui.py::test_g27_02_risposta_a_un_punto_resiste_alla_sincronizzazione` | G27-02 |
| G27-03 | Alta | Corretto | `contestoScrittura(ambito)` al clic, `aggiornaDopoScrittura(c)` alla risposta. Si ridisegna solo con stessa vista, nessuna battitura dopo il clic e nessun campo modificato fuori dall'ambito. Altrimenti si avvisa e il modulo salvato si svuota. Applicato a ogni scrittura che ridisegnava la vista: ore, giorni, documenti, punti, compiti, condivisione, assistente, chiavi | `test_ui.py::test_g27_03_scrittura_tardiva_non_cancella_la_bozza_in_un_altro_percorso`, `…_non_cancella_la_risposta_in_un_altro_punto` | G27-03, -punto, -svuota |
| G27-04 | Alta | Corretto | Nessuna richiesta senza contenuto viene accorpata (`corpo === undefined` → nessuna chiave) | `test_ui.py::test_g27_04_seconda_sincronizzazione_parte_davvero` | G27-04 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Checklist dei documenti:** salvare una voce (file, «non disponibile», «non pertinente») ridisegnava tutte le voci
   e cancellava il motivo che si stava scrivendo in un'altra. Ora si ridisegna solo la voce salvata. Test
   `test_g27_03_checklist_salva_una_voce_senza_cancellare_le_altre` (rosso su 8fa039c), prova G27-03-checklist.
   Vale anche al passo 5 della procedura guidata, che usa la stessa checklist.
2. **Stessa vista, due campi:** salvare un punto aperto cancellava la risposta in corso a un altro punto. Il revisore
   aveva riprodotto solo il caso fra due percorsi. Coperto con l'ambito della scrittura (test e prova
   G27-03-punto).
3. **Altre richieste senza contenuto** (conclusione dell'avvio, sincronizzazione manuale): coperte dalla stessa
   regola di G27-04.
4. **Proposte dell'assistente:** se ne mostra una alla volta, e approvarla sostituisce solo la propria scheda. Non
   ci sono altri campi da proteggere: nessuna modifica.

## Test esistenti modificati

- Nessuno.

## Prove di discriminazione ritirate o riposizionate

- **G26-03-segno** riposizionata: il segnale di bozza ora nasce dall'insieme dei campi modificati.
- **G27-03:** nel caso fra due percorsi le tre difese si sovrappongono (contesto, revisione, campi fuori
  dall'ambito). Si perturbano insieme, tornando alla ricostruzione incondizionata; la nota è nel JSON. La difesa dei
  campi fuori dall'ambito è sorvegliata da sola da G27-03-punto.
- **Controllo della revisione da solo** (l'utente scrive nello stesso modulo dopo il clic): nessuna prova dedicata.
  Dichiarato qui come non sorvegliato da solo.
- **Incidente durante l'esecuzione:** ho interrotto a metà una prima esecuzione completa delle prove, per aggiungere
  la correzione della checklist. L'interruzione ha lasciato `app.js` con la perturbazione della prova C13-ui. L'ho
  ripristinata: l'impronta è tornata identica a quella registrata, `14548a72…`. Poi ho rieseguito da capo suite e
  prove.
- Totale: 392 prove (385 + 7 nuove).

## Numeri

- Suite: 1164 test verdi su Linux (1158 + 6 in `tests/test_ui.py`).
- Prove di discriminazione: 392, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- **Nuovo:** quando una scrittura termina mentre ci sono campi in compilazione, la vista non mostra subito il dato
  salvato (lo dice il messaggio). Si vede dopo aver salvato il resto o riaprendo la sezione.
- **Nuovo:** due «Sincronizza ora» premuti di seguito inviano ora due richieste. La pubblicazione del file è già
  serializzata sul server (G6-01). La coda di sincronizzazione per percorso suggerita dal revisore non è stata
  introdotta.
- Invariato: il blocco del doppio invio vale solo mentre la prima richiesta è in corso.

## Non eseguito

- Test su macOS per questo commit: dipende dalla disponibilità dei runner della CI. L'esito è in
  `LAVORI/CI_EVIDENZE.md`.
- Collaudo di livello C (H22 compresa): da eseguire a cura del committente.
