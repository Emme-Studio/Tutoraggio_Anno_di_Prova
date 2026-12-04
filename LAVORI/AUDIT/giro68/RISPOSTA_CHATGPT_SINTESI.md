# Audit giro 68 — sintesi della risposta di ChatGPT

- **Conversazione:** https://chatgpt.com/c/6b128a2f-7430-83eb-b55b-b825c13e7ddb (inviato il 4/12 alle 10:39; letta
  quando la lunghezza della pagina era stabile da 10 secondi).
- **Commit esaminato:** 713d0b5 (codice 2e0ac2e, rev74).
- **Verdetto:** 8,5/10 (giro 67: 8,5); idoneità non ancora confermata. 0 Critici, **1 Alto condizionato, 2 Medi,
  1 Basso** (oggettivo).

## Rilievi

| ID | Gravità | Sintesi | Verifica dell'autore |
|---|---|---|---|
| G68-01 | Alta (cond.) | `stato_chiave` legge il portachiavi sull'aggregato: con una voce vuota nel primo componente e una chiave nel secondo, lo stato è «assente», l'interfaccia scrive «Nessuna chiave salvata» e nasconde «Elimina la chiave» | Confermato su `chiavi.py`, `stato_chiave`: `"presente" if kr.get_password(...) else "assente"`. Stessa famiglia di G66/G67: le letture di stato erano rimaste sull'aggregato per scelta mia (D-103), giusta per «chiave in uso», sbagliata per «chiave salvata» |
| G68-02 | Media | `config._scrivi_impostazioni`: un errore nella scrittura del file temporaneo (cartella non scrivibile, disco pieno) o nella sua cancellazione esce come eccezione grezza, non come errore applicativo che spiega | Confermato: `config.py` righe 138–151, `tmp.write_text(...)` e `tmp.unlink(...)` fuori da ogni gestione |
| G68-03 | Media | `docs/COLLAUDO_LIVELLO_C.md`, prova G4: «Gemini gratuito», contro la guida (righe 143–148: la quota gratuita non va considerata utilizzabile in Italia) | Confermato |
| G68-04 | Bassa (oggettivo) | Prova H33 (scritta da me al giro 67): «può arrivare solo dallo scambio o da un backup», mentre il codice ammette anche il cambio d'anno del percorso | Confermato: `dominio.py` righe 846–848 |
