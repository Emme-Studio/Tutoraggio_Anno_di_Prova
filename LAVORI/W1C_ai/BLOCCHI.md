# BLOCCHI W1C

Nessuna modifica a file non miei è stata necessaria. Bivi risolti con la scelta più conservativa:

1. **`ponte.importa` richiede l'assistente acceso.** L'incarico lo dice solo per `prepara`. Scelta: lo richiede anche
   `importa` (C28: assistente spento = nessuna funzione AI attiva). Se il PM preferisce poter importare a assistente
   spento, basta togliere una riga in `ponte.importa`.
2. **Versione dell'API Anthropic.** La pagina ufficiale consultata il 2026-11-30 mostra `anthropic-version: 2026-10-21`
   (come riportato dallo strumento di lettura). Ho usato `2023-06-01` (costante `servizi.ANTHROPIC_VERSION`), la
   versione che conosco stabile, perché un valore errato romperebbe ogni chiamata. **Da confermare** alla prima
   chiamata reale: se serve, si cambia la costante.
3. **Citazione molto corta** (meno di 10 caratteri dopo la normalizzazione): `non_trovata`, perché una citazione così
   breve "si trova" ovunque e non prova nulla (`proposte.MIN_CARATTERI_CITAZIONE`).
4. **Prima pagina più lunga del limite di caratteri**: viene inclusa tagliata e dichiarata (`ultima_pagina_parziale`,
   "TRONCATO ... l'ultima pagina è tagliata"), invece di non inviare nulla.
5. **Proposte dal pianificatore**: ogni `punto_aperto` diventa una proposta `punto_aperto`; il `piano` dei 14 giorni
   diventa UNA proposta `risposta` (approvarla non crea dati). Il contratto non dice come rappresentarlo.
6. **Estensioni minime al registro**: ogni subagente ha anche la chiave `esempio` (serve al ponte); il risultato del
   coordinatore ha in più la chiave `dichiarazioni` (pagine lette / non trovato / non riscontrato dichiarate dal modello).
7. **Scadenza modificata dall'utente in approvazione**: la natura diventa `utente` (non più `documento`).
