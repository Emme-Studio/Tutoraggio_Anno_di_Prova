# Rimediazione del giro 26 di audit

Base congelata: commit `d29d32f` (codice di `8d740b5`). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 4 (Critici 1, Alti 3). Accettati: 4. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna nuova necessaria (correzioni tecniche, D-060). Resta da sottoporre al committente
l'invariante sulle operazioni asincrone proposta nel giro 25. Restano aperte, del committente: Gemini e la firma degli
eseguibili.

## Arbitrato

- **E2:** superato. **E10:** tutti e quattro riprodotti con test rossi sul codice di 8d740b5
  (`ROSSO_SU_9ea4f9c.txt`, worktree separato di 9ea4f9c con la versione finale dei test nuovi: 4 falliti).
- **Indicazione strutturale accolta, questa volta con protezioni trasversali:** il doppio invio è bloccato per ogni
  scrittura del programma in un punto solo (`api()`), non modulo per modulo; la vista in compilazione è protetta per
  ogni modulo; la sincronizzazione usa una cartella sola.
- **Responsabilità:** G26-01 è un difetto della mia correzione G25-02 (la risposta superata non abilitava più, ma
  ancora disabilitava). G26-02, G26-03 e G26-04 sono difetti originari.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 9ea4f9c) | Prove di discriminazione |
|---|---|---|---|---|---|
| G26-01 | Alta | Corretto | Passo 4: dopo ogni verifica `avanti.disabled = verifica.valore() === null` | `test_ui.py::test_g26_01_verifiche_in_ordine_inverso` | G26-01 |
| G26-02 | Critica | Corretto | `api()` con `richiesteInCorso`: una scrittura uguale (metodo, indirizzo, contenuto; per i file nome, dimensione e data) già in corso restituisce la stessa promessa | `test_ui.py::test_g26_02_doppio_invio_registra_una_sola_attivita` (1 attività, 6 ore, sotto soglia) | G26-02 |
| G26-03 | Alta | Corretto | Ascoltatore unico degli eventi `input` nei moduli della vista (`main.dataset.bozza`), azzerato da `mostraVista`; la sincronizzazione automatica con aggiornamenti non ricostruisce una vista in compilazione e lo dice | `test_ui.py::test_g26_03_sincronizzazione_automatica_non_cancella_la_compilazione` | G26-03, -segno |
| G26-04 | Alta | Corretto | `scambio.sincronizza`: cartella risolta una volta e passata a lettura e scrittura | `test_giro26.py::test_g26_04_una_sola_cartella_per_sincronizzazione` | G26-04 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Doppio invio in ogni altro modulo e pulsante** (giorni, punti aperti, compiti, checklist, documenti,
   approvazioni, impostazioni): coperto dalla stessa regola in `api()`; il test è sul modulo del revisore (ore).
2. **Altre viste ricostruite dalla sincronizzazione** (scadenzario, giorni, punti): stessa regola.
3. **Un modulo aperto in una finestra di dialogo** (nuovo compito) non è dentro la vista e non viene ricostruito.

## Test esistenti modificati

- Nessuno.

## Prove di discriminazione ritirate o riposizionate

- Nessuna ritirata. Una prima esecuzione completa dava 382/384: due prove non discriminavano più perché le nuove
  difese coprono la stessa proprietà.
- **G23-01-doppio** riposizionata sulla regola unica in `api()`: la protezione propria del passo 3 (`inviato`) è stata
  tolta perché doppia; il test del doppio invio del passo 3 la sorveglia ora lì.
- **G25-02**: scarto della risposta superata e `valore()` uguale al campo proteggono entrambi il test; si perturbano
  insieme (nota nel JSON). Nuova prova **G26-01-superata** che sorveglia da sola lo scarto della risposta superata.
- Totale: 385 prove (379 + 5 del giro + G26-01-superata).

## Numeri

- Suite: 1158 test verdi su Linux (1154 + 1 in `tests/test_giro26.py` + 3 in `tests/test_ui.py`).
- Prove di discriminazione: 385 (379 + 6 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- **Nuovo:** il blocco del doppio invio vale mentre la prima richiesta è in corso; un nuovo invio dopo una risposta
  persa (rete) non è riconosciuto come ripetizione (servirebbe un identificativo di operazione lato server).
- Invariati gli altri.

## Non eseguito

- Collaudo di livello C: a carico del committente. Test su macOS dell'ultimo commit verificato (vedi
  `LAVORI/CI_EVIDENZE.md`).
