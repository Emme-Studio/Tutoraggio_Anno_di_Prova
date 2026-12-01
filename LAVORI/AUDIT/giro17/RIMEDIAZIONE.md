# Rimediazione del giro 17 di audit

Base congelata: commit `3dceff1` (codice di `51ace55`, rev22). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 3 (Critici 3). Accettati: 3. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria per la correzione (tecniche, D-049). **Quesito aperto per il
committente:** l'alternativa di contratto proposta dal revisore (vedi sotto). Restano aperte anche Gemini e la firma
degli eseguibili.

## Arbitrato

- **E2:** superato (134/134 nomi, ordine, impronte e righe; SHA-256 e dimensione).
- **E10:** i tre rilievi riprodotti con test rossi sul codice di 51ace55 (`ROSSO_SU_a4310a6.txt`: 16 falliti e 5
  passati, più 2 falliti nelle aggiunte), tutti fino al compito approvato con natura «documento».
- **Indicazione strutturale accolta:** il revisore chiedeva di non correggere i tre controesempi uno per uno ma di
  sorvegliare tre proprietà distinte. Così è stato fatto: (1) esclusioni con una funzione sola per caselle e
  controllo, e la stessa costante per i paragrafi; (2) nessuna omissione: ogni elemento di un paragrafo è testo,
  marcatore dichiarato senza contenuto, contenitore, oppure segnaposto U+FFFC; (3) controllo nei due sensi; e la
  pertinenza delle intestazioni (solo varianti attive).
- **Correzione proposta per G17-02 non adottata nella lettera:** il revisore suggeriva di togliere tutto il testo
  di un Word che contiene un simbolo non decodificato. Avrebbe tolto il testo a quasi ogni circolare con note a piè
  di pagina (`w:footnoteReference` è della stessa classe). Il segnaposto dà la stessa garanzia (la frase con
  l'elemento ignoto non risulta mai verificata) e conserva il resto. Scelta registrata in D-049, contestabile.
- **Alternativa di contratto proposta dal revisore (non adottata, quesito al committente):** usare il testo estratto
  solo come supporto e non far mai derivare da esso, da solo, la natura «documento» delle scadenze. Chiuderebbe la
  classe di rilievi dei giri 13–17 alla radice, ma cambia l'invariante I11 e il comportamento visibile: è una
  decisione di contratto, non dell'esecutore (§5.2).
- **Responsabilità:** G17-01 è un'incoerenza introdotta dall'autore al giro 16 (esclusioni dichiarate per i
  paragrafi ma non applicate alle caselle; controllo in un solo senso). G17-02 è un residuo della stessa correzione
  (il controllo guardava solo `w:t`). G17-03 è un difetto originario del giro 6.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su a4310a6) | Prove di discriminazione |
|---|---|---|---|---|---|
| G17-01 | Critica | Corretto | `_escluso` (regola unica per caselle e controllo; `_ESCLUSI` anche per i paragrafi); `_testo_non_letto` nei due sensi | `test_g17_01_casella_esclusa_non_entra` (`w:del`, `w:moveFrom`), `…_controllo_nei_due_sensi`, `…_fino_al_compito_approvato`; protettivo `…_casella_corrente_letta_una_volta` (3) | G17-01, -controllo, -approvazione; G16-01-esclusioni, G6-04-riserva riposizionate |
| G17-02 | Critica | Corretto | `_testo_paragrafo`: testo / `_SENZA_CONTENUTO` / `_CONTENITORI` / segnaposto U+FFFC per tutto il resto; avviso al caricamento; `_contiene` rifiuta una citazione con il segnaposto | `test_g17_02_oggetto_non_reso_lascia_un_segnaposto` (9), `…_citazione_con_segnaposto_non_verificata`, `…_fino_al_compito_approvato`; protettivo `…_marcatori_senza_contenuto_non_separano` | G17-02, -approvazione, -avviso, -citazione, -marcatori; G16-01, G16-01-approvazione riposizionate |
| G17-03 | Critica | Corretto | `_estrai_docx`: varianti attive (normale; prima pagina con `titlePg`; pari con `evenAndOddHeaders`), definizione propria o ereditata, una volta | `test_g17_03_intestazione_prima_pagina_inattiva`, `…_pari_inattiva`, `…_fino_al_compito_approvato`; protettivo `…_varianti_attive_lette_una_volta` | G17-03, -pari, -approvazione, -una-volta; G6-04-intestazioni riposizionata |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **`w:moveFrom`** (testo spostato altrove): stessa forma di G17-01.
2. **Elementi senza `w:t` oltre a `w:sym`:** campi data (`w:dayShort`, `w:monthLong`, `w:yearLong`), `w:pgNum`,
   rimandi alle note (`w:footnoteReference`), formule (`m:oMath`, il cui testo è in un altro spazio dei nomi),
   disegni, elementi sconosciuti: tutti rossi su a4310a6, tutti con segnaposto ora.
3. **Pagine pari inattive:** stessa forma di G17-03.
4. **Citazione copiata con il segnaposto:** sarebbe risultata «trovata» (identica al testo estratto); ora no.

## Test esistenti modificati

Nessuno.

## Prove di discriminazione ritirate o riposizionate

- Riposizionate sulla struttura nuova (stessa proprietà, perturbazione equivalente): G6-04-annidate, -caselle,
  -intestazioni, -riserva; G13-01, G13-01-approvazione; G16-01, G16-01-approvazione, G16-01-esclusioni.
- Nessuna ritirata.

## Numeri

- Suite: 1003 test verdi su Linux (980 + 23 in `tests/test_giro17.py`).
- Prove di discriminazione: 306 (294 + 12 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Non eseguito

- Collaudo di livello C: a carico del committente.
- Impaginazione: una variante attiva di intestazione potrebbe non comparire su nessuna pagina; limite dichiarato in
  CONTESTO §3.
