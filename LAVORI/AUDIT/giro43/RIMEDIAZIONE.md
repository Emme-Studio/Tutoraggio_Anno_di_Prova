# Rimediazione del giro 43 di audit

Base congelata: commit `6d2b307` (codice di `c014e77`). I test rossi sono stati eseguiti su `9c28250`, che registra
soltanto il pacchetto del giro 43 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto).

Rilievi ricevuti: 3 (Medio 2, Basso oggettivo 1). Accettati: 3. Scartati: 0. Rimandati: 0.

Decisioni del committente (02/12/2026, in chat):
- **D-077: invariante I13 aggiunta al contratto dei dati (opzione 1),** senza la precondizione di revisione nel
  server (opzione 2).
- **D-078: una nuova attività oraria con data fuori dall'anno scolastico del percorso si rifiuta all'inserimento**
  (opzione B, quella raccomandata). Le attività fuori anno che arrivano dallo scambio, dal ripristino o da un cambio
  d'anno restano accettate, escluse dalle soglie e segnalate (D-075).
- Contratto dei dati: **v27**. I modelli del prompt e del contesto d'audit sono aggiornati a «I1–I13, contratto
  v27». Il prompt del giro 44 differisce quindi dai precedenti anche in questo, non solo nel numero del giro.
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E10:** i tre rilievi e la nuova regola D-078 sono riprodotti con test rossi sul codice di c014e77
  (`ROSSO_SU_9c28250.txt`, worktree separato: 8 falliti, per la ragione attesa).

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 9c28250) | Prove di discriminazione |
|---|---|---|---|---|---|
| G43-01 | Media | Corretto | `packaging/README_BUILD.md` non ripete la procedura: rimanda alla guida §1, che è l'unica descrizione completa. Dice che da Sequoia il clic destro non basta, e non suggerisce né `xattr` né la disattivazione di Gatekeeper | `test_giro43.py::test_g43_01_packaging_senza_la_procedura_mac_superata` | G43-01 |
| G43-02 | Media | Corretto, per la classe | `_ore_mostrate` lascia invariata una quantità positiva sotto il centesimo, quindi il contatore e l'Excel la ricevono positiva. `fmt` nell'interfaccia e `_fmt_ore` in Python scrivono «meno di 0,01» con la stessa soglia (< 0,01) | `…_ore_minime_restano_positive` (contatore, totale, Excel); `test_ui.py::test_g43_02_contatore_mostra_ore_minime` | G43-02, G43-02-interfaccia; G42-02 e G42-02-interfaccia riposizionate |
| G43-03 | Bassa | Corretto | `_intero`: un `ValueError`/`OverflowError` della conversione diventa il rifiuto di dominio con il suo messaggio | `…_intero_di_migliaia_di_cifre_rifiutato`, `…_anche_via_http` (400, non 500) | G43-03 |
| D-078 | Decisione | Applicata | `aggiungi_attivita` rifiuta una data fuori dall'anno scolastico del percorso, con il motivo. Scambio, ripristino e cambio d'anno invariati (D-075) | `…_d078_nuova_attivita_fuori_anno_rifiutata` (31/8 e 1/9 di confine, anno precedente) | D-078 |
| D-077 | Decisione | Applicata | Contratto v27: invariante I13 con i mezzi dell'interfaccia che la realizzano (D-061…D-076) | (le regressioni dei giri 27–39) | (le prove dei giri 27–39) |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altre istruzioni del Mac:** ho cercato «clic destro», «Ctrl+clic», «tasto destro» e «xattr» in tutti i `.md` e
   `.py` fuori dallo storico dell'audit.
   - Restano la guida §1, che lo dice come metodo superato, e la guida §2, dove il tasto destro serve per copiare il
     percorso di una cartella e non c'entra.
2. **Altre conversioni intere di testi forniti dall'utente:** passano tutte da `_intero` o da `_numero`, che già
   intercettava `OverflowError` (G12-02). Le altre `int(...)` lavorano su valori già validati (anno, mese) o sul file
   delle impostazioni del programma.
3. **Altri arrotondamenti che azzerano:** quello delle ore era l'unico in `_ore_mostrate`. I giorni sono interi.

## Test esistenti modificati

Per D-078 (nuova regola), i test che creavano attività fuori anno con l'inserimento ordinario ora le creano come
arriverebbero dallo scambio o dal ripristino, con l'aiuto `conftest.attivita_ricevuta`:

- `test_giro41.py`: i casi fuori anno e il test dell'Excel;
- `test_giro42.py`: i test G42-02 e G42-03;
- `test_ui.py::test_g41_01_…`: l'attività è creata nell'anno, poi il percorso cambia anno scolastico.

Le asserzioni non cambiano.

## Prove di discriminazione

- Nuove (5): G43-01, G43-02, G43-02-interfaccia, G43-03, D-078.
- Riposizionate: G42-02, G42-02-interfaccia.
- Totale: 470 prove (465 + 5 nuove).

## Numeri

- Suite: 1232 test verdi su Linux (1224 + 7 in `tests/test_giro43.py` + 1 in `tests/test_ui.py`).
- Prove di discriminazione: 470, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- I13 non ha un test unico: la realizzano le regressioni dei giri 27–39, ciascuna sulla sua operazione.
- D-078: l'interfaccia mostra il rifiuto come errore del modulo (regola generale dei rifiuti). Non c'è un test
  dell'interfaccia dedicato: il rifiuto è provato nel dominio.

## Non eseguito

- Test su macOS e Windows per questo commit: dipende dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- Collaudo di livello C (A2, H22–H34): da eseguire a cura del committente.
