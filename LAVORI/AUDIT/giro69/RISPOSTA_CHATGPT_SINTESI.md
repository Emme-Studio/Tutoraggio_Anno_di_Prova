# Audit giro 69 — sintesi della risposta di ChatGPT e arbitrato

- **Conversazione:** https://chatgpt.com/c/6b12a31f-0aec-83ed-8e8b-07a46c236c71 (inviato il 4/12 alle 12:25; letta
  quando la lunghezza della pagina era stabile da 10 secondi).
- **Commit esaminato:** 7d79d8c (codice 4e774c3, rev75).
- **Verdetto:** 8,8/10 (giro 68: 8,5); «favorevole alla prosecuzione del collaudo; pubblicabilità definitiva non
  ancora attestabile». **0 Critici, 0 Alti**, 2 Medi, 1 Basso (oggettivo). Primo giro dal 52 senza rilievi Alti.

## Controllo E1 (un audit senza Alti è il risultato più sospetto)

- Il revisore ha riprodotto due rilievi su due eseguendo le funzioni di produzione (G69-01 con un portachiavi
  simulato e `_post`; G69-02 con una cartella `documenti` sostituita da un file) e cita righe esatte.
- Ho verificato le citazioni sul codice (vedi tabella): tutte presenti alle righe indicate o a una riga di distanza.
- Ne concludo che l'esame c'è stato. Questo **non** prova l'assenza di difetti Alti: dice solo che questo giro non
  ne ha trovati.

## Rilievi

| ID | Gravità | Sintesi | Verifica dell'autore |
|---|---|---|---|
| G69-01 | Media | `stato_chiave`: `utilizzabile = bool(kr.get_password(...))` considera utilizzabile una chiave salvata con caratteri non ammessi (spazi, accenti), che poi `servizi._post` rifiuta (`chiave_ammessa`); l'interfaccia dice «Una chiave è salvata» invece del messaggio di voce inutilizzabile. Stessa famiglia: la frase «tornerà attiva alla chiusura» non è garantita per una voce non utilizzabile | Confermato: `chiavi.py` riga 246; `servizi.py` riga 147 |
| G69-02 | Media | `config`: la preparazione della cartella dei dati (`mkdir` della cartella e di `documenti`) e la lettura del percorso delle impostazioni stanno prima della gestione degli errori introdotta al giro 68: con `documenti` sostituita da un file, `scrivi_impostazioni` dà `FileExistsError`, che l'utente vede come errore imprevisto generico | Confermato: `config.py` righe 30–31 (`p.mkdir(...)`, `(p / "documenti").mkdir(...)`), chiamate prima del blocco `try` |
| G69-03 | Bassa (oggettivo) | `app.js`, avviso privacy (riga 1327): per Ollama dice «un servizio esterno su internet», mentre Ollama locale elabora sul computer e solo i modelli «cloud» inviano in rete (la guida lo distingue già) | Confermato: `app.js` riga 1327; `rotte.py` riga 40 |

## Stato

- **Non rimediato.** Alle 12:45 un ciclo completo (correzione, test sul commit congelato, prove complete di circa
  70–80 minuti, CI) non entrava prima delle 14:00: per la regola «nessun commit o prova a metà» mi sono fermato qui.
- Criterio di arresto: **zero Critici e zero Alti raggiunto in questo giro**; restano 2 Medi e 1 Basso da chiudere o
  rinviare con un motivo (scelta del committente).
