# BLOCCHI W1B (bivi, non blocchi: nessuna modifica a file altrui richiesta)
1. `esporta` per un ruolo non creatore del percorso scrive `"percorso": {}` (non `null`, non omesso): tipo stabile, nessun dato condiviso.
2. `importa_percorso`: `crea_percorso` apre una propria transazione, quindi la creazione e l'applicazione non sono una transazione unica. Scelta: l'applicazione e' atomica; se fallisce, il percorso appena creato viene cancellato (`DELETE`, con cascata), cosi' non resta nulla a meta'. Imposta `cartella_scambio` locale = cartella da cui si importa e `rev = 0` per far applicare il file.
3. Stato nel file per un compito inesistente localmente (compito del ruolo locale): ignorato con avviso, come da incarico.
4. Record con autore diverso dal ruolo che scrive il file, o con id gia' presente con altro autore/percorso: ignorati con avviso, mai applicati e mai errore (il file resta applicabile per il resto).
5. Attivita' con categoria non registrabile dal ruolo remoto, e giorni di servizio in un file del tutor: ignorati con avviso (I5).
6. `sincronizza` restituisce il riepilogo di lettura piu' la chiave `file_scritto` (non definita dall'incarico).
7. Cartella di scambio inesistente: errore leggibile, la cartella non viene creata (potrebbe essere un'unita' sincronizzata non montata).
8. Il file temporaneo si chiama `.<nome finale>.<uuid>.tmp` nella stessa cartella e viene sempre rimosso.
