# ESITO — Collaudo C dai sorgenti (G5, K7), Claude Code presidiato da Massimo — 8/12/2026

## Riepilogo

| Riga | Esito |
|---|---|
| G5 con Ollama (dopo D-114) | **SUPERATA** — nessun nuovo «truncating input prompt»; un passo scartato per schema, limite di `llama3.1` |
| K7 (D-113) | **SUPERATA** |
| Osservazione «Salva la scelta» con testo nel ponte | **Caratterizzata** — protezione delle bozze (H22), non un difetto del ridisegno |

Nessuna modifica al codice, nessuna scrittura git, nessuna cancellazione. Cartella dei dati: `claude_code\dati_G5_K7`.

## Preparazione

- Repository: `%USERPROFILE%\CollaudoTutorProva\Tutoraggio_Anno_di_Prova`, ramo `sviluppo`, `git pull` eseguito.
  Commit: `4f48cd0 Incarico per Claude Code: G5 e K7 dai sorgenti sul PC di Massimo` (discendente di `c21ef23`:
  verificato con `git merge-base --is-ancestor`). Evidenza: `evidenze\commit.txt`.
- Ambiente: `claude_code\venv` (Python 3.12.10), `pip install -r requirements.txt` riuscito, nessun blocco di Windows.
- Avvio: `claude_code\venv\Scripts\python.exe -m tutorprova --dati claude_code\dati_G5_K7`, con il browser
  (porta 127.0.0.1:56972). Sul PC erano già in esecuzione altre copie di TutorProva di collaudi precedenti (73a22d2 su
  `dati_neo` e `dati_H_tempi`, 2222aec senza `--dati`): non toccate.
- Ollama 0.40.21, modello `llama3.1:latest`. Copia del registro prima delle prove: `evidenze\ollama_server_log_prima.log`
  (674 righe; ultimo «truncating input prompt» alla riga 632, delle 10:39 di stamattina).
- Primo avvio fatto da Massimo: tutor, percorso 2026/27, presa di servizio 01/09/2026, condivisione saltata.
  Massimo ha caricato i documenti veri della scuola (12 file, elenco e copertura in `evidenze\documenti_caricati.json`).
  Patto: due file nella voce «Modulo del patto»:
  - `timbro_2026 PATTO DI SVILUPPO PROFESSIONALE ENRICO MATTEI  cattedra  sostegno.pdf` — 4 pagine su 4 (caricato per
    sbaglio);
  - `timbro_2026-27 PATTO DI SVILUPPO PROFESSIONALE - MATTEI.pdf` — 4 pagine su 4 (quello da usare in G5).

## G5 con Ollama — SUPERATA

**Cosa ha fatto Massimo.** Assistente AI → Servizio Ollama → «Salva la scelta»; richiesta «Quali scadenze ci sono nel
Patto per lo sviluppo professionale?» con spuntato solo `timbro_2026-27 PATTO DI SVILUPPO PROFESSIONALE - MATTEI.pdf`
(4 pagine su 4) → «Invia la richiesta all'assistente».

**Cosa ha visto Massimo, con le sue parole:** «Passo 1 attese confermate tutte. Passo 2 tutte le attese confermate.»
Cioè: i campi Modello e Indirizzo sono comparsi dopo «Salva la scelta» senza ricaricare la pagina (l'osservazione nota
non si è ripresentata); l'avviso privacy di Ollama è comparso prima dell'invio; poi l'esito con le proposte.

**Evidenze.**
- `evidenze\G5_1_avviso_privacy.png`: «Avviso sulla privacy» per Ollama, con «Ho capito, continua» / «Annulla».
- `evidenze\G5_2_esito_e_proposte.png`: «4 proposte create (nessuna è ancora un dato: le decidi tu nella sezione
  Assistente AI).»; avviso «Passo 1 (estrattore_scadenze): la risposta non rispetta lo schema:
  risposta.compiti[0].scadenza: la data va scritta AAAA-MM-GG (ricevuto 'null'). risposta.compiti[0].citazione.pagina:
  deve essere un numero intero.»; copertura «incluse le pagine 1–4 su 4» (due volte); proposta 1 di 4 (risposta, lettore
  documenti) con «Citazione NON riscontrata nel testo che il programma ha letto…».
- `evidenze\G5_proposte.json` (lettura dell'API, nessuna scrittura): 4 proposte in attesa — 2 risposte del lettore
  documenti con citazioni `non_trovata`, 1 punto aperto, 1 risposta con il **piano** (note su 5 compiti del percorso,
  per esempio «Bilancio iniziale delle competenze entro il 31/10/2026»). Nessuna approvata né rifiutata.
- Registro di Ollama: `evidenze\ollama_server_log_dopo_G5.log`. Comando dell'incarico, ultime 12 righe:

```
541: … n_ctx_slot = 4096, n_keep = 4, task.n_tokens = 387
553: time=2026-12-08T10:39:44.661+01:00 level=WARN … msg="truncating input prompt" limit=2050 prompt=4333 keep=4 new=2050
576: … n_ctx_slot = 4096, n_keep = 4, task.n_tokens = 2050
614: … n_ctx_slot = 4096, n_keep = 4, task.n_tokens = 3931
632: time=2026-12-08T10:39:53.296+01:00 level=WARN … msg="truncating input prompt" limit=2050 prompt=4802 keep=4 new=2050
659: … n_ctx_slot = 4096, n_keep = 4, task.n_tokens = 2050
899: … new prompt, n_ctx_slot = 5120, n_keep = 4, task.n_tokens = 384
1133: … new prompt, n_ctx_slot = 11264, n_keep = 4, task.n_tokens = 4330
1171: … new prompt, n_ctx_slot = 11264, n_keep = 4, task.n_tokens = 3921
1413: … new prompt, n_ctx_slot = 8192, n_keep = 4, task.n_tokens = 3117
1657: … new prompt, n_ctx_slot = 11264, n_keep = 4, task.n_tokens = 3920
```

  Le righe 553 e 632 sono di stamattina (10:39, prima di D-114, già nel registro prima della prova). Le richieste di
  questa prova sono 5, dalle 18:11:44 alle 18:12:57 (righe 680–1676): **nessun nuovo «truncating input prompt»**;
  ogni richiesta ha chiuso con `truncated = 0` (righe 908, 1150, 1188, 1432, 1674); la finestra è stata chiesta per
  messaggio (`-c 5120`, `11264`, `11264`, `8192`, `11264`) e ogni prompt ci stava (384, 4330, 3921, 3117, 3920 token).
  Il messaggio da 4330 token, che stamattina veniva tagliato a 2050, ora entra intero. Tempi delle chiamate: 10,8 s,
  12,9 s, 10,0 s, 26,6 s, 15,5 s, nessuna attesa scaduta.

**Passo scartato e perché.** Passo 1 (estrattore_scadenze): scadenza `null` scritta come stringa `'null'` e pagina
della citazione non intera. Il registro esclude il messaggio tagliato (`truncated = 0`, prompt dentro la finestra),
quindi è il **modello che non segue lo schema** (limite di `llama3.1`), non un difetto del programma; il programma lo
scarta e lo dice. Le due citazioni «NON riscontrate» sono brani che il modello ha alterato (per esempio aggiungendo
«(pagina 2)» dentro il testo citato): il programma le segnala come deve.

**Nota sulle prestazioni (non è un difetto).** Poiché la finestra cambia da un messaggio all'altro, Ollama ricarica il
modello a quasi ogni richiesta (`msg="reloading model" reason="runner options changed"`, righe 911, 1191, 1435),
circa 3,5 s ciascuna. Da valutare a fine collaudo se arrotondare la finestra a pochi valori fissi.

## K7 — SUPERATA

**Cosa ha fatto Massimo.** Assistente AI → Servizio «Ponte copia-incolla» → «Salva la scelta» (la sezione non si è
ridisegnata: vedi l'osservazione sotto; Massimo ha ricaricato la pagina). Subagente «estrattore scadenze», solo il Patto
2026-27 spuntato → «Prepara messaggio». Incollata in «Risposta della chat» la risposta preparata a mano
(`evidenze\K7_risposta_preparata.json`: un compito con scadenza `2025-12-22`, citazione `null`; controllata prima con
`valida_uscita` del programma: 0 errori, 0 avvisi) e importata. Per raggiungere la proposta ha rifiutato le 4 proposte
di G5 (già salvate in `evidenze\G5_proposte.json`), perché le proposte si vedono una per volta. Poi i passi del
protocollo.

**Cosa ha visto Massimo, con le sue parole:** «Punto 6 attese confermate; punto 7 attese confermate punto 8 attese
confermate punto 9 confermate le attese punto 10 confermate le attese». Cioè: accanto alla scadenza 22/12/2025
l'avviso «Data fuori dall'anno scolastico 2026/27 del percorso…»; sparito con 15/03/2027; ricomparso con 22/12/2025;
proposta approvata; nello Scadenzario «Fuori dall'anno scolastico del percorso: controlla la data.»

**Evidenze.** `evidenze\K7_compiti.json` (lettura dell'API): compito «Consegnare il patto per lo sviluppo professionale
firmato», `scadenza` `2025-12-22`, `natura_scadenza` `utente`, `origine` `ai_approvato`, `fonte` «proposta
dell'assistente AI, senza citazione [citazione non verificata]». Proposte: 4 rifiutate (G5), 1 approvata (K7).
Schermate dei passi 6 e 10: non raccolte (esito dichiarato da Massimo a vista).

## Osservazione caratterizzata: «Salva la scelta» del servizio con del testo non salvato nella pagina

Nessuna correzione al programma (regola 4): solo caratterizzazione.

**Prova A (con testo).** Servizio Ponte, pagina ricaricata, `prova` scritto in «Risposta della chat», servizio cambiato
in Ollama → «Salva la scelta». Massimo: «comparsi i due messaggi attesi in alto a destra in due riquadri verdi»
(«Scelta salvata.» e «Salvataggio completato. Quello che stai scrivendo non è stato toccato: vedrai il dato aggiornato
dopo averlo salvato (o riaprendo la sezione).»); «non compaiono i campi modello e indirizzo di ollama»; «prova ancora
nel campo». La scelta risulta salvata: alla ricarica della prova B il servizio era Ollama.

**Prova B (controllo, senza testo).** Pagina ricaricata, nessun campo toccato, servizio cambiato da Ollama a Ponte →
«Salva la scelta». Massimo: «la sezione si ridisegna subito».

**Lettura.** Il comportamento è quello voluto dalla protezione delle bozze (H22), non un difetto del ridisegno:
`aggiornaDopoScrittura` (`tutorprova/static/app.js`, riga 463) ridisegna solo se non ci sono campi modificati
(`campiModificati`) fuori dalla scheda delle impostazioni; altrimenti lascia la pagina com'è e mostra il messaggio.
Lo stesso è successo all'inizio di K7 (Ollama → Ponte), quando nel campo «Cosa vuoi chiedere?» era rimasta la domanda
di G5: lì Massimo non ha fatto caso ai messaggi, quindi quel caso non ha un messaggio osservato.
**Da valutare come miglioria:** dopo il cambio di servizio la sezione mostra i comandi del servizio vecchio (ponte) con
quello nuovo già salvato; il messaggio è corretto ma dura 5 secondi e non dice che i campi del nuovo servizio
compariranno solo riaprendo la sezione. Il testo scritto nel ponte, peraltro, appartiene a un servizio che non è più
quello scelto.

## Osservazioni per le migliorie dopo il collaudo

1. **(Massimo, 8/12) Nel primo avvio non si può eliminare un documento caricato per sbaglio.** Nel passo 5
   («Documenti della scuola») ogni voce ha solo «Carica il file», «Segna non disponibile» e «Non pertinente».
   Riscontro nel codice: `rigaChecklist` in `tutorprova/static/app.js` non ha un pulsante di eliminazione; «Elimina»
   esiste solo nella tabella della sezione Documenti, dopo la conclusione del primo avvio (lì il documento va in
   quarantena nella cartella dei dati). Nella prova anche «Registro delle attività peer to peer» risulta caricato due
   volte con lo stesso nome.
2. **(Massimo, 8/12, K7) Le proposte dell'assistente si vedono una per volta, la più vecchia per prima**: per arrivare
   alla quinta bisogna approvare o rifiutare le quattro precedenti. Riscontro nel codice: `vistaProposte` in `app.js`
   mostra solo `tutte[0]` fra quelle in attesa, con «Proposta 1 di N», senza un modo per passare alla successiva.
   Schermata: `evidenze\K7_proposte_una_per_volta.png` («Proposta 1 di 5»).
3. **Ollama ricarica il modello a ogni cambio di finestra** (vedi G5, nota sulle prestazioni): circa 3,5 s in più per
   richiesta.
4. **Dopo «Salva la scelta» con del testo non salvato, la sezione resta sul servizio vecchio** (vedi l'osservazione
   caratterizzata): messaggio corretto ma di 5 secondi, nessuna indicazione che i campi del nuovo servizio compaiono
   solo riaprendo la sezione.
5. **(Massimo, 8/12) «Chiudi il programma» non chiede conferma e non dice quando la chiusura è avvenuta**: compare
   solo «Programma in chiusura. Puoi chiudere questa scheda del browser.» (vedi Chiusura). Da valutare se servono una
   conferma prima e un messaggio di chiusura avvenuta dopo.

## Chiusura

Massimo ha chiuso il programma da Impostazioni → «Chiudi il programma». Verifica dopo la chiusura: il processo è
terminato con codice 0; nessun processo con `claude_code\dati_G5_K7` nella riga di comando; porta 56972 non più in
ascolto; `http://127.0.0.1:56972/api/stato` non risponde. Massimo: «Niente tasti per confermare chiusura. Messaggio di
programma chiuso non visto». La schermata (`evidenze\chiusura_programma.png`) mostra sotto il pulsante il messaggio
«Programma in chiusura. Puoi chiudere questa scheda del browser.»: la chiusura parte al primo clic, senza conferma, e
la pagina non mostra poi un messaggio di avvenuta chiusura (la chiusura effettiva l'ha verificata Claude Code dal
sistema). L'uscita della console (`evidenze\programma_console.log`) è vuota: il programma non ha stampato nulla.
Le altre copie di TutorProva già in esecuzione prima della prova (collaudi precedenti e installazione normale 2222aec)
non sono state toccate e sono ancora attive.

## Che cosa NON è stato provato

- **L'eseguibile compilato** con D-113 e D-114: tutto è stato eseguito dai sorgenti (commit 4f48cd0), perché Windows
  blocca gli eseguibili nuovi non firmati.
- **G5 con servizi in rete** (OpenAI, Anthropic, Gemini): niente chiavi API per regola. Neppure il tempo d'attesa di
  120 s dei servizi in rete.
- **Il rifiuto di un messaggio troppo lungo per Ollama** (oltre 32768 token, «scegli meno documenti»): la prova ha usato
  solo il Patto di 4 pagine. Non provato a vista.
- **L'attesa di 300 s di Ollama al primo caricamento dopo l'installazione**: il modello era già stato usato stamattina;
  la chiamata più lunga è stata di 26,6 s.
- **Che il piano del Coordinatore sia comparso a vista nella proposta**: Massimo ha confermato «tutte le attese»; la
  proposta col piano risulta nell'API (`G5_proposte.json`), ma la schermata mostra solo la proposta 1 di 4.
- **Le schermate dei passi 6–10 di K7**: esito dichiarato da Massimo a vista, senza schermata.
- **L'avviso di D-113 nel modulo del compito a mano**: K7 copre la proposta e lo Scadenzario, non il modulo.
- **Cosa vede l'utente nella scheda dopo la chiusura** (per esempio se ricarica la pagina): la scheda non è stata
  ricaricata.
- **Il messaggio dopo «Salva la scelta» nel primo caso osservato** (Ollama → Ponte, inizio di K7): Massimo non ci ha
  fatto caso; il messaggio è stato osservato solo nella prova A.
- **Altri sistemi operativi** (colonna macOS).
