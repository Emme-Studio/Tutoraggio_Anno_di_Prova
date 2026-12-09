// Contenuto della Parte 1 del collaudo su Mac (Pierotti). Righe del protocollo fra parentesi quadre.
module.exports = {
  parte: 1,
  prove: [
    {
      n: 1, righe: "A2", titolo: "Aprire il programma la prima volta",
      fare: [
        "Fai doppio clic sul file TutorProva-macos.zip che ti ha mandato Massimo: compare l'app TutorProva.",
        "Trascina TutorProva nella cartella Applicazioni.",
        "Apri Applicazioni e fai doppio clic su TutorProva.",
        "Se compare un avviso che dice che Apple non può verificare l'app, premi «Fine» (non «Sposta nel Cestino»). Poi apri Impostazioni di Sistema → Privacy e sicurezza, scorri in fondo e premi «Apri comunque»; conferma con la password del Mac o con Touch ID.",
      ],
      vedere: "Dopo la conferma si apre il browser su una pagina intitolata «Tutor & Prova — primo avvio».",
      scenari: [
        "Si è aperto subito, senza nessun avviso",
        "Avviso «Apple non può verificare…», poi aperto con «Apri comunque» (è il caso previsto)",
        "Messaggio «… è danneggiato e non può essere aperto» → fermati qui e avvisa Massimo",
        "Dopo «Apri comunque» non succede niente",
        "L'app parte ma il browser non si apre",
      ],
    },
    {
      n: 2, righe: "D1, B3", titolo: "Primo avvio: ricevere il percorso di Massimo", insieme: true,
      prima: "Massimo deve aver già creato il percorso sul suo computer e averlo sincronizzato nella cartella condivisa.",
      fare: [
        "Nella pagina del primo avvio scegli «Neoassunto», scrivi il tuo nome e premi «Avanti».",
        "Al passo «2. Da dove si parte?» premi «Ho ricevuto un percorso dal collega».",
        "Copia il percorso della cartella condivisa da Massimo: nel Finder fai clic destro sulla cartella, tieni premuto il tasto Opzione (⌥) e scegli «Copia … come nome percorso».",
        "Incolla il percorso nel campo (Cmd+V) e premi «Importa il percorso».",
        "Prosegui con i passi successivi fino a quello dei documenti (prova 3).",
      ],
      vedere: "Il percorso di Massimo viene importato: anno scolastico 2026/27, con i suoi compiti. Non compaiono errori.",
      scenari: [
        "Percorso importato senza problemi",
        "Messaggio che la cartella non esiste o non è utilizzabile (scrivi il testo nelle note)",
        "Messaggio che nella cartella non c'è nessun percorso (forse Massimo non ha ancora sincronizzato)",
        "Non riesco a trovare la cartella condivisa nel Finder",
      ],
    },
    {
      n: 3, righe: "B4, B5", titolo: "I documenti della scuola nel primo avvio",
      fare: [
        "Al passo «Documenti della scuola», in una voce premi «Carica il file» e scegli un PDF della scuola che hai sul Mac (per esempio il PTOF). Prima di caricarlo guarda nel Finder la sua data di modifica (clic destro → «Ottieni informazioni»).",
        "In un'altra voce scrivi «segreteria» nel campo e premi «Segna non disponibile».",
        "Guarda il pulsante «Concludi»: finché mancano voci obbligatorie deve restare grigio e dire cosa manca. Risolvi le voci (carica, «Segna non disponibile» o «Non pertinente» con un motivo) e premi «Concludi».",
        "Nel Finder ricontrolla la data di modifica del PDF che hai caricato.",
      ],
      vedere: "Accanto al PDF compare «testo estratto da N pagine su M». «Concludi» è grigio finché manca qualcosa, poi si attiva. La data di modifica del tuo PDF è la stessa di prima.",
      scenari: [
        "PDF caricato con «testo estratto da … pagine su …»",
        "«Concludi» grigio finché mancava qualcosa, poi attivo",
        "Data di modifica del PDF invariata",
        "Errore nel caricare il file (scrivi il testo nelle note)",
        "Un documento caricato per sbaglio che non riesco a togliere",
      ],
    },
    {
      n: 4, righe: "K8", titolo: "Dove stanno i dati",
      fare: ["Apri la sezione «Impostazioni» e guarda il riquadro «Informazioni»."],
      vedere: "C'è la riga «Cartella dei dati» con un percorso simile a /Users/<tuo nome>/Library/Application Support/TutorProva.",
      scenari: [
        "La riga c'è, con un percorso come quello indicato",
        "La riga c'è, ma con un percorso diverso (copialo nelle note)",
        "La riga non c'è",
      ],
    },
    {
      n: 5, righe: "C1", titolo: "Lo Scadenzario",
      fare: ["Apri la sezione «Scadenzario» e scorri l'elenco dei compiti."],
      vedere: "Ci sono i compiti del modello nazionale (24, più quelli che Massimo avesse aggiunto a mano). Solo pochi hanno una data: «Bilancio iniziale delle competenze» e «Collaborare al bilancio iniziale del neoassunto» al 31/10/2026; «Provvedimento del dirigente sull'esito del percorso» al 31/08/2027.",
      scenari: [
        "Elenco e date come indicato",
        "Numero di compiti diverso (scrivi quanti sono)",
        "Date diverse (scrivi quali)",
      ],
    },
    {
      n: 6, righe: "C3", titolo: "Un compito che non è tuo",
      fare: ["Nello Scadenzario trova «Collaborare al bilancio iniziale del neoassunto» (è un compito del tutor) e prova a cambiarne lo stato."],
      vedere: "Il menu dello stato è grigio e non si può usare; accanto c'è scritto perché.",
      scenari: [
        "Menu grigio con la spiegazione",
        "Menu grigio ma senza spiegazione",
        "Sono riuscito a cambiare lo stato",
      ],
    },
    {
      n: 7, righe: "C5", titolo: "I filtri dello Scadenzario",
      fare: [
        "Spunta «Solo quelli che aggiorno io».",
        "Poi spunta anche «Da fare».",
      ],
      vedere: "Con «Solo quelli che aggiorno io» restano i compiti tuoi e quelli «Entrambi» (17 se Massimo non ha aggiunto altro), non quelli del tutor né della scuola. Aggiungendo «Da fare» restano solo quelli non ancora fatti. In fondo alla tabella c'è scritto «N compiti mostrati su M».",
      scenari: [
        "I filtri funzionano come indicato",
        "Il numero dei compiti mostrati è diverso (scrivi quanti)",
        "Compaiono anche compiti del tutor o della scuola",
      ],
    },
    {
      n: 8, righe: "D2", titolo: "Segnare fatto il Bilancio iniziale e sincronizzare", insieme: true,
      fare: [
        "Nello Scadenzario, per «Bilancio iniziale delle competenze» scegli lo stato «Fatto».",
        "Vai nella sezione «Condivisione» e premi «Sincronizza ora».",
        "Avvisa Massimo: lui sincronizza sul suo computer e ti dice cosa vede.",
      ],
      vedere: "Da te il compito risulta «Fatto». Dopo la sua sincronizzazione, Massimo vede il Bilancio iniziale fatto.",
      scenari: [
        "Massimo vede il compito fatto",
        "Massimo non lo vede (scrivi cosa dice la sezione Condivisione, da te e da lui)",
        "Errore durante la sincronizzazione (scrivi il testo)",
      ],
    },
    {
      n: 9, righe: "C2, D3", titolo: "Primo incontro di accoglienza: lo segnate fatto tutti e due", insieme: true,
      fare: [
        "Tu segni «Fatto» su «Primo incontro di accoglienza tra tutor e neoassunto» e premi «Sincronizza ora».",
        "Massimo fa lo stesso sul suo computer.",
        "Tutti e due premete di nuovo «Sincronizza ora».",
      ],
      vedere: "Dopo il tuo «Fatto» il compito resta «In corso» come stato complessivo finché anche Massimo non lo segna. Alla fine risulta «Fatto» per tutti e due.",
      scenari: [
        "Prima «In corso», alla fine «Fatto» da tutti e due",
        "Da uno dei due resta «In corso» (scrivi da chi)",
        "Errore durante la sincronizzazione",
      ],
    },
    {
      n: 10, righe: "D4", titolo: "Provare a modificare un compito di Massimo", insieme: true,
      prima: "Massimo deve aver aggiunto a mano un compito «Compito di prova del tutor» e averlo sincronizzato; tu premi «Sincronizza ora».",
      fare: ["Nello Scadenzario trova «Compito di prova del tutor» e prova a premere «Modifica» per cambiarne il titolo."],
      vedere: "Il pulsante «Modifica» è grigio e accanto c'è scritto perché: il compito è stato definito dal tutor e solo lui può modificarlo.",
      scenari: [
        "«Modifica» grigio, con la spiegazione accanto",
        "«Modifica» attivo, ma al salvataggio la modifica viene rifiutata con una spiegazione",
        "La modifica è stata accettata",
        "Non trovo il «Compito di prova del tutor» (forse serve sincronizzare)",
      ],
    },
    {
      n: 11, righe: "A4", titolo: "Chiudere il browser e riaprire il programma",
      fare: [
        "Chiudi del tutto il browser (Cmd+Q).",
        "Riapri TutorProva da Applicazioni.",
      ],
      vedere: "Si riapre il browser con i tuoi dati (il percorso, i compiti segnati fatti). Non ricompare il primo avvio.",
      scenari: [
        "Dati presenti, nessun primo avvio",
        "È ricomparso il primo avvio",
        "Non si apre niente",
      ],
    },
    {
      n: 12, righe: "A3", titolo: "Aprire il programma due volte",
      fare: ["Con il programma già aperto, fai di nuovo doppio clic su TutorProva in Applicazioni."],
      vedere: "Si apre soltanto un'altra scheda del browser con lo stesso programma e gli stessi dati.",
      scenari: [
        "Nuova scheda, stessi dati",
        "Non succede niente",
        "Messaggio di errore (scrivi il testo)",
      ],
    },
    {
      n: 13, righe: "G1", titolo: "L'assistente, senza accenderlo",
      fare: ["Apri la sezione «Assistente AI» senza premere nulla."],
      vedere: "Una spiegazione di cosa fa l'assistente e il pulsante «Accendi l'assistente». Nessuna richiesta parte da sola.",
      scenari: [
        "Spiegazione e pulsante «Accendi l'assistente»",
        "La pagina è vuota o dà errore",
      ],
    },
    {
      n: 14, righe: "K1", titolo: "Salvare una chiave di prova nel portachiavi del Mac",
      fare: [
        "In «Assistente AI» premi «Accendi l'assistente».",
        "Nel campo «Servizio» scegli OpenAI e premi «Salva la scelta».",
        "Nel campo della chiave incolla esattamente: sk-collaudo-0000000000000000 (è una chiave finta, non funziona davvero) e premi «Salva la chiave».",
        "Chiudi il programma da Impostazioni → «Chiudi il programma» e riaprilo da Applicazioni. Torna in «Assistente AI».",
        "Apri l'app «Accesso Portachiavi» (Applicazioni → Utility, oppure cercala con Spotlight) e cerca «TutorProva».",
      ],
      vedere: "Dopo la riapertura: «Una chiave è salvata (non viene mai mostrata).». In Accesso Portachiavi c'è una voce «TutorProva» con account «openai».",
      scenari: [
        "Chiave ancora salvata dopo la riapertura",
        "Voce «TutorProva» presente in Accesso Portachiavi",
        "Il Mac mi ha chiesto il permesso di usare il portachiavi (scrivi cosa hai risposto)",
        "Dopo la riapertura la chiave non risulta più salvata",
      ],
    },
    {
      n: 15, righe: "K3", titolo: "Portachiavi bloccato (facoltativa)", facoltativa: true,
      fare: [
        "Apri l'app «Terminale» e scrivi esattamente: security lock-keychain ~/Library/Keychains/login.keychain-db  poi premi Invio.",
        "Nel programma, apri la sezione «Assistente AI» (se era già aperta, passa a un'altra sezione e torna).",
        "Per sbloccare il portachiavi alla fine: nel Terminale scrivi security unlock-keychain ~/Library/Keychains/login.keychain-db e la password del Mac (mentre la scrivi non si vede nulla, è normale).",
      ],
      vedere: "Il programma dice «Non è possibile verificare se una chiave è salvata…» e mostra comunque il pulsante «Elimina la chiave».",
      scenari: [
        "Messaggio «Non è possibile verificare…» e pulsante «Elimina la chiave»",
        "Il Mac ha chiesto la password del portachiavi",
        "Nessun messaggio particolare",
        "Non me la sono sentita di usare il Terminale (va benissimo: segna «Non fatto»)",
      ],
    },
    {
      n: 16, righe: "K2", titolo: "Eliminare la chiave di prova",
      fare: [
        "In «Assistente AI» premi «Elimina la chiave».",
        "In Accesso Portachiavi cerca di nuovo «TutorProva».",
        "Chiudi e riapri il programma, poi guarda «Assistente AI».",
      ],
      vedere: "Nessun messaggio di errore. In Accesso Portachiavi la voce «TutorProva» non c'è più. Dopo la riapertura: «Nessuna chiave salvata.».",
      scenari: [
        "Chiave eliminata, voce sparita, «Nessuna chiave salvata.»",
        "Messaggio di errore (scrivi il testo)",
        "La voce è ancora in Accesso Portachiavi",
      ],
    },
    {
      n: 17, righe: "A5", titolo: "Chiudere il programma",
      fare: [
        "In «Impostazioni» premi «Chiudi il programma».",
        "Poi ricarica la pagina del browser (Cmd+R).",
      ],
      vedere: "Compare «Programma in chiusura. Puoi chiudere questa scheda del browser.». Ricaricando, il browser dice che non riesce a collegarsi alla pagina.",
      scenari: [
        "Messaggio di chiusura e pagina non più raggiungibile",
        "La pagina funziona ancora dopo aver ricaricato",
        "Nessun messaggio dopo il clic",
      ],
    },
  ],
};
