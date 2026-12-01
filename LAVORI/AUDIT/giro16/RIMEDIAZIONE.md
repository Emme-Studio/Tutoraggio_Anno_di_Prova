# Rimediazione del giro 16 di audit

Base congelata: commit `13a96b9` (codice di `dca7818`, rev21). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 2 (Critici 2). Accettati: 2. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria per la correzione (tecniche, D-048). Restano aperte, del committente:
Gemini e firma degli eseguibili.

## Arbitrato

- **E2:** superato (130/130 nomi, ordine e impronte; SHA-256 e dimensione).
- **E10:** entrambi i rilievi riprodotti con test rossi sul codice di dca7818 (`ROSSO_SU_2ace224.txt`: 95 falliti e
  83 passati), entrambi fino al compito approvato con natura «documento».
- **Indicazione del revisore accolta nel principio (G16-01):** il revisore proponeva un elenco di contenitori inline
  da attraversare, e insieme avvertiva di non estrarre «tutti i w:t» in modo indiscriminato. Ho invertito l'elenco:
  si legge tutto il testo del paragrafo tranne le esclusioni dichiarate (revisioni cancellate o spostate, copia di
  riserva, caselle lette a parte, proprietà), e un controllo di completezza confronta il testo attraversato con tutto
  il testo della parte: se resta qualcosa fuori dalle esclusioni, il documento si conserva senza testo e con avviso.
  L'elenco proposto avrebbe lasciato fuori `w:dir`, `w:bdo`, `w:moveTo` (trovati dall'autore, rossi su 2ace224).
- **G16-02:** accolta la correzione proposta (sequenze di connettori), con la stessa regola per la punteggiatura
  («1...2», «1.-2») e con i separatori che la interrompono dichiarati.
- **Responsabilità:** G16-02 è il terzo residuo della regola dei confini (G14-01 → G15-01 → G16-02): al giro 15
  l'autore aveva generalizzato i caratteri ma non la struttura della sequenza. G16-01 è un difetto originario del
  giro 6 (G6-04 aveva aggiunto tabelle, caselle e intestazioni, ma il paragrafo restava `Paragraph.text`).

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 2ace224) | Prove di discriminazione |
|---|---|---|---|---|---|
| G16-01 | Critica | Corretto | `_testo_paragrafo` (tutto il testo tranne `_ESCLUSI_NEL_PARAGRAFO`) e `_testo_non_letto` (controllo di completezza su corpo, intestazioni, piè di pagina) | `test_g16_01_contenitori_inline_letti` (9 contenitori, 8 rossi: tutti tranne `w:hyperlink`), `…_struttura_non_riconosciuta_nessun_testo`, `…_fino_al_compito_approvato`; protettivo `…_esclusioni_dichiarate` | G16-01, -controllo, -approvazione, -esclusioni; G6-04-annidate e -caselle riposizionate |
| G16-02 | Critica | Corretto | `_numero_legato` percorre la sequenza di spazi, connettori e punteggiatura di qualunque lunghezza | `test_g16_02_connettori_composti` (158 sequenze, 84 rosse), `…_fino_al_compito_approvato`; protettivo `…_date_autonome_restano_trovate` (8) | G16-02, -approvazione, -spazi; G15-01-connettore, -connettore-dopo, -approvazione, -punteggiatura, -spazi riposizionate |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altri contenitori inline omessi** da `Paragraph.text`: `w:smartTag`, `w:customXml` inline, `w:fldSimple`,
   `w:ins`, `w:moveTo`, `w:dir`, `w:bdo` (tutti rossi su 2ace224). Coperti dalla lettura per esclusione.
2. **Contenitori di blocco non riconosciuti** nel corpo: prima omessi in silenzio (le righe vicine si univano nella
   verifica), ora rilevati dal controllo di completezza.
3. **Sequenze di sola punteggiatura** («1...2», «1..2») e miste («1.-2», «1, -2»): stessa regola.
4. **PDF:** l'estrazione dipende da pypdf e non esiste una verità di confronto senza OCR; dichiarato come limite in
   CONTESTO §3 (nuovo), invece che taciuto.

## Test esistenti modificati

Nessuno.

## Prove di discriminazione ritirate o riposizionate

- Riposizionate sulle righe nuove: **G6-04-annidate**, **G6-04-caselle** (firma con `visti`), **G15-01-connettore**,
  **-connettore-dopo**, **-approvazione**, **-punteggiatura**, **-spazi** (la regola del giro 15 è riscritta: stessa
  proprietà sorvegliata, perturbazione equivalente sulla funzione nuova).
- Nessuna ritirata.

## Numeri

- Suite: 980 test verdi su Linux (802 + 178 in `tests/test_giro16.py`).
- Prove di discriminazione: 294 (287 + 7 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Non eseguito

- Collaudo di livello C: a carico del committente.
- Word prodotti da programmi diversi da Word e python-docx (LibreOffice, Google Documenti): non provati; il controllo
  di completezza li tratta con la stessa regola (se resta testo non attraversato, nessun testo e avviso).
