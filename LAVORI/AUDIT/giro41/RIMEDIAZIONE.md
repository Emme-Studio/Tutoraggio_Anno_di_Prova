# Rimediazione del giro 41 di audit

Base congelata: commit `c10a7cb` (codice di `875fde2`). I test rossi sono stati eseguiti su `4006416`, che registra
soltanto il pacchetto del giro 41 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto).

Rilievi ricevuti: 3 (Alto 1, Medio 1, Basso oggettivo 1). Accettati: 3. Scartati: 0. Rimandati: 0.

Decisioni del committente:
- **Aperta, sua (G41-01):** rifiutare i nuovi inserimenti di ore con una data fuori dall'anno scolastico, come si fa
  per i giorni di servizio, oppure lasciarli registrare con l'avviso. Il rifiuto sarebbe una regola nuova del contratto
  dei dati (v27), con effetti sullo scambio e sul cambio d'anno. Non l'ho introdotta. La correzione applicata, cioè
  esclusione dal conteggio con avviso, è quella che il revisore indica come requisito non negoziabile, e vale con
  entrambe le scelte.
- Invariante «I13» e precondizione di revisione nel server: in attesa della risposta del committente.
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato.
- **E10:** i rilievi del codice sono riprodotti con test rossi sul codice di 875fde2 (`ROSSO_SU_4006416.txt`,
  worktree separato: 10 falliti).
  - I casi difettosi falliscono sul conteggio (`assert 12.0 == 0`), sull'Excel e sull'interfaccia.
  - I due casi di controllo dentro l'anno (`2026-09-01`, `2027-08-31`) falliscono lì solo perché il campo nuovo
    `attivita_fuori_anno` non esiste. Il loro conteggio era già giusto.
  - Dopo l'esecuzione rossa, l'asserzione del test Excel è stata divisa in due per dare un messaggio leggibile. Il
    fallimento sul codice congelato avviene prima, sulla riga invariata `lab[1] == 0`.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 4006416) | Prove di discriminazione |
|---|---|---|---|---|---|
| G41-01 | Alta | Corretto (parte tecnica; la regola di rifiuto attende il committente) | `contatore_ore` conta solo le attività con data dal 1° settembre al 31 agosto dell'anno del percorso (`dominio.data_nell_anno`, stessa finestra di `mese_nell_anno`). Le altre restano registrate e il contatore dice quante sono e quante ore valgono (`attivita_fuori_anno`, `ore_fuori_anno`, `avviso_fuori_anno`). L'avviso compare nella sezione Ore e come riga «ATTENZIONE» nel foglio Excel. Nell'elenco la riga è segnata «Fuori dall'anno scolastico: non conteggiata.» | `test_giro41.py::test_g41_01_ore_solo_dell_anno_scolastico` (5 casi: 31/8 e 1/9 di confine, ultimo giorno, anno prima), `…_avvertenza_anche_nel_foglio_excel`; `test_ui.py::test_g41_01_ore_fuori_anno_segnalate_e_non_conteggiate` | G41-01, G41-01-limite, G41-01-excel, G41-01-ui, G41-01-riga |
| G41-02 | Media | Corretto | `subagenti.avvisi_estrazione`: ogni voce di `non_trovato` diventa «L'assistente riferisce di non aver trovato (da controllare sul documento): …», con la cautela di D-058. Il ponte la mette fra gli avvisi dell'importazione. Il coordinatore la restituisce in un nuovo campo `avvisi` (con il passo), che l'interfaccia mostra nel riquadro dell'esito, o come avviso se la sezione è cambiata | `test_giro41.py::test_g41_02_ponte_…`; `test_ai.py::test_g41_02_coordinatore_…`; `test_ui.py::test_g41_02_ponte_mostra_…` | G41-02, G41-02-coordinatore, G41-02-ui |
| G41-03 | Bassa | Corretto | Guida: «anche quando il brano compare nel testo letto dal programma». Nessun'altra occorrenza della vecchia formula nella guida, nel README o nell'interfaccia | (documento) | — |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altri conteggi su date senza la finestra dell'anno:**
   - i giorni di servizio hanno già la regola (`mese_nell_anno`, contratto §1.5);
   - lo scadenzario non somma nulla;
   - gli esportati (Excel, ICS) usano `contatore_ore` o le scadenze dei compiti.

   Nessun'altra modifica.
2. **Altri campi «negativi» delle uscite dell'assistente:** `non_riscontrato` del lettore di documenti è già mostrato
   nella proposta. `pagine_lette` è controllato dal coordinatore.

## Test esistenti modificati

- Nessuno. I test nuovi sono aggiunti in `tests/test_giro41.py`, `tests/test_ai.py` e `tests/test_ui.py`.

## Prove di discriminazione

- Nuove (8): G41-01, G41-01-limite, G41-01-excel, G41-01-ui, G41-01-riga, G41-02, G41-02-coordinatore, G41-02-ui.
- Totale: 458 prove (450 + 8 nuove).

## Numeri

- Suite: 1219 test verdi su Linux (1209 + 7 in `tests/test_giro41.py` + 1 in `tests/test_ai.py` + 2 in
  `tests/test_ui.py`).
- Prove di discriminazione: 458, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- G41-01: le ore fuori anno si possono ancora registrare. Rifiutarle è la decisione aperta del committente.
- G41-02: la visualizzazione degli `avvisi` nel riquadro della richiesta diretta non ha un test dell'interfaccia
  dedicato. È provato il campo del coordinatore, e la stessa regola nell'interfaccia del ponte.

## Non eseguito

- Test su macOS e Windows per questo commit: dipende dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- Collaudo di livello C (H22–H33): da eseguire a cura del committente.
