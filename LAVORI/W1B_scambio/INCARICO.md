# Incarico W1B — Condivisione tramite file di scambio

Leggi prima `LAVORI/REGOLE_COMUNI.md` e il §4 di `docs/CONTRATTO_DATI.md` (formato del file).

## File tuoi (esclusivi)
- `tutorprova/scambio.py`
- `tests/test_scambio.py`
- `LAVORI/W1B_scambio/`

## Mandato
Due installazioni (una tutor, una neoassunto), ciascuna con il proprio archivio SQLite, condividono
lo stato tramite una cartella condivisa (Drive/OneDrive, sincronizzata dal sistema: il programma
vede solo una cartella locale). Ogni installazione scrive **solo** il proprio file
`<percorso_id>__<ruolo>.tpx.json` e legge quello dell'altro ruolo.

Funzioni:
- `esporta(a, percorso_id) -> dict` — costruisce il documento di scambio con i soli dati di cui il
  ruolo dell'installazione è autorevole:
  - `percorso`: i campi condivisi (`dominio.CAMPI_PERCORSO_CONDIVISI`, + id, creato_da, rev) solo se `creato_da` = ruolo; `cartella_scambio` **mai** (è locale);
  - `compiti_definiti`: compiti con `creato_da` = ruolo, con tutti i campi di definizione, `codice_modello`, `origine`, `creato_da`, `ordine`, `rev_definizione`, `eliminato`;
  - `stati`: per ogni compito (di chiunque) `{id, stato_<ruolo>, rev_stato_<ruolo>}` del proprio ruolo;
  - `attivita`: attività orarie con `registrata_da` = ruolo (incluse le eliminate, con flag e rev);
  - `giorni`: solo se ruolo = neoassunto;
  - `punti_aperti`: con `creato_da` = ruolo.
  - intestazione come da contratto §4; `sha256` = sha256 esadecimale di `json.dumps(dati, sort_keys=True, ensure_ascii=False, separators=(",",":"))` codificato UTF-8.
- `scrivi(a, percorso_id, cartella: Path | None = None) -> Path` — cartella di default = `percorso.cartella_scambio` (se assente: `ErroreDominio` leggibile). Scrittura **atomica**: file temporaneo nella stessa cartella + `os.replace` (C18). Su Windows `os.replace` può fallire se il file è aperto da un sincronizzatore: riprova fino a 5 volte con attesa breve, poi errore leggibile.
- `leggi_e_applica(a, percorso_id, cartella=None) -> dict` — legge il file dell'**altro** ruolo; se manca restituisce `{"esito": "assente", ...}` senza errore. Verifiche prima di applicare qualunque cosa (I8, C14): JSON valido, `schema == "tutorprova.scambio/1"`, `percorso_id` uguale, `ruolo` = altro ruolo, sha256 corrispondente. Ogni violazione → `ErroreDominio` con messaggio che dice quale controllo è fallito, e **nessuna modifica** all'archivio.
  - Se il percorso non esiste localmente (es. il neoassunto riceve il primo file dal tutor): esiste anche `importa_percorso(a, cartella, file) -> dict` che crea il percorso locale con lo stesso id, `creato_da` dell'altro, **senza** istanziare il modello nazionale (`dominio.crea_percorso(..., id_percorso=..., con_modello=False)` — attenzione: `crea_percorso` imposta `creato_da` = ruolo locale; tu poi aggiorni `creato_da` e i campi con una UPDATE diretta dentro una transazione) e poi applica il file.
  - Regole di fusione (C15, C16, C17), tutto in una sola transazione:
    - percorso: applica i campi condivisi se `rev` remoto > `rev` locale e `creato_da` remoto = ruolo remoto;
    - compiti_definiti: inserisci se assente; se presente aggiorna i campi di definizione se `rev_definizione` remoto > locale; **mai** compiti con `creato_da` = ruolo locale;
    - stati: aggiorna `stato_<ruolo remoto>` se `rev_stato_<ruolo remoto>` remoto > locale; se il compito non esiste ancora localmente, memorizza lo stato in sospeso? NO: lo stesso file contiene già la definizione se il compito è suo; se il compito è del ruolo locale e non esiste localmente, ignoralo e conta un avviso;
    - attività, giorni, punti aperti: stessa regola con `rev`, solo record del ruolo remoto;
    - mai sovrascrivere dati del ruolo locale (C17).
  - Restituisce un riepilogo `{"esito": "applicato", "inseriti": n, "aggiornati": n, "ignorati": n, "avvisi": [...], "scritto_il": ...}`.
- `sincronizza(a, percorso_id) -> dict` = `leggi_e_applica` poi `scrivi`.

## Criteri da soddisfare
C14, C15, C16, C17, C18. Il test di convergenza (C16) usa due archivi distinti (uno tutor, uno
neoassunto) in tmp_path, una cartella condivisa in tmp_path, e confronta lo stato finale dei
compiti (definizioni + entrambi gli stati) con le due sequenze di scambio possibili; includi
modifiche concorrenti su entrambi i lati prima dello scambio.
Per C18 il test deve dimostrare che durante la scrittura il nome finale non contiene mai un file
parziale (ad esempio intercettando `os.replace` con monkeypatch e verificando che il contenuto
sia scritto su un nome temporaneo diverso dal finale).

## Criterio di completamento
- I 2 file esistono; suite completa verde dalla radice.
- Prove di discriminazione per C14–C18 riportate in ESITO.md.
- `LAVORI/W1B_scambio/` contiene esattamente `INCARICO.md`, `ESITO.md` e, solo se servito, `BLOCCHI.md`.
