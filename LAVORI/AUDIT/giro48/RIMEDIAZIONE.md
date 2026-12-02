# Rimediazione del giro 48 di audit

Base congelata: commit `118b5ab`, con il codice di `a41a983` e in più le evidenze della CI. I test rossi sono stati
eseguiti su `118b5ab`. Revisore: ChatGPT. Contratto dei dati: v27.

Rilievi ricevuti: 5 (3 Alti, 1 Medio, 1 Basso oggettivo). Accettati: 5. Scartati: 0. Rimandati: 0.

Decisioni del committente:

- Nessuna nuova decisione necessaria: la decisione tecnica è registrata come D-084.
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (253 file su 253, SHA-256 esatto).
- **E10:** rilievi riprodotti con test rossi sul codice di `118b5ab` (`ROSSO_SU_118b5ab.txt`, eseguiti in un
  worktree separato). 38 test falliti per la ragione attesa. Quattro erano verdi:
  - tre test di controllo: le risposte regolari devono restare accettate;
  - `test_g48_04_conclusione_blocca_le_note_delle_voci`: al passo 5 le note delle voci erano già bloccate dalla
    chiave del primo avvio (D-072). Il test resta come protezione. La modifica al passo 5 porta quel punto sotto la
    regola comune, ma non corregge un difetto osservato.
  - Il test `test_g48_carica_json_e_un_value_error` fallisce sul commit congelato perché la funzione non esiste
    ancora.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 118b5ab) | Prove di discriminazione |
|---|---|---|---|---|---|
| G48-01 | Alta | Corretto | Un contenitore rimasto aperto rende la risposta tagliata qualunque cosa contenga. Tolta l'euristica della chiave che avevo introdotto al giro 47. Aggiunta la prova generativa chiesta dal revisore: un secondo oggetto interrotto in ogni punto, e la prima risposta interrotta in ogni punto, si rifiutano | `test_giro48.py::test_g48_estrazione_rifiuta` (12 forme); `…_ponte_nessuna_proposta` (12 forme); `…_secondo_oggetto_interrotto_in_ogni_punto` | G48-01, G48-01-ponte; G47-01-troncato riposizionata |
| G48-02 | Alta | Corretto | `dominio.carica_json` decodifica in modo rigoroso e solleva `JSONNonAmmesso` (un `ValueError`) per tre casi: chiave ripetuta in qualunque oggetto, costanti NaN/Infinity/-Infinity, numero che diventa infinito (1e400). Nel parser un JSON non univoco non è mai prosa. Una lista che contiene un'altra lista è JSON, non un rimando come «[1]» | stessi test, forme `chiave-ripetuta`, `chiave-ripetuta-annidata`, `nan`, `infinity`, `numero-infinito`, `chiave-ripetuta-nel-recinto`; `…_il_messaggio_dice_perche` | G48-02-ripetute, -costanti, -numeri, -mai-prosa |
| G48-03 | Media | Corretto | `carica_json` traduce `RecursionError` in `JSONNonAmmesso`. La verifica di struttura non è più ricorsiva. Stessa forma: `carica_json` è usata per ogni JSON che arriva da fuori (risposte dei servizi e dettaglio degli errori, file di scambio, backup, impostazioni) | forme `annidamento-*`; `…_servizi_risposta_non_univoca`, `…_servizi_dettaglio_errore_senza_ricorsione`, `…_scambio_rifiuta_json_non_univoco`, `…_ripristino_rifiuta_json_non_univoco` (prima: 500), `…_impostazioni_illeggibili_non_fermano_il_programma` | G48-03, G48-03-servizi, G48-02-servizi, G48-03-dettaglio, G48-scambio, G48-ripristino, G48-impostazioni |
| G48-04 | Alta | Corretto | `controlliSchermata(principale)`: un'operazione del primo avvio che alla fine ridisegna la schermata blocca tutti i controlli della schermata, con il controllo che l'ha avviata per ultimo (accanto a lui compare il motivo). Applicata a creazione del profilo, ripristino, importazione dal collega, passo 3, passo 4 e «Concludi» | `test_ui.py::test_g48_04_ripristino_blocca_l_intera_schermata`, `…_creazione_del_profilo_blocca_il_ripristino`, `…_importazione_blocca_nuovo_percorso`; `…_conclusione_blocca_le_note_delle_voci` (protettivo) | G48-04-ripristino, -schermata, -profilo, -importazione; G30-01 riposizionata |
| G48-05 | Bassa | Corretto | Il testo del ripristino dice che si recuperano i dati e il testo estratto, ma non i file originali dei documenti | `…_ripristino_dice_cosa_non_recupera` | G48-05 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altri ingressi JSON permissivi o ricorsivi:**
   - le risposte dei servizi (`servizi._post`) e il dettaglio dei loro errori;
   - il file di scambio;
   - il backup da ripristinare: con un annidamento eccessivo la rotta rispondeva 500, errore imprevisto;
   - le impostazioni.

   Ora passano tutti da `carica_json`. I JSON scritti dal programma stesso nell'archivio non sono stati toccati.
2. **Numeri JSON che diventano infiniti** (1e400): stessa classe di NaN e Infinity.
3. **Il verso opposto di G48-04:** durante la creazione del profilo il riquadro del ripristino restava
   utilizzabile.

## Test esistenti modificati

Nessuno. Aggiunto `test_g48_un_controllo_porta_piu_chiavi`, che isola il meccanismo di D-072 (b).

## Prove di discriminazione

- **Nuove:** 18.
- **Riposizionate:** 4.
  - G30-01: il blocco del passo 4 ora comprende la schermata.
  - G38-02-piu-chiavi: spostata sul nuovo test `test_g48_un_controllo_porta_piu_chiavi`. Con il blocco esteso a
    tutta la schermata durante «Concludi», il test end-to-end di G38-02 non distingueva più se un controllo conserva
    tutte le sue chiavi (difese sovrapposte). L'esecuzione completa delle prove l'ha segnalata (518/519); la prova è
    stata poi rieseguita da sola sul test nuovo.
  - G47-01-troncato: la condizione sul contenitore aperto è cambiata.
  - G46-03: la perturbazione importa `json` da sé, perché il modulo non lo importa più.
- **Totale:** 519 prove (501 + 18).
- **Difese sovrapposte:** G48-02-mai-prosa si prova con l'annidamento senza chiavi; con la chiave ripetuta il ramo
  dei tratti malformati rifiuterebbe comunque. È dichiarato nella nota della prova.
- **Esito completo:** in `LAVORI/DISCRIMINAZIONE.md`.

## Numeri

- **Suite:** 1339 test verdi su Linux: 1296 precedenti, più 37 in `tests/test_giro48.py` e 6 in
  `tests/test_ui.py`.
  - Prima delle prove era stata eseguita con 1338 test.
  - Dopo lo spostamento di G38-02-piu-chiavi su un test nuovo è stata rieseguita per intero (1339 verdi).

## Limiti dichiarati

- **Rifiuti prudenti nuovi:**
  - una risposta con una parentesi aperta e mai chiusa in qualunque punto, anche nella prosa;
  - una lista annidata accanto all'oggetto;
  - una chiave ripetuta anche dove il valore sarebbe uguale.

  Il messaggio dice perché.
- **Rifiuti anche nei file del programma:** un file di scambio o un backup con una chiave ripetuta, NaN o
  un annidamento eccessivo ora si rifiuta con il messaggio di file non valido. Il programma non scrive mai file
  così. Potrebbe trovarli solo in un file modificato a mano o danneggiato.

## Non eseguito

- **Riscontro di persona dei valori dei campi di conclusione** sulla documentazione delle API: vedi il giro 47.
- **Test su macOS e Windows per questo commit:** dipendono dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- **Collaudo di livello C** (A2, H1–H34): da eseguire a cura del committente.
