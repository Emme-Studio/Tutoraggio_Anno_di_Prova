# Collaudo — ripartizione fra livello B (Codex) e livello C (Massimo)

> **Tipo di documento:** decisione presa (Massimo, 5/12/2026 ore 12:05, opzione A: dividere la lista).
> Riferimento delle righe: `docs/COLLAUDO_LIVELLO_C.md` (72 righe originali + 6 righe K aggiunte il 5/12).

## Che cosa cambia rispetto al protocollo originale

- Le righe **B** le esegue Codex sul PC Windows di Massimo, con l'eseguibile vero scaricato dalla CI,
  guidando il browser con Playwright. Producono un **esito di livello B** (macchina reale, esito
  registrato con evidenza), **non** valgono come occhio umano (§4.4 della disciplina).
- Le righe **C** restano a Massimo. Sono quelle in cui l'esito dipende da un servizio esterno con un
  suo account, da un avviso del sistema operativo, o da un giudizio visivo.
- Valore aggiunto del livello B rispetto ai test automatici della CI (livello A): eseguibile compilato
  da PyInstaller invece del codice sorgente, file system e portachiavi Windows veri, browser installato.
  Le interazioni simulate da Playwright restano simulate: un pulsante che Playwright riesce a premere
  non garantisce che un utente lo veda.
- **Colonna macOS:** Codex lavora solo su Windows. Tutta la colonna Mac (compresa K3) resta a Massimo,
  se ha un Mac a disposizione; altrimenti resta **aperta** e va dichiarata tale alla consegna.

## Righe a Massimo (livello C) — 8 righe + 1 giudizio

| Riga | Perché non può farla Codex |
|---|---|
| A2 | L'avviso SmartScreen/Gatekeeper è un dialogo del sistema operativo: va visto e superato da chi usa il PC |
| B3 | Richiede una cartella Drive/OneDrive davvero sincronizzata: Codex non deve scrivere nelle cartelle cloud di Massimo |
| F1 | Aspetto in Excel (colori, colonne): giudizio visivo |
| F2 | Importazione in Google Calendar o Outlook: account personali di Massimo |
| G2 | ChatGPT gratuito esterno: account e servizio di terzi. (La parte meccanica — incollare una risposta preparata a mano — la fa Codex in G3, G8, H17, H21) |
| G4 | Chiave API vera: solo Massimo la inserisce (Codex fa K1 con una chiave finta) |
| G5 | Il piano del Coordinatore richiede una chiave vera e una risposta vera del servizio |
| H19 | Come appare «#N/A» in Excel: giudizio visivo (il tipo della cella è già verificato dai test automatici) |
| C-0 | Giudizio d'insieme: i testi del programma sono chiari per un docente che non l'ha mai visto?  **Esito (Massimo, 6–7/12, eseguibile 2222aec): testi chiari.** |

### Righe aggiunte dopo il collaudo B (decisione del 6/12/2026, quesito 4)

Il collaudo di Codex non ha potuto vedere queste due cose. Le controlla Massimo a vista, sull'eseguibile del run
47641097067 (commit 752b7c3) o successivo.

| Riga | Passi | Esito atteso |
|---|---|---|
| A3-scheda | Con il programma già aperto (doppio clic su `TutorProva.exe`), fare di nuovo doppio clic | si apre **un'altra scheda** del browser predefinito sullo stesso indirizzo; non parte un secondo programma. In Gestione attività è normale vedere **due** processi `TutorProva.exe`: sono il lanciatore e il programma |
| K5 | In PowerShell: `& "<cartella>\TutorProva.exe" --dati "$env:USERPROFILE\CollaudoTutorProva\dati_K5_massimo"`. Al primo avvio basta scegliere il ruolo, poi chiudere da Impostazioni → «Chiudi il programma». In `dati_K5_massimo` rinominare la cartella `documenti` in `documenti_vera` e creare al suo posto un file vuoto chiamato `documenti`. Rilanciare lo stesso comando | compare una **finestra di errore intitolata «Tutor & Prova»** che dice «al posto della sottocartella «documenti» c'è un file», senza testo tecnico grezzo; il programma non parte. Dopo: cancellare il file vuoto, rinominare `documenti_vera` in `documenti`, rilanciare e verificare che il programma riparta |

Tempo stimato per Massimo: 35–50 minuti per Windows (8 righe + 2 aggiunte + giudizio), altrettanti per Mac.

## Righe a Codex (livello B) — 69 righe su Windows

A1, A3, A4, A5 · B1, B2, B4, B4-bis, B5 · C1–C5 · D1–D5 · E1, E1-bis, E2, E3, E3-bis, E4 · F3 ·
G1, G3, G6, G7, G8 · H1–H18, H20–H34 · K1, K2, K4, K5, K6.

Condizioni particolari:

- **A1** richiede `gh` autenticato sul PC. Se non lo è, Codex si ferma (`BLOCCHI.md`) e Massimo
  scarica l'artefatto a mano dalla pagina Actions.
- **G6, H16, H26, K1, K2, K6** scrivono nel portachiavi vero di Windows sotto il nome `TutorProva`, che
  è lo stesso a prescindere da `--dati`. Codex controlla prima che non ci sia già una chiave
  `TutorProva`: se c'è (potrebbe essere una chiave vera di Massimo) **non esegue quelle righe** e lo scrive.
- **G6** invia una chiave finta al servizio OpenAI: richiede rete, nessun costo.
- Le righe del ponte (G3, G8, H15, H17, H21, H32) usano risposte dell'assistente **scritte a mano**,
  non un servizio esterno.
- Le righe a due installazioni (D1–D5, H2, H4, H7, H8, H10, H14, H33) usano due cartelle `--dati`
  separate e una cartella di scambio dentro la cartella di lavoro di Codex.

## Esito

- Esito di Codex: `ESITO.md` nella sua cartella di lavoro (vedi `LAVORI/COLLAUDO_B_CODEX/INCARICO.md`).
- Esito di Massimo: colonne Win/Mac di `docs/COLLAUDO_LIVELLO_C.md`, solo per le righe C.
- Il consolidamento nel protocollo e in `docs/STATO.md` lo fa una sessione presidiata.
- Il collaudo è chiuso solo quando ogni riga ha un esito su Windows e su macOS, oppure una dichiarazione
  esplicita «non eseguita» con il motivo (regola 3.1).
