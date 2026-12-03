# Audit giro 59 — sintesi della risposta di ChatGPT

- **Conversazione:** https://chatgpt.com/c/6b119316-67c4-83ed-af3f-7258ef07b20e
- **Commit esaminato:** `b63f72d`, cioè il codice di `423a5fa` più le evidenze CI. Contratto v27.
- **Risposta:** completa; ho controllato che la lunghezza fosse stabile prima di leggere. Lette le parti che servono
  all'arbitrato (§1–3 e i rilievi). Il testo integrale resta nella conversazione.

## Controlli d'arbitrato preliminari

- **E2: superato** (§1.1 della risposta).
- **E10, verifica dell'autore:**
  - **G59-02 riprodotto a mano.** Con il backend nullo di `keyring` (`keyring.backends.null.Keyring`),
    `imposta_chiave` restituisce `persistente: True` senza avvisi, ma `leggi_chiave` restituisce None: la chiave è
    persa in silenzio.
  - **G59-01 verificato leggendo il codice:** `_kr()` restituisce il modulo `keyring` senza controllare quale backend è
    attivo. Il backend in chiaro (`keyrings.alt`) qui non è installato e non è stato eseguito.
  - **G59-03 verificato leggendo il codice:** se la verifica della chiave precedente fallisce con un errore,
    `_togli_precedente` (giro 58) restituisce «rimasta» e l'avviso lo dichiara come certo.
  - **Test rossi sul commit congelato: non ancora scritti** (vedi «Stato»).

## Verdetto

- **Voto:** 8,0/10 (giro 58: 9,0). **Non ancora pubblicabile.**
- **Rilievi:** 0 Critici, 1 Alto, 1 Medio, 1 Basso; nessuna preferenza. Il revisore li ha riprodotti con test nuovi
  e backend simulati.
- **Gravità dell'Alto:** il revisore la lega alla presenza di un backend non sicuro, e precisa che non è dimostrato
  che gli eseguibili distribuiti ne selezionino uno.

| ID | Gravità | Rilievo (in sintesi) |
|---|---|---|
| G59-01 | Alta (condizionata) | Qualunque backend di `keyring` è accettato come custode della chiave, anche uno che la salva in chiaro su disco (PlaintextKeyring di `keyrings.alt`): C29 non è garantito |
| G59-02 | Media | Un salvataggio senza eccezioni è preso per prova di persistenza: con un backend che non conserva nulla (null) la chiave risulta salvata ma non c'è |
| G59-03 | Bassa (oggettivo) | L'avviso del giro 58 dice che la chiave precedente «è ancora salvata» anche quando il programma non ha potuto accertarlo |

## Stato

- **Non corretto:** il blocco di lavoro si è fermato alle 18:00, come chiesto dal committente. La correzione completa,
  con test rossi, prove e CI, non entrava nel tempo rimasto.
- **Correzione prevista, non applicata:**
  - accettare solo i backend di sistema noti come sicuri (Windows Credential Manager, macOS Keychain, Secret
    Service, KWallet) e rifiutare gli altri: la chiave resta solo in sessione, con l'avviso;
  - dopo `set_password`, rileggere la chiave e dichiararla persistente solo se coincide;
  - distinguere nell'avviso «rimasta» da «non verificabile».
