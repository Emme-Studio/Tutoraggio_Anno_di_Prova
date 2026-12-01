# Audit giro 10 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0e06cd-395c-83ed-9c99-861eb9efa9a9 (sforzo Alto).
Commit esaminato: `72a0188` (codice di `c5fe807`, rev15). Risposta letta per intero: 67 197 caratteri, in due parti
(34 000 + 33 197).

## Controlli d'arbitrato preliminari

- **E2:** 105/105 impronte individuali, SHA-256 dell'archivio `0ad995bd…` esatto, CRC superato; il revisore dichiara
  di aver confrontato tutti i 105 ancoraggi. Funzioni e righe citate presenti nel commit con il contenuto descritto.
- **E1:** non applicabile (8 rilievi, 5 Alti).
- **E10:** ogni rilievo di codice riprodotto dall'autore con un test rosso sul codice di `72a0188`
  (`ROSSO_SU_72a0188.txt`). G10-06: la clausola dei termini aggiuntivi di Gemini API (solo servizi a pagamento per le
  applicazioni messe a disposizione di utenti nel SEE, in Svizzera o nel Regno Unito) è verificata dall'autore con una ricerca sulle pagine di ai.google.dev (versioni archiviate 2025 dei termini, stessa
  clausola); la versione del 23/03/2026 citata dal revisore non è stata aperta dall'autore.
- Limiti dichiarati dal revisore: Flask, Waitress, Keyring non installabili (DNS assente): suite completa non
  eseguita; eseguita una parte (337 passati, 9 falliti e 24 errori attribuiti alle dipendenze mancanti); 206 prove di
  discriminazione non rieseguite; schermate esaminate solo come composizione grafica.

## Verdetto

7,0/10 (giro 9: 7,5), **non ancora idoneo**, giro 11 necessario. 8 rilievi oggettivi: 0 Critici, 5 Alti, 2 Medi,
1 Basso. Tema: la validazione è profonda per i campi di primo livello ma non per le strutture annidate (JSON delle
proposte, risposte dei servizi, revisioni); l'importazione di una risposta AI non è atomica; i test dei tipi non
arrivano agli ingressi dell'assistente.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G10-01 | Alta | Il ripristino accetta revisioni negative (stati, percorso) e istanti non validi (compito, percorso); un cambio di stato successivo rende l'archivio non valido | Riprodotto (matrice del ripristino) |
| G10-02 | Alta | Il ripristino accetta una citazione con `documento_id` di tipo lista; poi `proposte.elenco` fallisce con `sqlite3.ProgrammingError` | Riprodotto |
| G10-03 | Alta | L'importazione di una risposta AI con un surrogato fallisce dopo aver salvato la prima proposta (non atomica); i testi della risposta non passano dalla regola unica | Riprodotto (surrogato e errore simulato alla seconda scrittura) |
| G10-04 | Alta | Ingressi dell'assistente con tipi inattesi: `ponte.prepara` (istruzione, documenti), `ponte.importa` (testo), `coordinatore.esegui` (richiesta, documenti), nome del modello con un surrogato | Riprodotto (funzioni e matrice API) |
| G10-05 | Media | «9999/00» e «9999-12-31» superano i controlli formali ma il calcolo delle scadenze dà `ValueError` | Riprodotto |
| G10-06 | Alta | Gemini presentato con «piano gratuito disponibile» senza la condizione dei termini: nel SEE le applicazioni messe a disposizione di utenti usano solo i servizi a pagamento | Verificato sulle pagine dei termini (vedi E10) |
| G10-07 | Media | Risposte JSON anomale di Anthropic e Gemini danno TypeError o AttributeError invece di «risposta inattesa» | Riprodotto |
| G10-08 | Bassa (oggettivo) | `ROSSO_SU_dec1457.txt` citato da STATO e RIMEDIAZIONE ma assente dal pacchetto (il pacchetto includeva da LAVORI solo .md e .json) | Verificato |

## Altre indicazioni del revisore

- Estendere la matrice a Entità × Campo × Canale × Tipo × Vincolo × Atomicità, comprese le strutture JSON annidate.
- Perturbazioni M10-01 (fonte inesistente in N24: `test_modello::test_fonti` resta verde) e M10-02 (round-trip del
  backup verde senza `_valida_altre_entita`): dichiarate dal revisore come limiti di quei singoli test, non come
  rilievi. Nota dell'autore: le fonti dei 24 compiti sono fissate testualmente in `tests/test_giro7.py`
  (`FONTI_ATTESE`), che il revisore non ha eseguito con quella perturbazione; i backup alterati sono coperti dalle
  matrici di ripristino dei giri 9 e 10.
- Verifiche dal vivo: DM 226/2022 (testo dell'USR Lazio) conforme per i 24 compiti; G9-10 (art. 14 c. 6) e G8-08
  (art. 5 c. 2) confermati dal revisore sul testo.
