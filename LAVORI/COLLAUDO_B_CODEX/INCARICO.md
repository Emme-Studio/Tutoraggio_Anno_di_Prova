# INCARICO — Collaudo di livello B su Windows (esecutore: Codex)

> Mandato autosufficiente: chi lo esegue non ha memoria della conversazione che lo ha generato.
> Scritto il 5/12/2026. Committente: Massimo Mengozzi.

## 1. Contesto minimo

TutorProva è un programma per Windows e macOS che aiuta tutor e docente neoassunto a gestire l'anno di
prova. È un server locale (Python/Flask, compilato con PyInstaller in `TutorProva.exe`) che apre
un'interfaccia nel browser su `http://127.0.0.1:<porta>`.

Repository: `https://github.com/Emme-Studio/tutoraggio_anno_di_prova`, ramo `sviluppo`.
Documenti da leggere prima di iniziare, in quest'ordine:

1. `docs/COLLAUDO_RIPARTIZIONE.md` — quali righe sono tue (livello B) e quali no;
2. `docs/COLLAUDO_LIVELLO_C.md` — per ogni riga: azione ed **esito atteso**, scritti prima del collaudo.

L'esito atteso del protocollo è il criterio. Non lo reinterpreti: se il programma fa qualcosa di
diverso, la riga è **non superata**, anche se il comportamento ti sembra ragionevole.

## 2. Regole vincolanti

1. **Non toccare i dati di Massimo.** Lavori solo dentro `%USERPROFILE%\CollaudoTutorProva\` (la tua
   cartella di lavoro). Ogni avvio del programma usa `--dati` con una cartella lì dentro. Non avviare
   mai il programma senza `--dati`. Non aprire, modificare o leggere `%APPDATA%\TutorProva`.
2. **Nessuna cancellazione fuori dalla tua cartella.** Dentro la tua cartella, ciò che va tolto si sposta
   in `_quarantena\`; non si cancella.
3. **Portachiavi di Windows.** Il programma salva le chiavi API nel portachiavi vero sotto il nome
   `TutorProva`, lo stesso per qualunque `--dati`. Prima delle righe G6, H16, H26, K1, K2, K6 esegui:

   ```
   python -c "import keyring;print({s: keyring.get_password('TutorProva',s) is not None for s in ('openai','anthropic','gemini')})"
   ```

   Non stampare **mai** il valore di una chiave. Se anche un solo valore è `True`, **non eseguire**
   quelle sei righe: potrebbe essere una chiave vera di Massimo. Segnale `NON ESEGUITA — chiave
   preesistente nel portachiavi` e prosegui con le altre. Alla fine del collaudo ripeti il comando:
   devono risultare tutti `False`; se no, scrivilo in testa a `ESITO.md`.
4. **Solo chiavi finte.** Le chiavi da usare sono `sk-collaudo-0000000000000000` (OpenAI) e, per G6,
   `sk-collaudo-errata-1111111111111111`. Non usare, cercare o chiedere chiavi vere.
5. **Nessun servizio esterno con account.** Non aprire ChatGPT, Google Calendar, Outlook o altri servizi.
   Le risposte dell'assistente per il «Ponte copia-incolla» le scrivi tu (§5).
6. **Nessuna operazione git di scrittura** sul repository (niente commit, push, branch). Lo cloni o lo
   scarichi solo per leggere i documenti.
7. **Non correggere il programma.** Se una riga fallisce, registri il fallimento con l'evidenza. Non
   cerchi la causa nel codice e non proponi correzioni in questo incarico.
8. **Onestà del resoconto.** Una riga non eseguita si scrive `NON ESEGUITA` con il motivo. Mai
   «presumibilmente a posto», «dovrebbe funzionare» o simili. Una riga eseguita solo in parte si scrive
   `PARZIALE` e si dice quale parte manca.
9. **Bivi.** Se incontri una scelta che spetta a Massimo (per esempio: un esito atteso ambiguo, una riga
   che richiederebbe di uscire dalle regole), non scegliere: scrivila in `BLOCCHI.md` e passa alla riga
   successiva.

## 3. Preparazione

1. Crea `%USERPROFILE%\CollaudoTutorProva\` con le sottocartelle `bin\`, `dati_tutor\`, `dati_neo\`,
   `scambio\`, `file_prova\`, `evidenze\`, `_quarantena\`.
2. Ambiente Python separato nella cartella di lavoro:
   `python -m venv venv` → `venv\Scripts\pip install playwright keyring pypdf reportlab python-docx pillow`.
   Per il browser usa Edge già installato (`channel="msedge"`), così non scarichi Chromium.
3. **Artefatto (riga A1).** Con `gh` autenticato:
   `gh run list -R Emme-Studio/tutoraggio_anno_di_prova -b sviluppo -w Eseguibili -L 1` →
   `gh run download <id> -R Emme-Studio/tutoraggio_anno_di_prova -D bin\` (solo l'artefatto Windows).
   Verifica: `certutil -hashfile bin\...\TutorProva.exe SHA256` contro `SHA256SUMS.txt` dell'artefatto.
   Registra id del run, commit, data e i due hash in `ESITO.md`.
   Se `gh` non è autenticato o il download fallisce: **fermati**, scrivi `BLOCCHI.md` con il messaggio
   d'errore e chiedi a Massimo di scaricare l'artefatto a mano in `bin\`. Non usare eseguibili di altra
   provenienza e non compilare dai sorgenti.
4. **File di prova** in `file_prova\` (generali con Python, annota come li hai generati):
   - `PTOF.pdf` — 3 pagine di testo, con la frase «Il primo incontro di accoglienza si svolge entro il 30/09/2026»;
   - `Decreto.pdf` — 4 pagine; a pagina 4 la frase «La scadenza per il bilancio iniziale è fissata al 14/12/2026»;
   - `Vuoto.pdf` — PDF senza pagine (`pypdf.PdfWriter()` senza pagine);
   - `Scansione.pdf` — una pagina fatta solo di un'immagine, senza testo (Pillow → PDF);
   - `Tabella.docx` — Word con una tabella in cui due celle vicine hanno lo stesso testo;
   - `Completo.docx` — Word con intestazione, piè di pagina, tabella dentro una cella, casella di testo, un commento;
   - `Circolare n. 12 – attività.txt` — file di testo con quel nome esatto (trattino lungo, lettera accentata).
5. **Avvio del programma** (una istanza per installazione):
   `bin\TutorProva.exe --dati dati_tutor --senza-browser` (e `dati_neo` per la seconda).
   La porta si legge dal file del blocco nella cartella dei dati (JSON `{"porta": N, "pid": P}`); poi
   Playwright apre `http://127.0.0.1:N/`. Usa porte diverse per le due installazioni (`--porta`) se
   servono entrambe aperte. Per «chiudere il programma» usa Impostazioni → «Chiudi il programma» (A5),
   non terminare il processo, salvo dove la riga lo richiede.

## 4. Righe da eseguire

Le 69 righe elencate in `docs/COLLAUDO_RIPARTIZIONE.md` § «Righe a Codex», nell'ordine del protocollo
(A, B, C, D, E, F, G, H, K). Usa sempre l'installazione «tutor» salvo dove la riga dice «neoassunto».
Il primo avvio del tutor segue B1–B2 e B4 (B3 non è tua: al passo della cartella di scambio indica
`%USERPROFILE%\CollaudoTutorProva\scambio`).

Indicazioni per le righe che non sono ovvie:

- **A3** — avvia una seconda volta lo stesso eseguibile con la stessa `--dati`, **senza**
  `--senza-browser`: l'esito atteso è che non parta un secondo server. Verifica che porta e PID nel file
  del blocco non cambino e che `tasklist` mostri gli stessi processi prima e dopo. (Corretto il 5/12: un
  eseguibile PyInstaller a file unico compare sempre come **due** processi, lanciatore e programma.) La
  scheda si apre nel browser **predefinito** di Windows, non nel profilo di Playwright: controllala lì.
- **B5** — calcola lo SHA-256 e la data di modifica di `file_prova\PTOF.pdf` prima di B4 e dopo; devono coincidere.
- **D5** — copia il file `.tpx.json` del tutor in `_quarantena\` prima di alterarlo; altera una lettera
  in una copia, non nell'unico esemplare.
- **H20** — nega il permesso degli appunti al contesto Playwright (nessun `grant_permissions` per
  `clipboard-write`) e, se l'API riesce comunque, sovrascrivi `navigator.clipboard.writeText` con una
  funzione che fallisce. Dichiara quale dei due metodi hai usato.
- **H9** — due schede nello stesso contesto Playwright sulla stessa porta.
- **K1/K2** — oltre al comando del §2.3, controlla anche `cmdkey /list` (cerca `TutorProva`) prima e dopo.
- **K5** — a programma chiuso, sposta `dati_tutor\documenti` in `_quarantena\documenti_K5` e crea un file
  vuoto `dati_tutor\documenti`. Dopo la riga ripristina la cartella dalla quarantena e verifica che il
  programma riparta.
- **K4** — non serve che Ollama sia installato: conta l'avviso che compare **prima** dell'invio. Se
  l'avviso non compare perché il consenso risulta già dato, usa una cartella `--dati` nuova.

## 5. Risposte preparate per il Ponte copia-incolla

Per G3, G8, H17, H21, H32 servono risposte «dell'assistente» da incollare. Scrivile tu nel formato che il
programma chiede nel messaggio preparato (leggilo dal riquadro «Prepara messaggio»). Ogni risposta usata
va salvata in `evidenze\ponte_<riga>.txt`. Per ogni riga, la risposta deve contenere esattamente ciò
che la riga richiede (per esempio G8: una citazione che **non** contiene la data proposta; H17: una
citazione fatta solo di trattini; H21: una citazione presente nel documento).

## 6. Evidenze

Per ogni riga: uno screenshot Playwright della schermata in cui si vede l'esito
(`evidenze\<riga>.png`) e, quando l'esito è un testo, il testo esatto copiato dalla pagina.
Per le righe su file (A1, B5, D5, K1, K2, K5) l'evidenza è l'output dei comandi.

## 7. Criterio di completamento

L'incarico è completo quando ognuna delle 69 righe ha in `ESITO.md` uno di questi esiti:
`SUPERATA`, `NON SUPERATA`, `PARZIALE`, `NON ESEGUITA` — ciascuno con evidenza o motivo.
Si interrompe prima solo per i casi del §3.3 (artefatto) o se il PC non è più utilizzabile; anche in quel
caso `ESITO.md` va scritto con ciò che è stato fatto fino a lì.

## 8. Modello di `ESITO.md`

```
# ESITO — Collaudo livello B su Windows

Esecutore: Codex (modello: …)   Data e ora inizio/fine: …
Sistema: Windows … (winver)   Browser: Edge … (versione)
Artefatto: run … , commit … , SHA-256 atteso … , calcolato …  → coincide: sì/no
Portachiavi TutorProva prima: {…}   dopo: {…}

## Riepilogo
Superate x / 69 · Non superate x · Parziali x · Non eseguite x

## Righe
| Riga | Esito | Osservato (testo esatto o fatto) | Evidenza |
|---|---|---|---|
| A1 | SUPERATA | hash coincidono: … | output certutil |
| … | | | |

## Non superate e parziali — dettaglio
Per ciascuna: azione eseguita, esito atteso (citato dal protocollo), esito osservato, evidenza.

## Che cosa NON è stato provato
Elenco esplicito: righe non eseguite e perché; parti delle righe simulate (per esempio appunti bloccati
via script invece che dal browser); limiti di Playwright rispetto a un utente vero.

## File di prova
Come sono stati generati (comandi o script), con SHA-256.
```

## 9. Uscite (possedute in esclusiva)

Tutto in `%USERPROFILE%\CollaudoTutorProva\`: `ESITO.md`, `BLOCCHI.md` (solo se serve), `evidenze\`,
`file_prova\`, le cartelle `dati_*`. Nessuna scrittura altrove, nessuna scrittura nel repository.
