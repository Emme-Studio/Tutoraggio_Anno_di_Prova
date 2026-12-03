# Audit giro 52 — sintesi della risposta di ChatGPT

- **Conversazione:** https://chatgpt.com/c/6b10dc45-cfc8-83eb-bca7-0fd5a4973f80
- **Commit esaminato:** `f9c53f7`, cioè il codice di `cbd9bfb` più le evidenze CI. Contratto v27.
- **Risposta:** 47 048 caratteri, letta per intero (§0–12 e T1–T8).
- **Allegati del revisore non aperti:** inventario, esame dei file, regressioni e il loro log.

## Controlli d'arbitrato preliminari

- **E2: superato.** 269 file su 269, impronte e righe coincidenti, SHA-256 esatto (`91e380f9…7aaff7`), controllo CRC
  superato.
- **E1: applicabile in parte.** Il revisore non segnala Critici né Alti. In compenso ha scritto ed eseguito sul codice
  ricevuto sette test che falliscono. Quindi l'esame c'è stato.
- **E10: i quattro rilievi sono riprodotti dall'autore** con test rossi sul commit congelato
  (`ROSSO_SU_f9c53f7.txt`).

## Verdetto

- **Voto:** 8,8/10 (giro 51: 8,7). **Terzo giro consecutivo senza Critici e senza Alti.**
- **Giudizio:** favorevole con riserva di rimediazione.
- **Suite:** il revisore non ha potuto installarla per intero. Nei sottoinsiemi eseguibili sono passati fino a 155
  test.

Il risultato più significativo, secondo il revisore, è che una correzione del giro 51 (G51-03) ha creato una
divergenza. La frase sulla copertura del documento inviata all'assistente non coincide più con quella mostrata
all'utente.

Indicazioni strutturali del revisore:
- il dato corretto c'è già, ma un consumatore lo ricalcola su informazioni incomplete invece di riusarlo (fonte
  unica, D-039);
- la validazione dell'indirizzo Ollama passa da più punti;
- i test controllano il singolo componente e non la catena intera.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G52-01 | Media | Il coordinatore ricalcola la frase di copertura dopo che `testo_estratto` è stato tolto. All'utente dice «nessun testo disponibile (scansione o file illeggibile)», mentre all'assistente era stato detto che il limite di caratteri non lasciava passare il testo | Riprodotto. **Difetto introdotto dalla mia rimediazione del giro 51**: avevo controllato il ponte, non il coordinatore |
| G52-02 | Bassa (oggettivo) | Nel conteggio del limite di caratteri manca l'a capo che separa le pagine: con limite 30 si restituivano 31 caratteri, dichiarati «non troncati» | Riprodotto (limite 30; 29, 31 e 40 erano già giusti) |
| G52-03 | Media | `url_locale` accetta porta non numerica o fuori intervallo, query e frammento. Un indirizzo salvato vuoto diventa in silenzio quello predefinito, contro l'arbitrato del giro 51 | Riprodotto. Nella stessa forma: credenziali nell'indirizzo, «:» senza porta, porta 0 |
| G52-04 | Bassa (oggettivo) | La dichiarazione introdotta al giro 51 dice «Aumenta il limite nelle impostazioni», ma quel limite non si può cambiare dall'interfaccia | Riscontrato. È anche questo un mio errore del giro 51 |

## Altro

- **§12.2, verifica delle rimediazioni del giro 51:**
  - G51-01: in parte, resta G52-03;
  - G51-02: chiusa;
  - G51-03: corretta nel produttore, non nel coordinatore (G52-01);
  - G51-04: chiusa.
- **Versione dell'API Anthropic.** La documentazione indica come più recente la 2026-10-21, mentre il codice usa la
  2023-06-01. Il revisore non lo conta come difetto, perché non è dimostrata un'incompatibilità.
- **Test di fallimento:**
  - T1: sì.
  - T2: sì, è G52-01.
  - T3, T5, T7: no.
  - T4: no nel suo ambiente, per le dipendenze mancanti.
  - T6: sì, è G52-04.
  - T8: no, con i limiti che dichiara.
