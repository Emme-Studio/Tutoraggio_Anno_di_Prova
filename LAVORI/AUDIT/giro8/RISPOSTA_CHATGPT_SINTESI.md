# Audit giro 8 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0de3d0-d4b4-83ed-a772-2b6e850754fa (sforzo Alto).
Commit esaminato: `9a46942` (codice di `6c66ce8`, rev13). Risposta letta per intero: 69 790 caratteri, in due parti
(35 000 + 34 790).

## Controlli d'arbitrato preliminari

- **E2:** 99/99 impronte, CRC superato, sha256 dell'archivio f6106ca0… esatto. Funzioni citate presenti nel commit.
- **E1:** non applicabile (9 rilievi, 1 Critico).
- **E10:** otto rilievi riprodotti (G8-07 con una simulazione in Node.js), uno verificato sul decreto (G8-08): riprodotti
  o verificati dall'autore (vedi `RIMEDIAZIONE.md`).
- Limiti dichiarati: Flask, waitress, keyring non installabili; eseguiti 284 test passati su 287 raccolti (1 fallito
  e 1 errore dovuti a keyring, non contati).

## Verdetto

7,5/10 (giro 7: 7,5), **non ancora idoneo**, giro 9 necessario. 9 rilievi oggettivi: 1 Critico, 2 Alti, 4 Medi,
2 Bassi. Tema: la stessa proprietà implementata in più punti, corretta in uno solo («verde della suite ≠ contratto»);
test che verificano l'assenza di un sintomo (niente 500) invece della proprietà (rifiuto, archivio immutato).

| ID | Gravità | Rilievo (in sintesi) | Evidenza |
|---|---|---|---|
| G8-01 | Critica | `subagenti.dichiarazione_copertura` dice «incluso per intero» per un Word, i cui commenti e note non si leggono; un test del giro 7 lo esigeva; collaudo B4 ancora «per intero» | Riprodotto (DOCX con commento) |
| G8-02 | Alta | `servizi._apri` segue i redirect HTTP con le intestazioni di autenticazione (chiave inoltrata a un altro host) | Riprodotto con due server locali |
| G8-03 | Alta | `proposte.approva`: la data si esamina prima di validarla (mese 13 → `IndexError`); `False`, `0`, `[]`, `{}` diventano «nessuna scadenza» e il compito si crea; il test generale dei tipi non raggiunge la rotta (id e corpo annidato) | Riprodotto |
| G8-04 | Media | Excel: un testo «#N/A» diventa una cella di errore (tipo `e`) | Riprodotto |
| G8-05 | Media | Caratteri di controllo (0x01): Excel fallisce con `IllegalCharacterError`, il calendario ICS li contiene | Riprodotto |
| G8-06 | Media | `prova_discriminazione.py` con un id inesistente: «0/0 prove discriminano», codice 0 | Riprodotto |
| G8-07 | Media | Copia del messaggio del ponte: se anche `execCommand("copy")` fallisce, dice comunque «copiato» | Simulazione JS |
| G8-08 | Bassa (oggettivo) | D-016 cita «art. 5 c. 1» per «entro il secondo mese», che secondo il revisore è al c. 2 | Verificato sul DM |
| G8-09 | Bassa (oggettivo) | Regola CSS `pre.messaggio-ponte` orfana (l'elemento è una textarea) | Statico |

## Rimediazione del giro 7 secondo il revisore

G7-01: nessuna regressione. G7-02, G7-05: parzialmente (G8-01, G8-03). G7-03: corretto; problema distinto G8-02.
G7-04: corretto; altre alterazioni G8-04, G8-05.

## Fonti dal vivo

DM 226/2022 (PDF USR Lazio, 13 pagine): regole quantitative e i 24 riferimenti del modello confermati uno per uno.
API OpenAI, Anthropic, Gemini (free tier), Ollama coerenti. Python urllib (redirect), openpyxl (codici di errore,
caratteri non ammessi), RFC 5545, MDN `execCommand`, DPR 62/2013 in Gazzetta Ufficiale.
