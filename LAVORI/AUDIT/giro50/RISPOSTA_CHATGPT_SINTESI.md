# Audit giro 50 — sintesi della risposta di ChatGPT

- **Conversazione:** https://chatgpt.com/c/6b109bc4-f88c-83eb-94ff-bbe1ee7c2f60
- **Commit esaminato:** `d129a1d`, cioè il codice di `eb6b083` più le evidenze CI. Contratto v27.

**Com'è arrivata la risposta.** Il primo messaggio (33 682 caratteri letti) si è interrotto a metà del §11. Dopo
il ricaricamento della pagina il messaggio non si vedeva più. Ho quindi chiesto al revisore di completare in testo
semplice il §11, il §12 e T1–T8, ripetendo in testa il bilancio. Il bilancio ripetuto coincide con quello del primo
messaggio: Critici 0, Alti 0, Medi 3; G50-01, G50-02 e G50-03, tutti Medi. Il completamento (11 690 caratteri) è
stato letto per intero.

**Cosa non ho letto.** Non ho aperto l'allegato del revisore `Audit50_inventario_granulare.md`.

## Controlli d'arbitrato preliminari

- **E2, superato:** 261 file su 261, impronte coincidenti, SHA-256 esatto (`1e520fff…c1e186`).
- **E1, applicabile in parte.** Il revisore non segnala né Alti né Critici, ma riporta tre Medi riprodotti, quindi
  l'esame c'è stato. Due rilievi sono riprodotti eseguendo il codice. Il terzo, G50-03, è verificato sul testo
  del codice.
- **E10:** i tre rilievi sono riprodotti dall'autore con test rossi sul commit congelato (`ROSSO_SU_d129a1d.txt`).

## Verdetto

- **Voto:** 8,7/10 (giro 49: 8,0).
- **Nessun Critico e nessun Alto.** È la prima volta dal giro 44.
- **Criterio di stop:** non ancora soddisfatto, perché i tre Medi vanno chiusi o rimandati con un motivo.
- **Suite:** il revisore non ha potuto installare Flask. Ha eseguito 95 test indipendenti, tutti verdi.

**Indicazione strutturale del revisore:** una validazione corretta a un livello viene presa per sufficiente anche ai
livelli successivi. Per esempio, nel giro 49 si controllava che le impostazioni fossero un oggetto JSON, ma non che
i singoli campi fossero del tipo giusto.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G50-01 | Media | Il file delle impostazioni può essere un oggetto valido ma con campi del tipo sbagliato (per esempio `ai_modello` scritto come testo invece che come elenco di modelli). In quel caso `_servizio_pronto` solleva AttributeError, oppure un numero arriva fino alla chiamata del servizio | Riprodotto. Nella stessa forma: `ai_attiva`, `ai_servizio`, `ai_privacy_ok`, `ollama_url` e `max_caratteri_documento` non venivano controllati in lettura |
| G50-02 | Media | Un oggetto JSON valido che contiene ``` dentro una stringa viene rifiutato come «blocco aperto e mai chiuso» | Riprodotto |
| G50-03 | Media | «Citazione NON trovata nel documento»: l'esito riguarda solo il testo letto dal programma nella posizione indicata, non il documento originale. Il commento D-058 nella riga precedente dice proprio questo | Riscontrato. Lo stesso testo compariva nella guida |

## Altro

- **Fonti consultate dal revisore:** il DM 226/2022, aperto su FUTURA e su una copia PDF, con i 24 compiti
  coerenti. Le API dei quattro servizi. I modelli predefiniti, tutti riscontrati.
- **Versione delle API Anthropic.** Il revisore nota che la documentazione Anthropic riporta una versione dell'API
  più recente di quella usata dal codice. Precisa che questo da solo non rende invalida la versione usata. Non lo
  conta come rilievo.
- **Suggerimenti sui test** (non classificati come rilievi):
  - C01: il test sulla natura delle soglie esiste già dal giro 47 (`test_g47_natura_delle_soglie_orarie`).
  - C02: una tabella indipendente degli articoli. Resta non fatta, come dichiarato nel giro 47.
- **§12.** Il revisore suggerisce di non ripetere all'infinito audit sugli input anomali. Dopo la chiusura dei
  rilievi propone invece un collaudo operativo con casi d'uso reali. Indica anche che accettare solo JSON puro nel
  ponte eliminerebbe una famiglia di problemi, ma che la decisione spetta al committente.
- **Decisione del committente.** Il committente ha deciso il 2 dicembre alle 23:56. Ha scelto la **C**: si
  accetta solo il JSON, oppure un unico blocco ```json con il testo intorno privo di parentesi (D-086). È applicata
  in questa rimediazione.
- **Test di fallimento:**
  - T1: sì.
  - T2: sì, è G50-03.
  - T3: no.
  - T4: non verificabile per intero.
  - T5, T6, T7: no, limitatamente a ciò che ha verificato.
  - T8: no, con i limiti elencati.
