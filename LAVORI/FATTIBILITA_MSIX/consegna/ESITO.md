# ESITO — Prova di fattibilità del pacchetto MSIX (D-115), Claude Code presidiato da Massimo — 8/12/2026

## Riepilogo

**Il programma funziona dentro un pacchetto MSIX desktop a fiducia piena (`runFullTrust`): M1–M9 superate.**
Strumento di certificazione: esito complessivo WARNING (un test facoltativo non superato, un avvertimento DPI).
Non dimostrato: che Smart App Control lasci passare il pacchetto firmato dallo Store (vedi §2 dell'incarico e «Che
cosa NON è stato provato»).

| Riga | Esito |
|---|---|
| M1 avvio e browser | SUPERATA |
| M2 primo avvio, chiusura, riapertura | SUPERATA |
| M3 dove finiscono i dati | SUPERATA — dati reindirizzati in `Packages\…\LocalCache`; il programma non mostra il percorso |
| M4 secondo avvio | SUPERATA |
| M5 portachiavi | SUPERATA |
| M6 esportazioni | SUPERATA (apertura verificata sui file, non a vista in Excel) |
| M7 PDF e testo | SUPERATA |
| M8 cartella di scambio | SUPERATA |
| M9 errore d'avvio | SUPERATA — il messaggio cita il percorso virtuale |
| WACK | WARNING |

Nessuna modifica al codice, nessuna scrittura git, nessuna cancellazione da parte di Claude Code (ciò che è stato
tolto è in `msix\_quarantena\`). La cartella privata del pacchetto l'ha rimossa Windows con la disinstallazione,
dopo la copia in `evidenze\dati_pacchetto_copia\` (12 file, 13 695 090 byte).

## Preparazione

- Repository `CollaudoTutorProva\Tutoraggio_Anno_di_Prova`, ramo `sviluppo`, `git pull`: commit `c7d2c32`.
- Stato iniziale del sistema (`evidenze\preliminari.txt`): Windows 11 Pro build 26300; Smart App Control attivo
  (`VerifiedAndReputablePolicyState = 1`); Modalità sviluppatore spenta (valori `AppModelUnlock` assenti); nessun
  pacchetto `*TutorProva*`; Windows SDK assente (niente MakeAppx, SignTool, App Certification Kit); portachiavi
  `TutorProva` vuoto (keyring: tutti `False`; `cmdkey /list`: 0 voci).
- Eseguibile: `bin\run47536189895\TutorProva-0.1.0-2222aec-windows\TutorProva.exe`, SHA-256 `5f1cadfa…22cc`, coincide
  con `SHA256SUMS.txt`; x64, sottosistema GUI, PyInstaller a file unico. Copiato in `msix\layout\` (stesso hash).

## Decisione presa durante la prova: cartella dei dati del pacchetto (soluzione A)

`%APPDATA%\TutorProva` (installazione normale di Massimo) esiste, con `archivio.sqlite3`. Per la documentazione
Microsoft un'app MSIX modifica sul posto i file **già esistenti** in AppData e reindirizza solo quelli nuovi: avviato
senza `--dati`, il pacchetto avrebbe aperto e modificato l'archivio reale (vietato dalla regola 1). Il rischio l'ha
sollevato la copia di sessione aperta per sbaglio (ferma, non ha cambiato nulla); Claude Code l'ha verificato e
Massimo ha scelto la soluzione A: il manifest avvia il programma con
`--dati C:\Users\utente\AppData\Roaming\TutorProvaMSIX` (cartella **nuova** sotto AppData\Roaming, attributo
`uap10:Parameters`). Così M3 osserva il reindirizzamento senza toccare l'archivio reale. Nel pacchetto per lo Store
l'attributo va tolto.

## Registrazione

- Primo tentativo con la Modalità sviluppatore ancora spenta: `0x80073CFF` («richiesta una licenza di sviluppatore…
  o un sistema abilitato per il trasferimento tramite sideload»; origine `Unsigned`). Nessun pacchetto registrato.
- Massimo ha attivato la Modalità sviluppatore (Impostazioni, `ms-settings:developers`): `AllowDevelopmentWithoutDevLicense = 1`.
- `Add-AppxPackage -Register …\msix\layout\AppxManifest.xml`: riuscita. `MassimoMengozzi.TutorProva_0.1.0.0_x64__rn425wgyff5kw`,
  famiglia `MassimoMengozzi.TutorProva_rn425wgyff5kw`, `IsDevelopmentMode True`, `SignatureKind None`, `Status Ok`,
  `InstallLocation` = `msix\layout`. Nessun certificato installato. Evidenza: `evidenze\registrazione.txt`.

## Righe

### M1 — si avvia e apre il browser — SUPERATA
Avvio dal menu Start («Tutor & Prova», icona «TP»). Massimo: «Sì, è partito», indirizzo `http://127.0.0.1:61229/`.
Processi `TutorProva.exe` da `msix\layout` con `--dati C:\Users\utente\AppData\Roaming\TutorProvaMSIX` (padre e figlio
del bootloader PyInstaller); porta 61229 in ascolto su 127.0.0.1. Smart App Control non ha bloccato (eseguibile 2222aec,
già ammesso fuori dal pacchetto: vedi «Che cosa NON è stato provato»).

### M2 — primo avvio, chiusura, riapertura — SUPERATA
Primo avvio completato (tutor, 2026/27, 01/09/2026, 8 documenti veri caricati), Scadenzario raggiunto. «Chiudi il
programma» → registro «2026-12-08T19:21:49 Arresto regolare.», processi terminati, porta 61229 chiusa. Riapertura dal
menu Start: Massimo: «Nuovo indirizzo (http://127.0.0.1:62034/) direttamente nello scadenzario». Osservazione di
Massimo: la scheda del browser della prima sessione resta aperta e va chiusa a mano (comportamento previsto, il
programma lo dice: «Puoi chiudere questa scheda del browser»; uguale fuori dal pacchetto).

### M3 — dove finiscono i dati — SUPERATA (con un'osservazione da cambiare)
- Il programma scrive in `C:\Users\utente\AppData\Roaming\TutorProvaMSIX` (argomento `--dati`), ma quella cartella
  **non esiste** sul disco. Percorso **reale**:
  `C:\Users\utente\AppData\Local\Packages\MassimoMengozzi.TutorProva_rn425wgyff5kw\LocalCache\Roaming\TutorProvaMSIX\`
  con `archivio.sqlite3` (+ `-wal`, `-shm`), `avvio.lock`, `istanza.lock`, `registro.log`, `documenti\` (8 PDF).
  Elenco completo in `evidenze\M3_dati.txt`.
- L'archivio reale `%APPDATA%\TutorProva\archivio.sqlite3` è rimasto fermo alle 18:36:31 (prima della prova).
- Cosa mostra il programma: **nessun percorso**. Impostazioni ha solo Esporta, Ripristinare un backup, Chiudi il
  programma, Informazioni (`evidenze\M3_impostazioni_senza_cartella.png`; Massimo: schermata delle Impostazioni). I
  messaggi d'errore dicono «registro.log nella cartella dei dati» senza dire dove sia: nel pacchetto la cartella è
  quella nascosta sotto `Packages\…\LocalCache`, che l'utente non troverebbe da solo.

### M4 — secondo avvio con il programma aperto — SUPERATA
Secondo clic su «Tutor & Prova» nel menu Start con il programma aperto. Massimo: «nuova scheda
http://127.0.0.1:62034/». Registro: «2026-12-08T19:31:40 Istanza già attiva sulla porta 62034: apro solo il browser.»;
restano solo i due processi del primo avvio (43340/35784), una sola porta in ascolto (62034).

### M6 — esportazioni — SUPERATA per il salvataggio; apertura verificata dai file
Massimo ha premuto «Esporta in Excel», «Esporta il calendario (.ics)», «Scarica il backup»: «i files sono stati
salvati in download». File nella cartella Download **reale** (`C:\Users\utente\Downloads`, non reindirizzata: li salva il
browser): `scadenzario_2026-27.xlsx` (9124 byte), `scadenzario_2026-27.ics` (1316 byte),
`tutorprova_backup_20261208_192539.json` (788553 byte). Copie in `evidenze\M6_*`. Controllo dei contenuti: xlsx aperto
con openpyxl (fogli Scadenzario 26 righe × 14 colonne, Ore, Punti aperti); ics `BEGIN:VCALENDAR`…`END:VCALENDAR` con 3
eventi; backup JSON valido (chiavi `schema`, `app_versione`, `creato_il`, `avvertenza`, `tabelle`).

### M7 — PDF e testo estratto — SUPERATA
Gli 8 PDF caricati nel primo avvio hanno il testo estratto come fuori dal pacchetto (`evidenze\M7_documenti.json`):
per esempio Patto 2026-27 «4 pagine su 4», PTOF «398 pagine su 399», Codice di comportamento «1 pagina su 17»
(scansione, come nel collaudo C).

### M5 — portachiavi — SUPERATA
Prima: keyring tutti `False`, `cmdkey` 0 voci `TutorProva`. Massimo: Assistente AI → OpenAI → chiave finta
`sk-collaudo-0000000000000000` → «Salva la chiave»: «Una chiave è salvata (non viene mai mostrata)» in verde. Dopo il
salvataggio: keyring `{'openai': True, 'anthropic': False, 'gemini': False}`; `cmdkey`: `LegacyGeneric:target=TutorProva`,
utente `openai` (portachiavi **reale** di Windows, non reindirizzato dal pacchetto). Chiusura e riapertura dal menu
Start (porta 63000): Massimo: «attese confermate» (servizio OpenAI, chiave presente). «Elimina la chiave»: «Nessuna
chiave salvata.». Dopo: keyring tutti `False`, `cmdkey` 0 voci. Valore della chiave mai letto né stampato.
Evidenza: `evidenze\M5_portachiavi.txt`.

### M8 — cartella di scambio — SUPERATA
Condivisione → «Cartella di scambio» `C:\Users\utente\CollaudoTutorProva\msix\scambio` → «Verifica». Massimo: «La
cartella esiste ed è utilizzabile.» (il programma vi scrive e cancella un file di prova: scrittura fuori da AppData
riuscita dal pacchetto). La condivisione non è stata attivata né sincronizzata (non richiesto dalla riga).

### M9 — messaggio d'errore d'avvio (K5) nel pacchetto — SUPERATA (con un'osservazione da cambiare)
A programma chiuso (0 processi, «Arresto regolare.» 19:44:12), la cartella **reale**
`…\Packages\MassimoMengozzi.TutorProva_rn425wgyff5kw\LocalCache\Roaming\TutorProvaMSIX\documenti` (8 PDF) è stata
spostata in `msix\_quarantena\documenti_M9` e sostituita da un file vuoto `documenti`. Avvio dal menu Start: finestra
«Tutor & Prova» (`evidenze\M9_finestra_errore.png`):

> Errore di avvio: Non riesco a preparare la cartella dei dati del programma (C:\Users\utente\AppData\Roaming\TutorProvaMSIX):
> al posto della sottocartella «documenti» c'è un file. Controlla la cartella, poi riprova.
>
> Non è stato possibile scrivere i dettagli in registro.log.

- Il file creato fuori dal pacchetto, nella cartella reale, è visto dall'app: il reindirizzamento unisce le due viste.
- Il percorso citato è quello **virtuale**, che sul disco non esiste: chi segue «Controlla la cartella» non la trova.
- «Non è stato possibile scrivere i dettagli in registro.log»: atteso anche fuori dal pacchetto (il registro sta nella
  cartella che non si riesce a preparare).
- Ripristino dopo OK (0 processi): file vuoto spostato in `msix\_quarantena\documenti_file_vuoto_M9`, cartella
  `documenti` rimessa al suo posto (8 file). Riavvio dal menu Start: Massimo: «ripartito, scadenzario e 8 documenti
  presenti. Indirizzo = http://127.0.0.1:51496/». Evidenza: `evidenze\M9.txt`.

## Strumento di certificazione (WACK) — esito complessivo WARNING

Installati con il permesso di Massimo (lui ha eseguito l'installatore): `winsdksetup.exe` 10.0.26100.7705 da
download.microsoft.com (SHA-256 `6fa0fa27…b458`, coincide con winget; firma Microsoft valida; copia in
`msix\strumenti\`), componente **Windows App Certification Kit** e, aggiunto in automatico come dipendenza,
**Application Verifier**. Massimo ha lanciato in un terminale da amministratore (a programma chiuso):
`appcert.exe test -packagefullname MassimoMengozzi.TutorProva_0.1.0.0_x64__rn425wgyff5kw -reportoutputpath msix\evidenze\WACK_report.xml`.
Report: `evidenze\WACK_report.xml` (generato alle 20:01:31; tipo di app «Centennial», cioè desktop impacchettata).

- **OVERALL_RESULT: WARNING.** 22 test PASS, 1 FAIL **facoltativo**, 1 WARNING.
- **Eseguibili bloccati — FAIL (test `OPTIONAL="TRUE"`)**: «TutorProva.exe contiene un riferimento a un "Avvio del
  processo" correlato all'API kernel32.dll!CreateProcessW» e «riferimenti eseguibili bloccati» a `dNx`, `CSi`, `CdB`,
  `cmd`, `reg`, `BASH`. Lettura: il bootloader di PyInstaller a file unico avvia una seconda copia di sé
  (CreateProcessW: è il processo figlio visto in M1); le sequenze `dNx`, `CSi`, `CdB` e probabilmente anche `cmd`,
  `reg`, `BASH` sono byte che capitano dentro l'archivio compresso incorporato, non chiamate vere (non verificato
  riga per riga). Il test è facoltativo e non rende FAIL l'esito complessivo.
- **DPIAwarenessValidation — WARNING**: «non include PerMonitorV2 nel manifesto né chiama le API di rilevamento della
  risoluzione in DPI». L'unica finestra nativa del programma è il messaggio d'errore tkinter (l'interfaccia è nel
  browser), che su schermi ad alta risoluzione può risultare sfocato.
- PASS, fra gli altri: file firmati, livello di esecuzione UAC, manifest dell'app, controlli del Registro, file di
  archivio, file appropriati per la piattaforma, configurazione di debug, funzionalità speciali.

Durante la prova il WACK ha avviato e chiuso il programma (registro: avvio 19:49:26 → «Arresto regolare.» 19:58:25);
alla fine nessun processo del pacchetto attivo. L'archivio reale `%APPDATA%\TutorProva` è rimasto fermo alle 18:36:31,
`%APPDATA%\TutorProvaMSIX` reale non esiste.

## Osservazioni

1. Nessuna indicazione nel programma di dove stanno i dati (vedi M3).
2. Dopo «Chiudi il programma» la scheda del browser resta aperta (M2).
3. Nel pacchetto i messaggi citano il percorso virtuale di AppData, che sul disco non esiste (M9).

## Ciò che va cambiato nel programma o nella compilazione per il pacchetto

1. **Togliere `uap10:Parameters="--dati …"` dal manifest** del pacchetto per lo Store: è servito solo a proteggere
   l'archivio reale di Massimo durante la prova.
2. **Decidere la migrazione dei dati per chi ha già usato la versione non impacchettata.** Senza `--dati` il pacchetto
   userebbe `%APPDATA%\TutorProva`: se la cartella esiste già, per la documentazione Microsoft i file esistenti vengono
   modificati sul posto e quelli nuovi finiscono nella cartella privata, quindi i dati sarebbero divisi fra due posti.
   **Non provato** (vietato dalla regola 1). Possibili strade, da decidere: far usare al pacchetto una cartella sua
   (per esempio `LocalState`, o una cartella con nome diverso) con un'importazione esplicita dal vecchio archivio, o
   il backup e ripristino che esistono già.
3. **Mostrare all'utente dove stanno i dati** (per esempio in Impostazioni → Informazioni), con il percorso **reale**:
   nel pacchetto è `%LOCALAPPDATA%\Packages\<famiglia>\LocalCache\Roaming\…`, che l'utente non troverebbe da solo.
   Lo stesso vale per i messaggi che citano la cartella dei dati o `registro.log` (M3, M9).
4. **Dichiarazione DPI (PerMonitorV2)** nel manifest dell'eseguibile o con `SetProcessDpiAwarenessContext` prima della
   finestra tkinter: toglie l'avvertimento del WACK.
5. **Valutare la compilazione PyInstaller «a cartella» (onedir) invece che a file unico** per il pacchetto: niente
   seconda copia del processo (CreateProcessW) e niente archivio compresso dentro l'eseguibile, che sono la causa
   probabile del test facoltativo «Eseguibili bloccati». Da verificare rifacendo il WACK.
6. **Identità ed editore** (`Identity Name`, `Publisher`, `PublisherDisplayName`) vanno presi da Partner Center al
   momento della registrazione allo Store; quelli usati qui sono provvisori. Servono anche i loghi veri (qui segnaposto
   «TP») e il numero di versione a quattro cifre allineato a quello del programma.

## File scritti

- `msix\AppxManifest.xml` (copia di `msix\layout\AppxManifest.xml`): manifest del pacchetto, desktop a fiducia piena,
  con l'attributo di prova `uap10:Parameters`.
- `msix\layout\`: `TutorProva.exe` (2222aec, SHA-256 `5f1cadfa…22cc`), `AppxManifest.xml`, `Assets\Square150x150Logo.png`,
  `Assets\Square44x44Logo.png`, `Assets\StoreLogo.png` (segnaposto blu «TP», generati con System.Drawing).
- `msix\strumenti\winsdksetup.exe`: installatore dell'SDK usato per il WACK.

Comandi usati:

```powershell
Add-AppxPackage -Register "C:\Users\utente\CollaudoTutorProva\msix\layout\AppxManifest.xml"
& "C:\Program Files (x86)\Windows Kits\10\App Certification Kit\appcert.exe" test -packagefullname MassimoMengozzi.TutorProva_0.1.0.0_x64__rn425wgyff5kw -reportoutputpath "C:\Users\utente\CollaudoTutorProva\msix\evidenze\WACK_report.xml"
Remove-AppxPackage -Package "MassimoMengozzi.TutorProva_0.1.0.0_x64__rn425wgyff5kw"
```

## Chiusura e stato finale del sistema (`evidenze\stato_finale.txt`)

- Pacchetto disinstallato con il permesso di Massimo: 0 pacchetti `*TutorProva*`; cartella privata rimossa da Windows.
- Modalità sviluppatore spenta da Massimo: `AllowDevelopmentWithoutDevLicense = 0`. Prima della prova il valore
  **mancava**; ora è scritto `0`, che per Windows equivale a spenta.
- Portachiavi `TutorProva`: keyring tutti `False`, `cmdkey` 0 voci (come prima).
- Smart App Control invariato (1). Nessun certificato installato in nessun momento.
- **Restano installati per decisione di Massimo** («Tienili»): Windows App Certification Kit e Application Verifier
  (8 voci fra le app: Windows App Certification Kit x64, … Native Components, … (OnecoreUAP), … SupportedApiList x86,
  Application Verifier x64 External Package (DesktopEditions) e (OnecoreUAP), Windows SDK EULA, Windows Software
  Development Kit). Si tolgono da Impostazioni → App.
- `%APPDATA%\TutorProva` mai toccato (archivio fermo alle 18:36:31); `%APPDATA%\TutorProvaMSIX` reale mai esistito.

## Che cosa NON è stato provato

- **Smart App Control con il pacchetto distribuito dallo Store.** Il pacchetto installato in modalità sviluppatore non
  è firmato (`SignatureKind None`); l'eseguibile dentro è il 2222aec, che Smart App Control lascia già partire anche
  fuori dal pacchetto. Gli eseguibili successivi, che vengono bloccati, non sono stati provati nel pacchetto. Si vedrà
  solo con un pacchetto firmato da Microsoft (per esempio una pubblicazione privata nello Store).
- **La pubblicazione nello Store** e i controlli di Partner Center (registrazione, identità, certificazione dello Store).
- **Un pacchetto `.msix` vero** (creato con MakeAppx e firmato): la prova ha registrato la cartella del layout.
- **Il comportamento predefinito senza `--dati`**, e in particolare la migrazione per chi ha già `%APPDATA%\TutorProva`
  (vedi «Ciò che va cambiato», punto 2).
- **L'apertura a vista** dei file esportati (Excel, calendario, backup): verificata solo sul contenuto dei file. Il file
  `.ics` non è stato aperto per non importarlo nel calendario di Massimo. Il ripristino di un backup nel pacchetto non
  è stato provato.
- **L'attivazione e la sincronizzazione della condivisione** nel pacchetto (M8 ha provato solo «Verifica»).
- **L'assistente AI nel pacchetto** (Ollama, ponte, servizi in rete): non richiesto; M5 ha provato solo il portachiavi.
- **Che `cmd`, `reg`, `BASH` del test «Eseguibili bloccati» siano davvero byte casuali dell'archivio**: è la lettura
  più probabile, non verificata.
- **Altre macchine, altri utenti Windows, altri browser predefiniti, macOS.**
