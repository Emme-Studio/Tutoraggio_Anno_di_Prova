# Arbitrato parziale del collaudo B — righe A1–H16 (5/12/2026, 16:10)

> **Tipo di documento:** verbale di ragionamento. Le modifiche al protocollo qui proposte **non sono applicate**:
> cambiano esiti attesi già scritti, quindi le decide Massimo (§2.3, §5.2).

Fonte: `C:\Users\utente\CollaudoTutorProva\evidenze\risultati.jsonl` e i file `<riga>.txt` (letti il 5/12 alle
16:05). Artefatto collaudato: run 47513198121, commit 73a22d2, SHA-256 `7d3c47ee…3186` (coincide).
Codex si è fermato dopo H16 per esaurimento del piano: righe eseguite 47/69.

Le righe arbitrate sono le 9 non superate o parziali, più le 2 fallite e poi superate alla ripetizione.

| Riga | Esito di Codex | Verdetto | Motivo (evidenza) |
|---|---|---|---|
| A3 | NON SUPERATA | **errore dell'INCARICO**, programma conforme sulla parte verificata | Due processi `TutorProva.exe` (PID 40900, 9,9 MB, e 37484, 60 MB) sono il lanciatore e il programma di un eseguibile PyInstaller a file unico: l'istruzione «un solo processo» era sbagliata. Porta e PID del server invariati, secondo avvio uscito con codice 0: non parte un secondo programma. La scheda del browser si apre nel browser **predefinito** (`webbrowser.open`, avvio.py r. 403), non nel profilo Edge di Playwright dove Codex l'ha cercata: questa parte resta **non verificata** |
| C1 | NON SUPERATA | **testo del protocollo**, programma conforme | Tre date come atteso; la natura di N24 è mostrata come «dalla norma» (etichetta, app.js r. 150), il protocollo scrive «norma» |
| C5 | NON SUPERATA | **protocollo senza esito numerico**, programma coerente con la sua regola | Il protocollo dice solo «si riduce come atteso». I numeri attesi (7 e 6) li ha calcolati Codex contando Tutor + Entrambi. «Solo i miei» mostra i compiti di cui il tutor può cambiare lo stato: Tutor, Entrambi **e Scuola** (dominio.py r. 785–791) → 11 su 25. Resta una questione di etichetta (quesito 3) |
| D5 | NON SUPERATA | **testo del protocollo**, programma conforme | File alterato rifiutato, tabelle identiche prima e dopo; il messaggio dice «il file è stato alterato o copiato a metà. Nessuna modifica applicata.», il protocollo cita «alterato o incompleto» |
| E3-bis | NON SUPERATA | **protocollo superato dall'interfaccia**, programma conforme | Il menu offre solo settembre 2026–agosto 2027: un mese fuori anno non si può scegliere. Il rifiuto con «non appartiene all'anno scolastico» esiste nel dominio (dominio.py r. 987) ed è coperto da `tests/test_dominio.py` (livello A) |
| G7 | PARZIALE | **lacuna funzionale vera** (quesito 1) | L'interfaccia non ha un campo per l'indirizzo di Ollama: `ollama_url` si imposta solo via API (rotte.py r. 529, test_api.py r. 604). Chi ha Ollama su un indirizzo o una porta diversi da `127.0.0.1:11434` non può configurarlo; la riga G7 non è eseguibile dall'interfaccia |
| H9 | PARZIALE | **scenario del protocollo superato** (quesito 2) | Oggi i mesi li registra il neoassunto e l'anno lo cambia il tutor: in una sola installazione le due operazioni non si possono fare entrambe. Il 403 osservato è un rifiuto per ruolo, non la concorrenza che la riga voleva provare. La concorrenza fra installazioni è provata da H8 e H10 (superate) |
| H12 | NON SUPERATA | **testo del protocollo**, programma conforme | 4/4 parti nel messaggio; la copertura dice «testo **letto** da corpo, tabelle, caselle di testo, intestazioni e piè di pagina; note e commenti esclusi», il protocollo cita «testo estratto da…» |
| H13 | NON SUPERATA | **errore di lettura di Codex**, programma conforme | In Documenti, voce «Altre circolari o slide della scuola», compare esattamente «Circolare n. 12 – attività.txt» (H13.txt r. 149). L'elenco «nomi effettivi» usato da Codex viene da un'altra parte della pagina, non identificata |
| F3 | NON SUPERATA → SUPERATA | conforme | La prima differenza viene dalla sincronizzazione automatica dell'installazione ripristinata, che punta alla stessa cartella di scambio e ha ricevuto ore e giorni del collega. Ripetuta dopo aver sincronizzato entrambe: 11 tabelle identiche |
| H10 | NON SUPERATA → SUPERATA | conforme, con riserva | La ripetizione riproduce l'esito atteso alla lettera. Il primo tentativo non registra a quale anno è stato cambiato il percorso: evidenza insufficiente per dire perché è andato diversamente |

## Sintesi

- Difetti del programma con rischio per i dati: **nessuno** fra le righe A1–H16.
- Lacuna funzionale: **1** (G7, indirizzo di Ollama non configurabile dall'interfaccia).
- Errori del collaudo: **2** (A3 nell'INCARICO, H13 nella lettura di Codex).
- Protocollo da aggiornare: **6** righe (C1, C5, D5, E3-bis, H9, H12). Va fatto con una decisione esplicita,
  perché cambia esiti attesi scritti prima.
- Non verificato: la scheda del browser in A3; il motivo del primo esito di H10.

## Quesiti per Massimo (da sottoporre uno alla volta)

1. G7: aggiungere all'interfaccia il campo dell'indirizzo di Ollama, oppure dichiarare che si usa solo l'indirizzo predefinito.
2. H9: riscrivere la riga con uno scenario ancora possibile, oppure ritirarla.
3. C5: lasciare l'etichetta «Solo i miei», che include i compiti della scuola, oppure renderla esplicita.
4. Aggiornamento dei testi attesi di C1, D5, E3-bis, H12 e C5 nel protocollo.
