# Compilare gli eseguibili a mano

Gli eseguibili si producono normalmente con GitHub Actions (`.github/workflows/build.yml`, solo
artefatti, nessun rilascio pubblico). Questa pagina serve per compilare sul proprio computer.

## Requisiti
- Python 3.12, dalla radice del repository:
  `python -m pip install -r requirements-dev.txt`

## Windows (TutorProva.exe)
```
python -m PyInstaller --noconfirm packaging\tutorprova.spec
Start-Process dist\TutorProva.exe -ArgumentList "--autotest","--dati","$env:TEMP\tp-prova" -Wait -PassThru
Get-Content "$env:TEMP\tp-prova\registro.log"
```
L'eseguibile non ha finestra di console: l'esito dell'autotest è nel `registro.log`
della cartella indicata (riga `AUTOTEST OK <versione>`), e nel codice di uscita (0 = riuscito).
Risultato: `dist\TutorProva.exe` (file unico).

## macOS (TutorProva.app)
```
python -m PyInstaller --noconfirm packaging/tutorprova.spec
dist/TutorProva.app/Contents/MacOS/TutorProva --autotest --dati /tmp/tp-prova
ditto -c -k --keepParent dist/TutorProva.app dist/TutorProva-macos.zip
```
Risultato: `dist/TutorProva.app`. Compilare sullo stesso tipo di processore dove si userà
(Apple Silicon o Intel): lo spec non produce un binario universale.

## Linux (solo prova dello spec)
`python -m PyInstaller --noconfirm packaging/tutorprova.spec` produce `dist/TutorProva`; non è un
prodotto finale, serve a verificare che lo spec raccolga le dipendenze.

## Gli eseguibili non sono firmati
Non c'è firma digitale (costo e requisiti non previsti in v1). Al primo avvio il sistema avvisa.

- **Windows (SmartScreen)**: compare "Windows ha protetto il PC". Fare clic su **Ulteriori
  informazioni**, poi su **Esegui comunque**. Se il file è stato scaricato, in alternativa: tasto
  destro sul file, Proprietà, spuntare **Sblocca**, OK.
- **macOS (Gatekeeper)**: "non può essere aperta perché proviene da uno sviluppatore non
  identificato". Fare clic destro (o Ctrl+clic) su `TutorProva.app`, scegliere **Apri**, poi
  **Apri** nella finestra di conferma. Se non compare il pulsante: Impostazioni di Sistema,
  Privacy e sicurezza, in fondo **Apri comunque**. Da Terminale, in alternativa:
  `xattr -dr com.apple.quarantine TutorProva.app`.

Verificare la somma di controllo scaricata insieme all'artefatto (`SHA256SUMS.txt`) prima di
aprire un file ricevuto da altri.
