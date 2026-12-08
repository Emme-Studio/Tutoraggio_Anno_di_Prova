# INCARICO — Collaudo C dai sorgenti sul PC di Massimo (esecutore: Claude Code, presidiato)

> Mandato autosufficiente, scritto l'8/12/2026. Committente: Massimo Mengozzi, presente al PC.

## 1. Contesto

TutorProva è un server locale (Python/Flask) con l'interfaccia nel browser. Il collaudo di livello C (occhio umano)
è quasi chiuso sull'eseguibile del commit 2222aec. Le correzioni successive non sono in un eseguibile avviabile: Windows
(Smart App Control) blocca gli eseguibili nuovi perché non sono firmati. Per questo le righe che le riguardano si
eseguono **dai sorgenti**, sul ramo `sviluppo` dal commit c21ef23 in poi. Le correzioni sono:

- D-113: avviso per le scadenze fuori dall'anno scolastico;
- D-114: finestra di contesto e tempo d'attesa di Ollama.

Leggi prima, nel repository:

- `docs/STATO.md`, le ultime sezioni;
- `docs/COLLAUDO_LIVELLO_C.md`, righe **G5** e **K7**;
- `docs/DECISIONI.md`, voci **D-113** e **D-114**.

## 2. Regole vincolanti

1. Lavora solo in `%USERPROFILE%\CollaudoTutorProva\claude_code\`, creala se manca. Ogni avvio del programma usa
   `--dati` con una cartella lì dentro. Non toccare `%APPDATA%\TutorProva`, cioè l'installazione normale di Massimo, né
   le altre cartelle di `CollaudoTutorProva`.
2. Nessuna cancellazione: ciò che va tolto si sposta in `claude_code\_quarantena\`.
3. Nessuna scrittura git sul repository: niente commit, push o branch. Il consolidamento nel repository lo fa la sessione
   di Claude che segue il progetto, leggendo il tuo `ESITO.md`.
4. Non correggere il programma. Se una riga fallisce, registra il fallimento con l'evidenza, e la causa se la trovi,
   senza modificare il codice.
5. Le righe G5 e K7 sono di **livello C**: le vede Massimo. Tu prepari l'ambiente, gli dici esattamente cosa fare e cosa
   aspettarsi, raccogli il suo esito e le evidenze. Non sostituire il suo giudizio con un controllo automatico.
6. Niente chiavi API, niente servizi esterni con account. Per l'assistente si usa **Ollama locale**, già installato con
   `llama3.1`. Mai modelli con «cloud» nel nome.
7. Per regola 3.1 della disciplina: «non eseguito» non si scrive mai come «presumibilmente a posto».

## 3. Preparazione

1. Repository: usa `%USERPROFILE%\CollaudoTutorProva\Tutoraggio_Anno_di_Prova`, oppure clonalo se manca. Fai
   `git pull` del ramo `sviluppo` e registra il commit (`git log --oneline -1`): deve contenere `c21ef23` o un discendente.
2. Ambiente: crea `claude_code\venv`, poi `pip install -r requirements.txt`. Se un modulo viene bloccato da un criterio
   di Windows, fermati e registra l'errore esatto.
3. Avvio: dalla cartella del repository,
   `claude_code\venv\Scripts\python.exe -m tutorprova --dati <cartella>`. Senza `--senza-browser`: Massimo deve vedere.
   Primo avvio come tutor, percorso 2026/27, presa di servizio 01/09/2026.
4. Carica un documento con qualche pagina di testo. Va bene il Patto per lo sviluppo professionale che Massimo ha già:
   chiediglielo, non cercarlo da solo.

## 4. Righe

**G5 con Ollama.** Assistente AI → Servizio Ollama → «Salva la scelta». Se la pagina non mostra i campi Modello e
Indirizzo, è un'osservazione nota: annotala e fai ricaricare la pagina. Poi, con solo il Patto spuntato: «Quali scadenze
ci sono nel Patto per lo sviluppo professionale?» → «Invia la richiesta all'assistente».

- Atteso: avviso privacy di Ollama prima del primo invio, poi piano e proposte con «Riferimento indicato
  dall'assistente…» o «Citazione NON riscontrata…».
- Controllo obbligatorio dopo l'invio, sul registro di Ollama:
  `Select-String -Path "$env:LOCALAPPDATA\Ollama\server.log" -Pattern "truncating input prompt|task.n_tokens" | Select-Object -Last 12`.
  Dopo D-114 non deve comparire nessun nuovo «truncating input prompt» per queste richieste. Registra le righe.
- Se il modello risponde comunque fuori schema, il programma scarta le risposte e lo dice. Registra quali passi e perché.
  Distingui con il registro fra «messaggio tagliato», che sarebbe un difetto, e «modello che non segue lo schema»,
  che è un limite di `llama3.1`.

**K7.** Esegui la riga come scritta nel protocollo: proposta con scadenza 22/12/2025, avviso, correzione della data,
approvazione, Scadenzario. Per produrre la proposta usa il ponte copia-incolla con una risposta preparata a mano. Il
formato si vede nel messaggio preparato dal programma.

**Osservazione da caratterizzare, senza correggerla.** Con del testo nel campo «Risposta della chat» del ponte, cambia il
servizio e premi «Salva la scelta». Registra se la sezione si ridisegna oppure no, e quale messaggio compare.

## 5. Uscite

In `%USERPROFILE%\CollaudoTutorProva\claude_code\`:

- `ESITO.md`, con per ogni riga: esito (SUPERATA / NON SUPERATA / PARZIALE / NON ESEGUITA), cosa ha visto Massimo con le
  sue parole, evidenze (schermate, righe del registro) e la sezione «Che cosa NON è stato provato»;
- la cartella `evidenze\`.

Alla fine chiudi il programma da Impostazioni → «Chiudi il programma» e verifica che non resti in esecuzione.
