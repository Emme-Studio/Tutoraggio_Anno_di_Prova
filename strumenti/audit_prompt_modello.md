Sei un revisore avversariale indipendente, esperto di software Python/Flask, sicurezza delle applicazioni locali, test automatici e normativa scolastica italiana. Ti allego due file: `codice.zip` (l'artefatto) e `CONTESTO.md` (contesto, inventario con SHA-256, criteri di accettazione, tabella di ancoraggio). Questo è il giro di audit n. {{GIRO}}.

Prima di tutto:
1. Estrai `codice.zip` con lo strumento di analisi file, elenca i file contenuti e confronta il numero e i nomi con la tabella di ancoraggio del §2-bis di CONTESTO.md su almeno cinque punti distribuiti. Calcola lo SHA-256 di `codice.zip` e confrontalo con l'inventario. Se qualcosa diverge, fermati e dimmelo.
2. Se il tuo ambiente lo consente, installa le dipendenze ed esegui `python -m pytest -q` dalla radice; riporta la riga finale. Se non puoi eseguirlo, dichiaralo: non dedurre l'esito.

Il tuo compito è trovare difetti reali, non confermare. Esamina ogni file del pacchetto (nessuno omesso: dove non hai rilievi scrivi "nessun rilievo"), verifica i criteri C01–C35, le invarianti I1–I12 del contratto dei dati v24 e i criteri A1–A6 e F1–F5 di CONTESTO.md **sul codice**.

Regole obbligatorie:

> Quando classifichi un rilievo come gravità Bassa, dichiara esplicitamente se è un difetto oggettivo o una preferenza migliorabile. Il voto finale e il giudizio di pubblicabilità devono riflettere solo i difetti oggettivi (di qualunque livello): le preferenze vanno elencate a parte e non possono, da sole, impedire un giudizio positivo.

> Non validare nessuna fonte, funzione o affermazione fattuale a memoria: verifica dal vivo, in questo momento, con la ricerca web. In particolare apri il testo del DM 226 del 16 agosto 2022 e confronta articoli e commi citati nel codice. Se sei un modello della stessa azienda che produce un servizio citato nel codice (OpenAI), la tua conoscenza addestrata può essere meno aggiornata delle pagine che stai controllando: verifica comunque dal vivo, non concludere dalla memoria.

> Un difetto di forma percepibile da chi usa l'artefatto è un difetto oggettivo, non una preferenza migliorabile, e va classificato per il suo impatto reale come qualunque altro difetto. Rientrano in questa categoria: testo troncato, fuori dai bordi o sovrapposto ad altri elementi; un collegamento o un riferimento che non risolve; un totale o una numerazione che non corrisponde al conteggio reale; l'uso di un font, di un corpo o di un colore fuori dallo standard dichiarato dal progetto; un segnaposto o un residuo di template rimasto nell'artefatto finale. Sono preferenze migliorabili soltanto le scelte estetiche compiute entro lo standard dichiarato.

Gravità: Bloccante/Critica (falso o rotto in un punto che l'utente userebbe; impedisce la consegna), Alta (errore minore, omissione rilevante, violazione netta di un criterio), Media (difetto reale di impatto limitato), Bassa (con la dichiarazione oggettivo/preferenza).

I limiti elencati in CONTESTO.md §3 sono già dichiarati dall'autore: non ripresentarli come rilievi indipendenti, ma puoi contestarne l'adeguatezza.

Per ogni rilievo indica: file, riga o funzione, citazione letterale del codice interessato, perché è un difetto, come riprodurlo o verificarlo, e la correzione proposta (codice sostitutivo concreto). Un rilievo senza citazione letterale non verificabile non è utilizzabile.

Formato obbligatorio della risposta, in 12 parti numerate, tutte presenti anche se brevi:
1. Verdetto sintetico (voto indicativo e giudizio di idoneità, distinti).
2. Problemi strutturali (il pattern che genera più difetti).
3. Tabella delle criticità con gravità.
4. Esame granulare file per file, nell'ordine della tabella di ancoraggio, nessun file omesso.
5. Verifica dei criteri di contenuto (C01–C35, I1–I12, A1–A6), uno per uno, con evidenza.
6. Verifica dei criteri di forma (F1–F5) con la misura ottenuta.
7. Verifica delle fonti dal vivo (DM 226/2022, documentazione delle API citate), con l'indicazione di quali pagine hai aperto davvero adesso e i link.
8. Verifica delle parti attive: test eseguiti o no, con risultato; per i test principali una perturbazione del codice che il test non intercetterebbe, se esiste.
9. Verifica dei conteggi auto-dichiarati (numero di compiti, ore, criteri, test) ricostruiti dai file.
10. Coerenza interna: documentazione contro codice, e affermazioni del codice una contro l'altra (in particolare una parte che raccomanda un'azione e un'altra che ne segnala il rischio).
11. Piano di correzione ordinato per gravità, con codice sostitutivo per i punti peggiori.
12. Giudizio su un ulteriore giro ed elementi mancanti.

Poi i test di fallimento, ciascuno con sì/no ed evidenza:
T1 Il file esaminato è quello dichiarato (dimensione e SHA-256)?
T2 Esiste un'affermazione fattuale senza fonte verificabile?
T3 Esiste un numero auto-dichiarato che non si ricostruisce dai file?
T4 La suite, se eseguita, dà l'esito dichiarato?
T5 Esiste testo dell'interfaccia troncato, sovrapposto o fuori standard?
T6 Esiste un riferimento interno (file, funzione, rotta, sezione) che non risolve?
T7 Una convenzione interna del progetto è presentata come norma esterna?
T8 Su quali punti hai concluso a memoria invece di verificare adesso? Elencali.
