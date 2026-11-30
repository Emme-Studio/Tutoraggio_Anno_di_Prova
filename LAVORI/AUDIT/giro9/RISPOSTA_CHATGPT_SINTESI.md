# Audit giro 9 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0df656-02b4-83eb-97be-6b741081ebe7.
Commit esaminato: `dec1457` (codice di `2c57023`, rev14). Risposta letta per intero: 64 218 caratteri, in due parti.

## Controlli d'arbitrato preliminari

- **E2:** 102/102 impronte dichiarate dal revisore coincidenti con il MANIFEST; le funzioni e le righe citate
  (`modifica_compito`, `_applica_compiti`, `imposta_profilo`, `crea_percorso`, `aggiungi_attivita`, `imposta_checklist`,
  `_data`, `RE_CONTROLLO`, `rotte.py` riga 33, `INIZI_FORMULA`, CONTRATTO_DATI riga 151, docstring del dominio riga 196)
  esistono nel commit inviato con il contenuto descritto.
- **E1:** non applicabile (10 rilievi, 3 Alti).
- **E10:** ogni rilievo di codice riprodotto dall'autore con un test rosso sul codice di `dec1457`
  (`ROSSO_SU_dec1457.txt`: 26 falliti, 8 protettivi passati); G9-07 verificato calcolando le scadenze del modello per
  una presa di servizio al 01/09/2026 (N06 e N07 al 31/10/2026 «stimata», N24 al 31/08/2027 «norma», 21 senza data).
  G9-10: la fonte «art. 14 c. 6» è quella già registrata nel modello nazionale per N24; **il testo del decreto non è
  stato riletto personalmente dall'autore in questo giro**.

## Verdetto

7,5/10 (giro 8: 7,5), **non ancora idoneo**, giro 10 necessario. 10 rilievi oggettivi: 0 Critici, 3 Alti, 5 Medi,
2 Bassi. Tema: i test del giro 7 e 8 mandano un campo alla volta e si fermano alla prima validazione (campi
obbligatori mancanti), quindi non raggiungono la validazione del campo; restano conversioni per «verità» e `.strip()`
su valori di tipo non controllato.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G9-01 | Alta | `modifica_compito` e `_applica_compiti` fanno `1 if x.get("eliminato") else 0`: la stringa "false" elimina il compito; proposta `valida_flag` (0/1) anche per gli altri contrassegni | Riprodotto (API, dominio, scambio) |
| G9-02 | Alta | `(x or "").strip()` su tipi non testo dà AttributeError (500) in `imposta_profilo` (nome), `crea_percorso` (motivazione della deroga), `aggiungi_attivita` (descrizione), `imposta_checklist` (nota); il fuzz non li raggiunge; proposta `valida_testo` e test con corpo valido e un solo campo mutato, 400 e archivio invariato | Riprodotto (matrice API) |
| G9-03 | Media | Caratteri di controllo accettati nella descrizione delle attività e nella nota della checklist, anche dallo scambio; `_valida_altre_entita` non controlla quei testi | Riprodotto (API, scambio, ripristino) |
| G9-04 | Alta | Il ripristino accetta due documenti con lo stesso `file_interno`; eliminando il secondo, il file del primo va in quarantena; proposta: regola sul percorso del documento, indice UNIQUE, verifica prima dello spostamento | Riprodotto (ripristino ed eliminazione) |
| G9-05 | Media | `_data` accetta «20261031» e «2026-W44-6» (`date.fromisoformat` di Python 3.11+); proposta: espressione esatta AAAA-MM-GG | Riprodotto |
| G9-06 | Media | U+FFFE accettato nei testi, poi l'Excel dà ValueError; proposta: aggiungere surrogati, U+FFFE e U+FFFF a `RE_CONTROLLO` | Riprodotto; i surrogati isolati davano inoltre un errore imprevisto (UnicodeEncodeError, 500) |
| G9-07 | Media | Collaudo C1: N06 e N07 al 31/10/2026 «stimata», N24 al 31/08/2027 «norma», gli altri 21 senza data; H15 per il Word non deve dire «incluso per intero» | Verificato |
| G9-08 | Media | `rotte.py` riga 33: «Google Gemini (piano gratuito)» promette una gratuità che decide Google; proposta «(piano gratuito disponibile)» e nota sui costi | Accolto |
| G9-09 | Bassa | `INIZI_FORMULA` inutilizzata in `esporta.py` | Verificato |
| G9-10 | Bassa | «31 agosto «di norma»» in CONTRATTO_DATI (riga 151) e nella docstring del dominio: il termine è quello dell'art. 14, comma 6 | Verificato sul modello (vedi E10) |

## Altre indicazioni del revisore

- Sostituire il test fuzz «per proprietà» con una matrice Entità × Campo × Canale × Tipo non valido.
- G8-01, G8-03, G8-05 giudicati parzialmente risolti (sono le forme ripresentate da G9-02, G9-05, G9-03/06);
  G8-08 confermato al c. 2.
