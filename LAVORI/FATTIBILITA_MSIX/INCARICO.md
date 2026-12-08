# INCARICO — Prova di fattibilità del pacchetto MSIX (esecutore: Claude Code sul PC di Massimo, presidiato)

> Mandato autosufficiente, scritto l'8/12/2026 (decisione D-115). Committente: Massimo Mengozzi.

## 1. Perché

Windows (Smart App Control) blocca gli eseguibili di TutorProva non firmati. La strada scelta è il Microsoft Store:
Microsoft firma i pacchetti MSIX pubblicati. Prima di registrarsi allo Store bisogna sapere se il programma **funziona
dentro un pacchetto MSIX**. Questa prova lo stabilisce, oppure trova cosa impedisce di farlo.

## 2. Cosa questa prova NON può dimostrare

Un pacchetto installato in modalità sviluppatore non è firmato da Microsoft. Quindi **non prova** che Smart App Control
lo lasci passare: quello si vede solo con un pacchetto distribuito dallo Store, per esempio una pubblicazione privata.
Va dichiarato nell'esito.

## 3. Regole vincolanti

1. Lavora in `%USERPROFILE%\CollaudoTutorProva\msix\`. Non toccare `%APPDATA%\TutorProva` (installazione normale di
   Massimo) né le altre cartelle di `CollaudoTutorProva`.
2. **Stop e chiedi a Massimo prima di:**
   - attivare la Modalità sviluppatore di Windows;
   - installare strumenti, per esempio il Windows SDK o MSIX Packaging Tool;
   - installare o disinstallare un pacchetto;
   - **qualunque installazione di certificati**: da non fare, salvo sua decisione esplicita dopo che gliene hai spiegato
     l'effetto.

   Per ciascuna di queste spiega cosa cambia nel sistema e come si torna indietro.
3. Nessuna cancellazione: si sposta in `msix\_quarantena\`. Nessuna scrittura git, nessuna modifica al codice del
   programma. Se serve un file nuovo, per esempio il manifest del pacchetto, lo scrivi in `msix\` e lo riporti
   nell'esito: lo porterà nel repository la sessione che segue il progetto.
4. Solo chiavi API finte (`sk-collaudo-0000000000000000`). Controlla prima e dopo che il portachiavi non abbia voci
   `TutorProva` preesistenti, con il comando dell'incarico del collaudo B, §2.3. Se ce ne sono, non fare le prove sulle
   chiavi.
5. Regola 3.1: ciò che non è provato si scrive «non provato».

## 4. Materiale

- Eseguibile: usa **quello del commit 2222aec**, in
  `CollaudoTutorProva\bin\run47536189895\TutorProva-0.1.0-2222aec-windows\`. Sul PC di Massimo Smart App Control lo
  lascia partire, quindi la prova misura il pacchetto e non il blocco. Gli eseguibili successivi vengono bloccati.
- Repository: `CollaudoTutorProva\Tutoraggio_Anno_di_Prova` (ramo `sviluppo`), per leggere `tutorprova/avvio.py` e
  `tutorprova/config.py`: dove il programma scrive dati, blocco e registro.

## 5. Passi

1. Prepara il contenuto del pacchetto (layout) con `TutorProva.exe` e un `AppxManifest.xml` per un'applicazione desktop
   a fiducia piena (`runFullTrust`). Identità provvisoria: `MassimoMengozzi.TutorProva`, editore
   `CN=Massimo Mengozzi`. Logo segnaposto.
2. Con il permesso di Massimo: Modalità sviluppatore, poi `Add-AppxPackage -Register <layout>\AppxManifest.xml`.
3. Avvia il programma dal menu Start e verifica, riga per riga, con esito, evidenza e dove possibile le parole di
   Massimo:
   - **M1** si avvia e apre il browser sull'indirizzo locale;
   - **M2** primo avvio e salvataggio di un percorso; chiudi con «Chiudi il programma», riapri dal menu Start: dati
     presenti;
   - **M3** dove finiscono i dati. Un'app MSIX può vedere `%APPDATA%` reindirizzato in una cartella privata del
     pacchetto (`%LOCALAPPDATA%\Packages\<famiglia>\LocalCache\...`): registra il percorso **reale** dei file e cosa
     mostra il programma nella pagina delle impostazioni o del backup;
   - **M4** secondo avvio con il programma aperto: nuova scheda, nessun secondo server;
   - **M5** portachiavi: salva la chiave finta, riapri (presente), eliminala (assente); controlla con
     `cmdkey /list` e con keyring;
   - **M6** esporta Excel, calendario e backup: dove si salvano e se si aprono;
   - **M7** carica un PDF di prova e verifica che il testo estratto ci sia;
   - **M8** cartella di scambio: indica una cartella in `msix\scambio` e premi «Verifica»;
   - **M9** il messaggio di errore d'avvio (K5) nel pacchetto: con il programma chiuso, sostituisci `documenti` con un
     file **nella cartella reale trovata in M3** e riavvia.
4. Strumento di certificazione: se il Windows App Certification Kit è disponibile, o installabile con permesso, fallo
   girare sul pacchetto e riporta i risultati.
5. Alla fine, con il permesso di Massimo, disinstalla il pacchetto (`Remove-AppxPackage`) e riporta la Modalità
   sviluppatore com'era.

## 6. Uscite

`msix\ESITO.md`, con:

- esito di M1–M9;
- i file scritti (manifest e comandi);
- la sezione «Che cosa NON è stato provato», che comprende almeno Smart App Control e la pubblicazione nello Store;
- un elenco di **ciò che va cambiato nel programma o nella compilazione** perché funzioni nel pacchetto, se emerge
  qualcosa.

Poi la cartella `msix\evidenze\`.
