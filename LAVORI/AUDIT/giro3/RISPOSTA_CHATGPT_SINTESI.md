# Audit giro 3 — sintesi della risposta di ChatGPT

> Tipo di documento: **verbale** (§3.6). Sintesi dell'autore, non il testo del revisore.

- **Revisore:** ChatGPT, sforzo "Alto", conversazione «Audit del codice Python» nell'account del committente.
  Commit esaminato: `b5ea5d3` (codice `f87e696`).
- **Testo integrale:** letto per intero dalla pagina (86 656 caratteri dall'inizio della risposta, in due parti
  di 44 000 e 42 656). In coda alla pagina ChatGPT mostra «Questi contenuti non possono essere mostrati» (filtro
  di cybersicurezza): la risposta letta è comunque completa fino al verdetto conclusivo e ai test T1–T8.

## Verdetto

Voto 6/10 · identità confermata (84/84 file, SHA-256 dello zip coincidente) · **non idoneo** · criterio di stop
non raggiunto · giro 4 necessario. Suite eseguita dal revisore: 148 superati, 1 fallito e 1 errore dovuti
all'assenza di `keyring` nel suo ambiente, 1 saltato (151 test senza Flask); suite completa non certificata.

Problema strutturale: **I10 non rispettata** — la stessa regola è implementata più volte e in modo divergente
nei canali (API, scambio, ripristino, cambio d'anno). Raccomandazione esplicita al PM: **revisione
architetturale delle invarianti prima di correggere i singoli rilievi**, altrimenti ogni correzione locale
genera un difetto altrove. Test strutturale proposto: ogni archivio raggiungibile con operazioni ammesse deve
validare, esportarsi e ripristinarsi uguale.

## Rimediazione del giro 2 secondo il revisore

Risolti 5 (G2-03, G2-04, G2-06, G2-08, G2-09); parziali 6 (G2-02, G2-05, G2-07, G2-10 solo probatorio, G2-11,
G2-12); regressione 1 (**G2-01**: D-029 rende il backup non ripristinabile). Giro 1: R02, R09, R13 risolti;
R04, R05, R08, R14 parziali; R01 regressione. D-029 «legittima come scelta, incoerente nell'implementazione».
G2-08: commi «1-2» accettati dopo verifica sul testo del DM (N11: c. 2 più preciso).

## Nuovi rilievi

| ID | Gravità | Sintesi |
|---|---|---|
| G3-01 | Critica | dopo un cambio d'anno con mesi registrati il backup non si ripristina (D-029 contro `valida_integrita`) |
| G3-02 | Alta | il cambio d'anno ricevuto dallo scambio aggira il limite dei tre neoassunti |
| G3-03 | Critica | dallo scambio: 31 giorni a febbraio, giorni frazionari; percentuale `int()` tronca; ore `float(True)` |
| G3-04 | Alta | il ripristino accetta 2 percorsi per un neoassunto, percentuale 50,5, data non valida, stato altrui |
| G3-05 | Critica | `percorso_id` non validato come UUID4: `../fuori` fa scrivere fuori dalla cartella di scambio |
| G3-06 | Critica | il ripristino è solo in Impostazioni, irraggiungibile ad archivio vuoto (il wizard copre tutto) |
| G3-07 | Alta | eliminando l'ultimo documento obbligatorio `avvio_completato` resta 1 (stato poi rifiutato dal validatore) |
| G3-08 | Alta | consenso privacy letto per «verità» (la stringa "false" vale sì); ponte copia-incolla senza avviso |
| G3-09 | Media | all'approvazione si aggiorna l'esito della verifica ma non la nota |
| G3-10 | Bassa | schermata 12_ore con data `dd/mm/yyyy` |
| G3-11 | Media | «ultima lettura» aggiornata anche se il file del collega non c'è |
| G3-12 | Media | `pacchetto_audit.py` non vede i file tracciati eliminati |
| G3-13 | Media | `annoCorrente` in JS passa al nuovo anno ad agosto (finestra del dominio: settembre) |
| G3-14 | Bassa | N23: colloquio (art. 13 c. 2) e test finale (c. 3) da distinguere nel testo |

Residuo G2-07 (Bassa): nota «testo presente a pagina N» per documenti senza pagine. C08 da riscrivere
(soglie minime, monte ore, tetto degli incontri). T2: «modello più economico» non dimostrato.
