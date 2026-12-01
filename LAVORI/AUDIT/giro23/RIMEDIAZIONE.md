# Rimediazione del giro 23 di audit

Base congelata: commit `62ec0ab` (codice di `6d81526`, rev28). Revisore: ChatGPT (sforzo Alto). Giro di verifica.
Rilievi ricevuti: 6 (Critici 1, Alti 1, Medi 3, Bassi 1). Accettati: 6. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna nuova necessaria (correzioni tecniche, D-056). Per G23-04 il revisore lasciava
due strade (restringere il codice o dichiarare un'eccezione nel contratto); ho corretto la frase del contratto che io
stesso avevo scritto troppo larga in v22, riportandola alla regola in vigore dal giro 7 (motivo sotto). Restano
aperte, del committente: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (158/158 file; SHA-256, dimensione e CRC dell'archivio).
- **E10:** G23-01, -02, -03, -05, -06 riprodotti con test rossi sul codice di 6d81526 (`ROSSO_SU_467b52c.txt`, in un
  worktree separato di 467b52c con la versione finale dei test nuovi: 14 falliti, 5 passati, elencati sotto).
  G23-01 e G23-02 sono riprodotti **nel browser** (Playwright), allo strato dell'interfaccia: il revisore li aveva
  riprodotti in Node con DOM e HTTP simulati. G23-04: contraddizione verificata leggendo contratto e codice.
- **Indicazione strutturale accolta:** il primo avvio ora distingue «creare» da «correggere» in base allo stato
  persistente (percorso già creato e non concluso), non allo stato della pagina; l'esito della sincronizzazione è
  legato al percorso e alla richiesta che lo hanno prodotto.
- **Responsabilità:** G23-01 e G23-02 sono difetti originari dell'interfaccia (primo avvio e intestazione); G23-03
  originario del giro 10; G23-04 è un errore di formulazione dell'autore nel contratto v22; G23-05 originario
  dell'esportazione; G23-06 originario del dominio.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 467b52c) | Prove di discriminazione |
|---|---|---|---|---|---|
| G23-01 | Critica | Corretto | `app.js`: `percorsoDelWizard()` (percorso corrente non concluso, anche dopo un riavvio); il passo 3 lo precompila e lo corregge con PATCH; senza «Indietro» verso il passo 2 dopo la creazione; secondo invio ignorato durante il primo | `test_ui.py::test_g23_01_indietro_dopo_la_creazione_non_duplica_il_percorso` (rosso: due identificativi), `…_indietro_dopo_un_riavvio` (rosso: «un solo percorso»), `…_doppio_invio_del_passo_3` (aggiunto dopo la prova rossa; discrimina per perturbazione) | G23-01, -riavvio, -doppio |
| G23-02 | Alta | Corretto | `app.js`: `S.syncPer` per percorso; l'esito si registra per il percorso della richiesta e solo se è la sua richiesta più recente; ricarica della vista solo se il percorso è ancora quello selezionato | `test_ui.py::test_g23_02_risposta_tardiva_della_sincronizzazione` (altro percorso, stesso percorso) | G23-02, -percorso |
| G23-03 | Media | Corretto | `dominio`: `_RE_ANNO`, `_RE_MESE`, `mese_nell_anno` con `[0-9]` e `fullmatch`; `subagenti`: data delle uscite con `[0-9]` | `test_g23_03_anno_con_cifre_non_ascii` (3); protettivi `…_mese_con_cifre_non_ascii_o_a_capo` (2, vedi sotto), `…_anno_valido_resta_valido` | G23-03 |
| G23-04 | Media | Corretto (contratto) | `CONTRATTO_DATI` v23: la frase v22 sui messaggi vale per i campi interpretati della risposta; la descrizione degli errori HTTP resta mostrata come dal giro 7 (ripulita della chiave, una riga, ≤300 caratteri, mai nel registro) | — (nessun cambiamento del codice; comportamento già coperto dai test del giro 7) | — |
| G23-05 | Media | Corretto | `esporta._data_excel`: prima del 1° marzo 1900 la scadenza è il testo AAAA-MM-GG (formato «@») | `test_g23_05_data_prima_del_1900_resta_quella` (3); protettivo `…_date_normali_restano_date` | G23-05 |
| G23-06 | Bassa | Corretto | `dominio._nome_del_creatore` alla creazione (dal profilo se manca, altrimenti rifiuto); `aggiorna_percorso` rifiuta lo svuotamento del nome di chi ha creato il percorso | `test_g23_06_nome_del_creatore_dal_profilo` (2), `…_senza_profilo_si_rifiuta`, `…_nome_del_creatore_non_si_svuota`; protettivo `…_nome_dell_altro_ruolo_resta_facoltativo` | G23-06, -svuota |

Test passati su 467b52c (5): `test_g23_03_mese_con_cifre_non_ascii_o_a_capo` (2: lì il mese era già rifiutato da
`mese_nell_anno`, che usava `fullmatch`; la correzione di `_RE_MESE` allinea la regola, non chiude un difetto
osservabile, e nessuna prova la sorveglia), `…_anno_valido_resta_valido`, `…_date_normali_restano_date`,
`…_nome_dell_altro_ruolo_resta_facoltativo` (protettivi).

## Perché G23-04 si corregge nel contratto

La frase v22 («un valore ricevuto da un servizio AI entra in un messaggio d'errore solo se è un codice in forma
chiusa») l'ho scritta io registrando D-055, più larga della decisione: D-055 riguardava il motivo del blocco di
Gemini, e la rimediazione del giro 22 dichiarava esplicitamente che le descrizioni degli errori HTTP, ripulite della
chiave, restavano. Restringere il codice toglierebbe all'utente l'indicazione di che cosa correggere (un nome di
modello sbagliato, una quota esaurita); la descrizione è mostrata solo a lui e non è mai scritta nel registro
(`rotte.py` scrive nel registro solo il tipo degli errori imprevisti; gli `ErroreDominio` non sono registrati). Se il
committente preferisce la regola stretta, il cambiamento è in `servizi._dettaglio_errore`.

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Primo avvio ripreso dopo un riavvio** (passo 5 → 4 → 3 → Avanti) e **doppio invio** del passo 3: stessa forma di
   G23-01.
2. **Due risposte dello stesso percorso in ordine inverso**: stessa forma di G23-02.
3. **Mese con «a capo» finale** e **date delle uscite dei servizi** con `\d`: allineati alle cifre 0-9.

## Test esistenti modificati

- `tests/test_ui.py::test_g4_03_intestazione_sincronizzazione_parziale`: impostava l'esito globale `S.sync`, che non
  esiste più; ora imposta `S.syncPer[S.pid]`. La proprietà (un esito parziale non si annuncia come riuscito) è
  invariata.
- `tests/test_dominio.py::test_g2_numeri_esatti_niente_troncamenti`: crea un percorso del tutor in un archivio del
  neoassunto senza `nome_tutor`; perturbando il controllo della percentuale (prova G2-intero) il rifiuto arrivava
  dalla nuova regola del nome (G23-06) e la prova risultava «NON DISCRIMINA» (prima esecuzione completa: 361/362).
  Il test ora passa `nome_tutor`, così il rifiuto viene solo dalla percentuale; proprietà invariata.

## Prove di discriminazione ritirate o riposizionate

- Nessuna ritirata.
- Riposizionate (la riga perturbata è cambiata con `S.syncPer`): G3-11-intestazione, G4-03-ui.

## Numeri

- Suite: 1132 test verdi su Linux (1112 + 15 in `tests/test_giro23.py` + 5 in `tests/test_ui.py`).
- Prove di discriminazione: 362 (353 + 9 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- Invariati rispetto al giro 22 (scambio e nature riservate; fedeltà del PDF; intestazioni; stili di tabella).
- **Nuovo:** i percorsi già esistenti con il nome di chi li ha creati vuoto restano validi (G23-06 vale per le nuove
  creazioni e le modifiche).

## Non eseguito

- Collaudo di livello C: a carico del committente.
