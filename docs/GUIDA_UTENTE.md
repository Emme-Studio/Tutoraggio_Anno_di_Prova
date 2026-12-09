# Tutor & Prova — guida per l'utente

> Nome del programma provvisorio. Versione della guida: 0.2 (30/11/2026). Schermate in `docs/schermate/`.

Il programma aiuta il **docente tutor** e il **docente neoassunto** a organizzare l'anno di
formazione e prova (DM 226/2022): chi deve fare cosa, entro quando, con quale modulo, e quante ore e
giorni mancano. Funziona sul tuo computer, senza account e senza internet. L'assistente AI è
facoltativo e parte spento.

Il programma **non sostituisce** i provvedimenti della tua scuola né le note ministeriali: le date e
le modalità le stabilisce la scuola. Il programma contiene solo le regole del DM 226/2022; il resto
lo leggi tu nei documenti della scuola, o te lo propone l'assistente, e lo approvi tu.

## 1. Installazione

**Windows.** Avvia `TutorProva.exe`. Alla prima apertura Windows può mostrare «PC protetto»:
scegli *Ulteriori informazioni → Esegui comunque*. Il programma non è firmato digitalmente, per
questo compare l'avviso.

**Mac.** Il programma non è firmato né autenticato da Apple, quindi alla prima apertura macOS lo blocca.
Scaricalo solo dalla fonte che ti ha indicato chi te lo fornisce. Poi:

1. fai doppio clic su `TutorProva.app`; quando macOS avvisa che non può verificarla, chiudi l'avviso
   (non spostare l'app nel Cestino);
2. apri **Impostazioni di Sistema → Privacy e sicurezza**, scorri fino alla sezione *Sicurezza* e premi
   **Apri comunque** accanto al nome dell'app;
3. conferma con la password del Mac; da quel momento l'app si apre normalmente.

Da macOS Sequoia (15) il vecchio metodo «tasto destro → *Apri*» non basta più. Non serve, e non è
consigliato, disattivare Gatekeeper per tutto il Mac. Le istruzioni di Apple: «Aprire le app in modo
sicuro sul Mac» (support.apple.com/102445).

Il programma apre il browser predefinito su una pagina locale (indirizzo `127.0.0.1`). Se lo avvii
di nuovo mentre è già aperto, si apre solo una nuova scheda. Se il browser non si apre, un messaggio indica
l'indirizzo da aprire a mano. Per chiuderlo: **Impostazioni →
Chiudi il programma**.

Ogni persona usa la **propria** installazione: il tutor sul suo computer, il neoassunto sul suo.

## 2. Primo avvio

1. **Chi sei?** Scegli *tutor* o *neoassunto* e scrivi il tuo nome. Il ruolo non si cambia più.
   Se invece hai un backup di questo programma (per esempio dal computer vecchio), usa **Oppure:
   ripristina un backup** nella stessa pagina: il programma riparte con i tuoi dati.
2. **Da dove si parte?**
   - *Nuovo percorso*: lo crea chi comincia per primo (di solito il tutor).
   - *Ho ricevuto un percorso dal collega*: se il collega ha già creato il percorso e condiviso la
     cartella di scambio, indichi la stessa cartella e il programma importa tutto.
3. **Dati del percorso**: anno scolastico (es. `2026/27`), scuola, nomi, tipo di posto (comune o
   sostegno), classe di concorso, data di presa di servizio, percentuale d'orario (100 se a tempo
   pieno; 0 non è ammesso). Le date si scrivono sempre come gg/mm/aaaa (per esempio 01/09/2026). Dalla data di presa di servizio il programma **stima** la scadenza del
   bilancio iniziale; la segna come «stimata». Un tutor può seguire fino a tre neoassunti; per un
   quarto il programma chiede la motivazione (il DM ammette la deroga «salvo motivata impossibilità»).
4. **Cartella di scambio con il collega**: incolla il percorso di una cartella condivisa con il
   collega (Google Drive o OneDrive sincronizzati sul computer) e premi **Verifica**.
   - Windows: apri la cartella in Esplora file, clic sulla barra degli indirizzi, Ctrl+C.
   - Mac: in Finder tasto destro sulla cartella, tieni premuto Opzione, *Copia … come nome percorso*.
   Puoi saltare questo passo: la condivisione resta spenta e lo vedi scritto in alto.
5. **Documenti della scuola**: per ogni voce carica il file (decreto di nomina, PTOF, regolamento,
   codice di comportamento, moduli di bilancio e patto, registro peer to peer, griglia Allegato A).
   Se non hai un documento, scrivi nel campo «Se non lo hai: a chi richiederlo, oppure perché non
   serve» e premi **Segna non disponibile** (a chi chiederlo) oppure **Non pertinente** (il motivo:
   per un documento obbligatorio il motivo è necessario).
   «Obbligatorio» qui vuol dire che **il programma** ne ha bisogno per organizzare il percorso: non
   è l'elenco dei documenti richiesti dal DM, che non ne prescrive uno.
   **Concludi** si attiva quando tutte le voci obbligatorie sono risolte; sotto vedi l'elenco di
   ciò che manca. I tuoi file originali non vengono toccati: il programma ne tiene una copia.
   Dopo il primo avvio, per sostituire il file di un documento obbligatorio carica prima il nuovo e poi
   elimina il vecchio: l'unico file di un documento obbligatorio non si elimina finché la voce non è
   risolta in un altro modo (non disponibile o non pertinente, con la nota).

## 3. Scadenzario

È la lista dei compiti. Il colore della colonna **Chi** dice a chi spetta:
verde = tutor, azzurro = neoassunto, arancione = tutti e due, grigio = scuola (segreteria o
dirigente; li aggiorna il tutor).

- **Scadenza** vuota = «non indicata nei documenti»: il programma non inventa date.
- **Natura** dice da dove viene la data: *documento*, *norma*, *stimata* (calcolata), *utente*
  (inserita a mano).
- **Giorni mancanti** si calcola sulla data di oggi; le scadenze passate e quelle entro 7 giorni sono
  evidenziate.
- **Stato**: cambi solo i compiti che spettano a te. Su quelli dell'altro il selettore è disattivato
  e accanto c'è scritto perché. I compiti «di tutti e due» risultano *fatti* solo quando li hanno
  segnati fatti entrambi.
- **Nuovo compito**: per aggiungere una scadenza letta nel decreto della tua scuola; scrivi nella
  fonte da dove viene (es. «Decreto p. 4»). Un compito lo modifica solo chi l'ha creato.
- Filtri: **Solo quelli che aggiorno io** (i compiti di cui puoi cambiare lo stato: per il tutor anche quelli
  della Scuola, che segue lui; per il neoassunto i suoi e quelli di tutti e due), **Da fare**, per fase.

## 4. Ore, giorni, punti aperti

- **Ore di formazione**: contatore delle 50 ore. Laboratori 12, peer to peer almeno 12 e online 20 sono
  soglie da raggiungere; gli incontri propedeutici e di restituzione finale sono «di norma fino a 6
  ore» (un tetto, non un minimo). Il tutor registra le ore di peer to peer, il neoassunto le altre.
  La data di una nuova attività deve essere nell'anno scolastico del percorso (1° settembre – 31 agosto): una data
  fuori dall'anno si rifiuta, con il motivo. Se un'attività fuori dall'anno c'è già (ricevuta dal collega, da un
  backup, o rimasta dopo un cambio d'anno del percorso), resta nell'elenco segnata «non conteggiata», non entra nelle
  soglie, e un avviso (anche nel foglio Excel) dice quante sono.
- **Giorni di servizio**: il neoassunto inserisce mese per mese (da settembre ad agosto dell'anno del
  percorso) i giorni di servizio e di attività didattica; il programma confronta il totale con 180 e 120, ridotti in proporzione se l'orario è
  ridotto (arrotondando per eccesso). Il mese si sceglie da un elenco che contiene solo i mesi dell'anno del
  percorso; un mese registrato per errore si toglie con **Elimina** (l'eliminazione arriva anche al tutor).
  L'anno scolastico di un percorso non si può cambiare finché ci sono giorni di mesi che non appartengono al
  nuovo anno: il programma li elenca e il neoassunto li corregge o li elimina prima.
- **Punti aperti**: le domande da fare alla scuola (es. «chi osserva chi nelle osservazioni?»). Si
  chiudono con la risposta; li modifica chi li ha aperti.

## 5. Condivisione con il collega

Ognuno scrive nella cartella di scambio un proprio file con i dati di cui è responsabile, e legge
quello dell'altro. Il programma sincronizza all'apertura, ogni 5 minuti e con **Sincronizza ora**.
Nessuno può cambiare i dati dell'altro: se un file è stato alterato, è incompleto o porterebbe i tuoi dati in uno
stato incoerente, il programma non applica nulla e te lo dice. I documenti caricati **non** passano dalla cartella di scambio.
In alto vedi lo stato della condivisione: «sincronizzata» se è arrivato tutto; «parziale» se una modifica del
collega resta in sospeso (per esempio il cambio dell'anno scolastico mentre qui ci sono ancora giorni di mesi che
non vi appartengono, o i giorni di un mese che qui non appartiene più all'anno): con **Sincronizza ora** compare il
messaggio «Sincronizzazione parziale» con il numero degli aggiornamenti in sospeso, e in Condivisione trovi gli
avvisi con cosa fare; la modifica si applica da sola alla sincronizzazione successiva, quando il motivo è risolto.

**Quello che stai scrivendo non si perde.** Se stai compilando un campo (un modulo, la risposta a un punto aperto,
il motivo di una voce della checklist) e arrivano aggiornamenti del collega, o termina un salvataggio fatto prima, la
sezione non viene ridisegnata: un messaggio ti dice che vedrai i dati aggiornati dopo aver salvato (o riaprendo la
sezione). Lo stesso vale se nel frattempo sei passato a un altro percorso.
Mentre un salvataggio è in corso, i campi che sta salvando (per esempio il motivo di una voce della checklist, la
chiave API, la risposta incollata, la proposta che approvi) restano grigi per un attimo, con la scritta «Salvataggio in corso»: così quello che correggi
non viene sostituito dalla risposta del salvataggio precedente. Se arrivano nuove proposte mentre ne stai
correggendo una, le vedrai dopo averla approvata o rifiutata.
Se l'assistente indica nel piano un compito che nel percorso non esiste, quell'indicazione viene scartata e un
messaggio ti dice quante ne sono state scartate; le altre note del piano mostrano il titolo del compito a cui si
riferiscono.

## 6. Assistente AI (facoltativo)

È spento finché non premi **Accendi l'assistente**. Puoi usarlo in tre modi:

- **Ponte copia-incolla** (gratuito, con qualunque chat: ChatGPT, Claude, Gemini…): scegli cosa far
  fare (es. «estrattore scadenze») e i documenti, premi **Prepara messaggio**, copialo nella tua
  chat, poi incolla la risposta e premi **Importa la risposta**. Il programma non invia nulla; prima del primo
  messaggio compare comunque un avviso, perché incollando il messaggio in una chat esterna lo invii tu.
  Incolla **solo il JSON** della risposta, oppure la risposta con **un unico blocco** ```json, purché il testo
  intorno al blocco non contenga parentesi { o [ (decisione D-086). Se la chat aggiunge altro testo o più blocchi,
  il programma rifiuta la risposta e ti dice come copiarla.
- **Servizio con chiave API** (OpenAI, Anthropic, Gemini; l'uso si paga al fornitore secondo i suoi prezzi). Per
  Gemini: i termini aggiuntivi di Gemini API (Google) prevedono che le applicazioni messe a disposizione di utenti
  nello Spazio economico europeo, in Svizzera o nel Regno Unito usino solo i servizi a pagamento, cioè una chiave di
  un progetto con un account di fatturazione attivo; la quota gratuita di Gemini non va quindi considerata
  utilizzabile con questo programma in Italia. Prima di attivarlo verifica i termini in vigore
  (ai.google.dev/gemini-api/terms) e il tuo caso con chi ti ha fornito il programma. Inserisci la
  chiave e **Salva la chiave** (copiala intera, senza spazi né a capo: altrimenti il programma la rifiuta). La
  chiave va nel portachiavi di Windows o del Mac, mai in un file, e non compare mai nel registro degli errori.
  Prima del primo invio compare un avviso: il testo dei documenti scelti viene inviato a quel
  servizio.
- **Ollama** (gratuito, se l'hai installato sul tuo computer). Attenzione: Ollama può usare anche
  modelli «cloud», che inviano i dati in rete; per questo, anche per Ollama, prima del primo invio
  compare l'avviso sulla privacy. Se vuoi che resti tutto sul computer, usa un modello scaricato e
  disattiva il cloud nelle impostazioni di Ollama.

Le richieste all'assistente vanno una alla volta: mentre una richiesta, una preparazione o un'importazione del ponte
è in corso, i comandi della scheda sono grigi e accanto compare il motivo, anche se cambi sezione e poi torni.
Quando arriva la risposta, i comandi tornano attivi e le proposte nuove compaiono nell'elenco.
Il messaggio preparato con il ponte resta disponibile nella sezione Assistente AI di quel percorso finché il
programma è aperto (anche se nel frattempo hai cambiato sezione); spegnendo l'assistente viene cancellato.

L'assistente **propone**, tu **decidi**: ogni proposta mostra il brano citato e il documento indicato. Il
programma **non dice mai** che il brano è nel documento: se lo trova nel testo che ha letto, lo presenta come
«Riferimento indicato dall'assistente», da controllare sull'originale; se non lo trova, ti avvisa («Citazione NON
riscontrata nel testo che il programma ha letto»): l'avviso riguarda il testo letto, non il documento originale. Il testo che il programma legge da un file può essere incompleto, per questo un riscontro
positivo non vale come verifica (decisione D-058). Del Word il programma legge corpo, tabelle, caselle di testo, intestazioni e piè di pagina, ma non le
note e i commenti: una scadenza scritta solo in una nota non arriva all'assistente. Sotto il messaggio preparato
trovi la copertura di ogni documento (la stessa frase che riceve la chat): «nessun testo disponibile» vuol dire che
quel documento non è stato fornito (per esempio una scansione senza testo). Puoi correggere i campi, poi
**Approva** o **Rifiuta**, una alla volta.
Nella fonte del compito approvato la citazione porta sempre un'avvertenza: «[riferimento indicato dall'assistente,
da controllare sull'originale]» se il brano compare nel testo letto, «[citazione non verificata]» se non compare o
manca. Una data proposta dall'assistente si registra sempre come **inserita da te** (natura «utente»),
anche quando il brano compare nel testo letto dal programma: la citazione resta nella fonte come riferimento, da controllare sul documento
originale. Il programma non presenta mai una data come «letta nel documento» sulla sola base del testo estratto
(decisione D-054).
**Ollama** si collega solo a un indirizzo del tuo computer.

## 7. Esportazioni e backup (Impostazioni)

- **Esporta in Excel**: lo scadenzario con gli stessi colori, più ore e punti aperti. Un testo che
  comincia con «=» resta testo, non diventa una formula.
- **Esporta il calendario (.ics)**: un evento per ogni compito con data, da importare in Google
  Calendar o Outlook.
- **Scarica il backup**: il backup contiene i dati e il testo estratto dei documenti, ma non i file dei
  documenti caricati. Il ripristino si fa solo su un'installazione vuota, cioè al primo avvio («Oppure:
  ripristina un backup»), per non sovrascrivere nulla.

## 8. Dove sono i dati

- Il percorso esatto è indicato in **Impostazioni → Informazioni → Cartella dei dati**.
- Windows: `%APPDATA%\TutorProva` · Mac: `~/Library/Application Support/TutorProva`.
- Versione installata dal **Microsoft Store**: la cartella è privata del pacchetto, sotto
  `%LOCALAPPDATA%\Packages\…\LocalCache\Roaming\TutorProvaStore`, ed è separata da quella della versione normale.
  Per portare i dati dalla versione normale a quella dello Store: nella versione normale **Impostazioni → Scarica il
  backup**; poi, al primo avvio della versione dello Store, **«Oppure: ripristina un backup»**.
- `registro.log` nella stessa cartella contiene gli eventuali errori: è utile allegarlo quando si
  chiede assistenza.

## 9. Limiti noti della versione 0.1

- Le date annuali (nota ministeriale, piattaforma INDIRE, incontri territoriali) non sono nel
  programma: vanno dai documenti della scuola.
- Gli eseguibili non sono firmati digitalmente.
- I servizi AI reali non sono stati provati con chiavi vere durante lo sviluppo, ma solo contro
  server simulati; il ponte copia-incolla è provato nei test automatici con risposte simulate. La
  prova con chat e chiavi vere è nella lista di collaudo (righe G2–G6), non ancora eseguita.
