# Collaudo a occhio (Livello C) — lista chiusa

> Esito atteso scritto **prima** dell'esecuzione (§4.4). Si esegue riga per riga, prima su
> **Windows**, poi su **macOS** (D-003), e si registra l'esito. Una riga non eseguita tiene aperto
> il lavoro su quella riga. Servono due "utenti": il collaudo si fa con due installazioni (due PC,
> oppure due cartelle dati sullo stesso PC con l'opzione `--dati`).

Esecutore: ______________   Data: ____________   Versione (Impostazioni → Informazioni): ________

## A. Installazione e avvio

| N. | Azione | Esito atteso | Windows | macOS |
|---|---|---|---|---|
| A1 | Scaricare l'artefatto dalla pagina Actions del repository (job `windows` / `macos`) e verificare lo SHA-256 con `SHA256SUMS.txt` (`certutil -hashfile TutorProva.exe SHA256` / `shasum -a 256`) | gli hash coincidono | | |
| A2 | Avviare `TutorProva.exe` / aprire `TutorProva.app` | può comparire l'avviso SmartScreen ("PC protetto": *Ulteriori informazioni → Esegui comunque*) / Gatekeeper (macOS 15 e successivi: chiudere l'avviso, poi *Impostazioni di Sistema → Privacy e sicurezza → Apri comunque* e password, come nella guida §1). Dopo la conferma si apre il browser predefinito sulla pagina del programma | | |
| A3 | Avviare una seconda volta il programma mentre è già aperto | non parte un secondo programma: si apre una scheda del browser sullo stesso | ✓ secondo programma non avviato (Codex, livello B, 5/12); scheda nel browser predefinito vista da Massimo (8/12, 2222aec) | |
| A4 | Chiudere la scheda del browser e riaprire il programma | i dati inseriti sono ancora presenti | ✓ Massimo, 8/12, 2222aec: browser chiuso del tutto e programma riaperto con doppio clic; poi «Chiudi il programma» e riapertura: dati presenti, nessun primo avvio | |
| A5 | Impostazioni → "Chiudi il programma" | il programma si chiude; ricaricando la pagina il browser segnala che non risponde | | |

## B. Primo avvio (installazione "tutor")

| N. | Azione | Esito atteso | Win | Mac |
|---|---|---|---|---|
| B1 | Scegliere ruolo Tutor, nome | si passa al passo successivo | | |
| B2 | Nuovo percorso: anno `2026/27`, tipo posto comune, presa di servizio `01/09/2026` | accettato; un anno scritto `2026/28` viene rifiutato con un messaggio chiaro | | |
| B3 | Cartella di scambio: incollare il percorso di una cartella Drive/OneDrive sincronizzata → Verifica | "Cartella scrivibile" | ✓ Massimo, 6/12, eseguibile 2222aec | |
| B4 | Documenti: caricare il PTOF (PDF), il decreto, segnare un modulo come "Non disponibile" scrivendo "segreteria" nel campo | il PDF risulta caricato con "testo estratto da N pagine su M" (un Word: "documento Word senza numeri di pagina: testo letto da corpo, tabelle, caselle di testo, intestazioni e piè di pagina; note e commenti esclusi" — corretto al giro 8, G8-01); "Concludi" resta disabilitato e dice cosa manca finché tutte le voci obbligatorie non sono risolte | | |
| B4-bis | Premere "Non pertinente" su un documento obbligatorio con il campo vuoto, poi scrivere un motivo e ripremere | prima: messaggio "scrivi nel campo il motivo", voce non risolta; poi: "Segnato come non pertinente: <motivo>" | | |
| B5 | Verificare che il file originale del PTOF sulla propria cartella non sia stato modificato (data di modifica invariata) | invariato | | |

## C. Scadenzario

| N. | Azione | Esito atteso | Win | Mac |
|---|---|---|---|---|
| C1 | Aprire lo Scadenzario (percorso con presa di servizio 01/09/2026) | 24 compiti del modello nazionale; con data solo tre: N06 "Bilancio iniziale delle competenze" e N07 "Collaborare al bilancio iniziale del neoassunto" al 31/10/2026, natura "stimata"; N24 "Provvedimento del dirigente sull'esito del percorso" al 31/08/2027, natura «dalla norma»; gli altri 21 senza data *(esito atteso aggiornato il 6/12/2026 dopo il collaudo B, D-112)* | | |
| C2 | Cambiare lo stato di "Primo incontro di accoglienza" (entrambi) | il cambio si vede subito; il compito resta "in corso" finché anche il neoassunto non lo segna fatto | | |
| C3 | Provare a cambiare lo stato di "Bilancio iniziale" (del neoassunto) | il selettore è disabilitato e accanto si legge perché | | |
| C4 | (corretto al giro 6, G6-08) Aggiungere a mano un compito con la scadenza letta nel decreto (es. 14/12/2026, fonte "Decreto p. 4") | compare con colore e giorni mancanti corretti, natura «inserita a mano». (Corretto al giro 67, G67-02: anche un compito proposto dall'assistente e approvato ha natura «inserita a mano», D-054, e nessuna citazione viene dichiarata verificata, D-058: righe G) | | |
| C5 | Filtri "Solo quelli che aggiorno io" (prima «Solo i miei», D-111), "Da fare" | tutor: «Solo quelli che aggiorno io» mostra 11 compiti su 25 (Tutor, Entrambi e Scuola, non quelli del neoassunto); aggiungendo «Da fare» restano solo quelli non ancora fatti *(esito atteso aggiornato il 6/12/2026 dopo il collaudo B, D-112)* | | |

## D. Condivisione (serve l'installazione "neoassunto")

| N. | Azione | Esito atteso | Win | Mac |
|---|---|---|---|---|
| D1 | Sull'installazione neoassunto: primo avvio → "Ho ricevuto un percorso dal collega", stessa cartella di scambio | il percorso del tutor viene importato con i suoi compiti | | |
| D2 | Il neoassunto segna "Bilancio iniziale" fatto e sincronizza; il tutor sincronizza | il tutor vede il bilancio fatto | | |
| D3 | Entrambi segnano fatto "Primo incontro" e sincronizzano due volte | risulta "fatto" su entrambe le installazioni | | |
| D4 | Il neoassunto prova a modificare il titolo di un compito creato dal tutor | rifiutato con spiegazione | | |
| D5 | Modificare a mano il file `.tpx.json` del tutor nella cartella (cambiare una lettera) e sincronizzare dal neoassunto | messaggio che dice che il file «è stato alterato o copiato a metà» e «Nessuna modifica applicata»; nessun dato cambiato *(esito atteso aggiornato il 6/12/2026 dopo il collaudo B, D-112)* | | |

## E. Ore, giorni, punti aperti

| N. | Azione | Esito atteso | Win | Mac |
|---|---|---|---|---|
| E1 | Tutor: registrare 3 ore di peer to peer | contatore peer 3/12 | | |
| E1-bis | Neoassunto: registrare 7 ore di "Incontri propedeutici e di restituzione finale" | la scheda dice "di norma fino a 6" e "Oltre il limite ordinario di 6 ore" (non "mancano ore") | | |
| E2 | Tutor: provare a registrare ore "online" | categoria non selezionabile, con spiegazione | | |
| E3 | Neoassunto: giorni di settembre 26 servizio / 20 didattici | riepilogo 26/180 e 20/120 | | |
| E3-bis | Neoassunto: provare a inserire giorni per un mese fuori dall'anno scolastico (es. settembre dell'anno dopo) | il menu dei mesi offre solo settembre 2026 – agosto 2027: un mese fuori anno non si può scegliere (il rifiuto con «non appartiene all'anno scolastico» resta provato dai test automatici) *(esito atteso aggiornato il 6/12/2026 dopo il collaudo B, D-112)* | | |
| E4 | Aprire un punto aperto e chiuderlo con una risposta | stato "chiuso", visibile all'altro dopo la sincronizzazione | | |

## F. Esportazioni

| N. | Azione | Esito atteso | Win | Mac |
|---|---|---|---|---|
| F1 | Esporta Excel e aprirlo | si apre in Excel/Numbers; colonne e colori per "Chi" come nel programma | ✓ Massimo, 6/12, eseguibile 2222aec | |
| F2 | Esporta calendario e importarlo in Google Calendar o Outlook | un evento per ogni compito con data; nessuno per i compiti senza data | ✓ Massimo, 6/12, eseguibile 2222aec | |
| F3 | Backup; nuova installazione con `--dati` su cartella vuota; Ripristina | stessi dati | | |

## G. Assistente AI

| N. | Azione | Esito atteso | Win | Mac |
|---|---|---|---|---|
| G1 | Aprire Assistente senza attivarlo | spiegazione e interruttore; nessuna richiesta parte | | |
| G2 | Attivare, servizio "Ponte copia-incolla", estrattore scadenze sul decreto → Prepara messaggio → incollarlo in ChatGPT gratuito → incollare la risposta | compaiono proposte con citazione e «Riferimento indicato dall'assistente a pagina N: il programma non attesta…» (o «Citazione NON trovata nel documento»); mai «citazione trovata» (D-058) | ✓ Massimo, 7/12, 2222aec: 14 proposte da ChatGPT gratuito sul Patto, tutte «Riferimento indicato dall'assistente…», nessuna «citazione trovata»; risposta senza «}» finale rifiutata con messaggio chiaro | |
| G3 | Approvare una proposta, rifiutarne un'altra | solo l'approvata diventa compito, con fonte che cita il documento | | |
| G4 | Con una chiave API propria (OpenAI, Anthropic, oppure Gemini con un progetto con fatturazione attiva: la quota gratuita non va usata in Italia, vedi la guida; corretto al giro 68, G68-03): inserire la chiave, chiudere e riaprire il programma | la chiave è ancora presente (portachiavi del sistema) e non compare in nessun file della cartella dati | non eseguita a vista (8/12): Massimo non ha chiavi API (gli abbonamenti delle chat non le comprendono). Coperta a livello B da K1/K2 con chiave finta sul suo PC (salvata nel portachiavi, presente dopo il riavvio, eliminata). Decisione di Massimo, 8/12 | |
| G5 | Richiesta libera "Quali scadenze ci sono nel decreto?" | prima del primo invio compare l'avviso privacy; poi piano del Coordinatore e proposte da approvare | ✓ Massimo con Claude Code, 8/12, **dai sorgenti** (4f48cd0), con **Ollama llama3.1** invece di un servizio a chiave (decisione dell'8/12): avviso privacy, poi 4 proposte (piano, risposte, punto aperto); un passo scartato per schema (limite del modello, registro di Ollama senza tagli dopo D-114). Eseguibile compilato non provato | |
| G6 | Chiave errata | messaggio "chiave non valida", nessun blocco del programma | | |
| G7 | Servizio Ollama: indirizzo `http://192.168.1.10:11434` | rifiutato: "indica un indirizzo sul tuo computer" | | |
| G8 | Approvare una proposta la cui citazione non contiene la data proposta | il compito ha natura "utente" e la fonte termina con "[data non presente nella citazione]" | | |
| H1 | Tutor con tre percorsi: "Nuovo percorso" | compare il campo "Motivazione della deroga"; senza motivazione il percorso non si crea e il messaggio lo spiega | | |
| H2 | (audit giro 3) Su una installazione appena creata, al primo avvio: "Oppure: ripristina un backup" con il backup scaricato dall'altra installazione | il programma esce dal primo avvio con il profilo e i percorsi del backup; in Impostazioni c'è solo la spiegazione, nessun pulsante "Ripristina" | | |
| H3 | (audit giro 3) In qualunque campo data scrivere `31/02/2026`, poi `15/12/2026` | la prima è rifiutata con "scrivila come gg/mm/aaaa"; la seconda è accettata e mostrata come 15/12/2026; nessun testo inglese nel campo | | |
| H4 | (audit giro 3) Neoassunto: Giorni di servizio → registrare settembre, poi "Elimina settembre …"; sincronizzare | il mese sparisce anche dall'installazione del tutor dopo la sincronizzazione | | |
| H5 | (audit giro 3) Dopo il primo avvio, eliminare l'unico file del PTOF | rifiutato: "carica prima il nuovo file, oppure segna il documento…"; caricato un secondo file, il primo si elimina | | |
| H6 | (audit giro 3) Ponte copia-incolla, primo "Prepara messaggio" | compare l'avviso sulla privacy ("lo invii tu a quel servizio") prima del messaggio | | |
| H7 | (audit giro 3) Condivisione con la cartella impostata ma senza il file del collega: "Sincronizza ora" | in alto: "il file del collega non c'è ancora"; "Ultima lettura del file del collega": mai | | |
| H8 | (audit giro 4) Neoassunto con settembre registrato e non ancora sincronizzato; il tutor cambia l'anno del percorso (via API o seconda installazione) e sincronizza; poi sincronizza il neoassunto | in alto «Condivisione: parziale…»; l'anno resta quello vecchio e N24 mantiene il 31 agosto dell'anno vecchio; eliminato settembre e risincronizzato, anno e N24 passano al nuovo anno | | |
| H9 | (audit giro 4; riscritta il 6/12/2026, D-110: lo scenario originale non è più possibile perché i mesi li registra il neoassunto e l'anno lo cambia il tutor) Installazione del tutor, percorso 2026/27, due schede del browser aperte sulla sezione Ore dello stesso percorso. Nella prima: cambiare l'anno scolastico in 2027/28. Nella seconda, **senza ricaricarla**: registrare un'attività peer to peer con data 15/10/2026, poi una con data 15/10/2027 | la prima attività è rifiutata con «La data dell'attività deve essere nell'anno scolastico 2027/28 del percorso…»; la seconda è registrata; nessun dato incoerente (backup scaricato e ripristinato su un'installazione vuota senza errori) | | |
| H10 | (audit giro 5) Come H8, ma dal lato del tutor: il neoassunto registra settembre e sincronizza; il tutor cambia l'anno e preme «Sincronizza ora» in Condivisione | messaggio giallo «Sincronizzazione parziale: 1 aggiornamento del collega è in sospeso…», non «Sincronizzato»; sotto, l'avviso «Giorni di servizio di 2026-09 in sospeso…» | | |
| H11 | (audit giro 5) Caricare come documento della scuola un PDF senza pagine (per esempio esportato vuoto da un programma) e poi un Word con una tabella che ha due celle vicine con lo stesso testo | il PDF è rifiutato con «Il PDF non contiene pagine…»; nel Word, nel testo mostrato all'assistente (Prepara messaggio), le due celle compaiono entrambe | | |
| H12 | (audit giro 6) Caricare un Word con intestazione, piè di pagina, una tabella dentro una cella e una casella di testo; in Assistente → Prepara messaggio scegliere quel documento | la copertura dice «testo letto da corpo, tabelle, caselle di testo, intestazioni e piè di pagina; note e commenti esclusi»; nel messaggio preparato compaiono anche il testo dell'intestazione, del piè di pagina, della tabella interna e della casella *(esito atteso aggiornato il 6/12/2026 dopo il collaudo B, D-112)* | | |
| H13 | (audit giro 6) Caricare dal browser un file chiamato «Circolare n. 12 – attività.txt» | in Documenti il nome mostrato è esattamente «Circolare n. 12 – attività.txt» | | |
| H14 | (audit giro 6) Condivisione senza il file del collega: «Sincronizza ora» | «Esito dell'ultima sincronizzazione: in attesa del file del collega…», mai «riuscita»; esportando l'Excel con meno di 50 ore, nel foglio Ore la riga TOTALE ha esito «sotto la soglia» | | |
| H15 | (audit giro 7) Caricare un PDF scansionato (senza testo) e un Word; Assistente → Ponte → sceglierli → Prepara messaggio | sotto il messaggio: per il PDF «nessun testo disponibile … NON è stato fornito» (in giallo), per il Word «<nome>: testo unico (documento senza numeri di pagina); testo letto da corpo, tabelle, caselle di testo, intestazioni e piè di pagina; note e commenti esclusi» (nessuna dichiarazione di testo completo); nel messaggio la stessa frase | | |
| H16 | (audit giro 7) Impostazioni dell'assistente: incollare una chiave con uno spazio o un a capo in mezzo e salvare | messaggio «La chiave API contiene caratteri non ammessi…»; nessuna chiave salvata; in registro.log nessuna traccia della chiave | | |
| H17 | (audit giro 7) Ponte: incollare una risposta in cui una citazione è fatta solo di trattini («----------») e approvare la proposta | «Citazione NON riscontrata nel testo che il programma ha letto…»; il compito approvato ha nella fonte «[citazione non verificata]» *(esito atteso aggiornato il 6/12/2026 dopo il collaudo B, D-112)* | | |
| H18 | (audit giro 8) Caricare un Word con un commento; Assistente → Ponte → Prepara messaggio | la copertura del Word dice «testo letto da corpo, tabelle, … note e commenti esclusi», mai «incluso per intero»; la stessa frase in Documenti | | |
| H19 | (audit giro 8) Esportare l'Excel con un compito intitolato «#N/A» | in Excel la cella mostra il testo «#N/A» (allineato a sinistra come testo), non un errore | ✓ Massimo, 6/12, eseguibile 2222aec | |
| H20 | (audit giro 8) Ponte: bloccare gli appunti (per esempio browser con permesso negato) e premere «Copia» | messaggio rosso «Copia automatica non riuscita: il testo è selezionato…»; il testo nel riquadro è selezionato | | |
| H21 | (D-058) Ponte: approvare una proposta la cui citazione compare nel documento | la proposta dice «Riferimento indicato dall'assistente…, controllalo sull'originale»; il compito ha nella fonte «[riferimento indicato dall'assistente, da controllare sull'originale]» | | |
| H22 | (audit giro 27) Con due punti aperti: scrivere la risposta al primo senza chiuderlo, poi aggiungere un nuovo punto | il nuovo punto risulta aggiunto (messaggio «Salvataggio completato…»), il modulo si svuota, la risposta al primo punto è ancora scritta | | |
| H23 | (audit giro 28) Documenti: scrivere un motivo in una voce, premere «Segna non disponibile» e provare subito a correggere il motivo | durante il salvataggio la voce è grigia e non accetta testo; poi mostra «Non disponibile — da richiedere a …» con il motivo inviato | | |
| H24 | (audit giro 29) Procedura guidata, passo 3: compilare, premere «Avanti» e osservare i campi | i campi restano grigi con la scritta «Salvataggio in corso: i campi si riattivano appena è finito.» finché non compare il passo 4 | | |
| H25 | (audit giro 30) Passo 4: verificare una cartella, premere «Avanti» e subito provare «Salta» | durante il salvataggio «Salta», «Verifica» e «Indietro» sono grigi; si arriva al passo 5 con la cartella salvata, senza il messaggio «La condivisione resta spenta» | | |
| H26 | (audit giro 31) Assistente con chiave salvata: scrivere una nuova chiave, premere «Salva la chiave» e subito «Elimina la chiave» | durante il salvataggio «Elimina la chiave» è grigio; dopo, la chiave risulta salvata | | |
| H27 | (audit giro 32) Scadenzario: cambiare lo stato di un proprio compito e subito spuntare «Solo quelli che aggiorno io» | finché il cambio non è salvato il selettore di quel compito resta grigio, anche nella tabella filtrata, con «Salvataggio dello stato in corso…» | | |
| H28 | (audit giro 35) Assistente con servizio in rete mai usato: «Invia la richiesta», poi nell'avviso «Ho capito, continua» e subito «Annulla» o Esc | durante il salvataggio «Annulla» è grigio ed Esc non chiude; la richiesta parte solo dopo la conferma | | |
| H29 | (audit giro 37) Assistente: invia una richiesta (o, con il ponte, «Importa la risposta»), passa subito allo Scadenzario e torna all'Assistente prima della risposta | la scheda della richiesta è grigia con il motivo «… in corso»; alla risposta i comandi tornano attivi e la proposta creata compare in «Proposte dell'assistente» | | |
| H30 | (audit giro 38) Primo avvio, passo 5, checklist completa: «Segna non disponibile» su una voce facoltativa e subito «Concludi» | finché la conclusione è in corso «Concludi», «Indietro» e le voci restano grigi con il motivo; si arriva allo Scadenzario una volta sola | | |
| H31 | (audit giro 38) Ponte: «Prepara messaggio», passa subito allo Scadenzario, poi torna all'Assistente | il messaggio compare (come «Ultimo messaggio preparato…» se la vista è stata riaperta); se si resta nello Scadenzario, un avviso dice che il messaggio è pronto | | |
| H32 | (audit giro 39) Ponte con un subagente diverso dal primo (per esempio «pianificatore»): «Prepara messaggio», cambia sezione e torna; poi incolla la risposta della chat e «Importa la risposta» | l'intestazione del messaggio nomina il subagente usato e il selettore lo ripropone; l'importazione riesce. Spegnendo e riaccendendo l'assistente il messaggio non c'è più | | |
| H33 | (audit giro 41; corretto al giro 67, G67-02) Un'attività fuori dall'anno non si può più registrare a mano (D-078, prova H34): può arrivare dallo scambio, da un backup o da un cambio d'anno del percorso (corretto al giro 68, G68-04). Preparazione, non eseguita dall'autore nell'interfaccia: registra 2 ore di laboratorio con una data dell'anno del percorso; «Scarica il backup»; apri il file con un editor di testo e, nella tabella `attivita_oraria`, porta la `data` di quella riga al 1° settembre dell'anno scolastico precedente; in una cartella dei dati nuova (archivio vuoto) usa «Oppure: ripristina un backup». Poi, come neoassunto, apri la sezione Ore ed esporta lo scadenzario in Excel | le 2 ore non entrano nel totale; la riga è segnata «Fuori dall'anno scolastico: non conteggiata.» e sopra le barre c'è l'avviso; nel foglio «Ore» compare la riga «ATTENZIONE» con lo stesso avviso | | |
| H34 | (D-078) Neoassunto, sezione Ore: prova a registrare un'attività con la data del 31 agosto precedente all'anno del percorso; poi con il 1° settembre dell'anno del percorso | la prima è rifiutata con il motivo («La data dell'attività deve essere nell'anno scolastico …»); la seconda è registrata e conteggiata | | |

## K. Portachiavi reale, avvisi e messaggi d'errore (giri 58–71)

Righe aggiunte il 5/12/2026: le correzioni dei giri 58–71 sono state provate solo con portachiavi simulati e
cartelle di prova; qui si provano sul sistema vero.

| N. | Azione | Esito atteso | Win | Mac |
|---|---|---|---|---|
| K1 | Assistente → OpenAI: salvare una chiave di prova (`sk-collaudo-0000000000000000`), chiudere e riaprire il programma; poi cercare la voce `TutorProva` in Gestione credenziali (Windows) / Accesso Portachiavi (Mac) | dopo la riapertura «Una chiave è salvata (non viene mai mostrata).»; nel portachiavi del sistema c'è la voce per `openai` | | |
| K2 | «Elimina la chiave», poi ricontrollare il portachiavi del sistema e riaprire il programma | nessun avviso d'errore; la voce non c'è più nel portachiavi; riaprendo: «Nessuna chiave salvata.» | | |
| K3 | Solo Mac: bloccare il portachiavi di login (`security lock-keychain`), aprire l'Assistente | «Non è possibile verificare se una chiave è salvata…», l'avviso sulla chiave precedente e il pulsante «Elimina la chiave» (G61-02) | — | |
| K4 | Assistente → servizio Ollama → scrivere una domanda e premere «Invia la richiesta all'assistente» (senza aver mai dato il consenso) | l'avviso dice che con Ollama i dati sono elaborati sul computer e che i modelli «cloud» li inviano ai server di Ollama; non dice «un servizio esterno su internet» (G69-03) | | |
| K5 | A programma chiuso, sostituire la cartella `documenti` della cartella dei dati con un file omonimo; avviare | messaggio d'avvio che dice «al posto della sottocartella «documenti» c'è un file»; nessun errore tecnico grezzo (G69-02, G71-02) | ✓ Massimo, 8/12, 2222aec: finestra «Tutor & Prova»: «Errore di avvio: Non riesco a preparare la cartella dei dati del programma (…\dati_K5_massimo): al posto della sottocartella «documenti» c'è un file. Controlla la cartella, poi riprova. Non è stato possibile scrivere i dettagli in registro.log.» (Codex: PARZIALE, finestra non vista) | |
| K6 | Impostazioni dell'assistente: incollare una chiave con uno spazio in mezzo e salvarla; poi provare a usare l'assistente | rifiutata al salvataggio con «caratteri non ammessi»; nessuna chiave salvata (H16, G69-01) | | |

| K7 | (collaudo C, 7/12/2026, D-113) Ponte: importare una risposta con un compito che ha scadenza 22/12/2025 (percorso 2026/27); correggere la data in 15/03/2027 e poi rimettere 22/12/2025; approvare e aprire lo Scadenzario | accanto alla scadenza della proposta: «Data fuori dall'anno scolastico 2026/27 del percorso: controlla che il documento sia di quest'anno.», che sparisce con 15/03/2027 e ricompare; la proposta si approva; nella riga dello Scadenzario «Fuori dall'anno scolastico del percorso: controlla la data.» | ✓ Massimo con Claude Code, 8/12, dai sorgenti (4f48cd0) | |

Esito complessivo: ☐ superato ☐ non superato — righe non superate: ____________________
