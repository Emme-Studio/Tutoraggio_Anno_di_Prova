# Audit giro 29 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0f2c26-163c-83eb-bfb0-97f246e96762 (sforzo Alto). Commit esaminato: `e35bd4a`
(codice di `0f07474`). Risposta: 20 360 caratteri, letta tutta fino al criterio C16. Il resto non è stato riletto
per questa sintesi.

## Controlli d'arbitrato preliminari

- **E2:** superato. Il revisore ha confrontato tutti i 184 file con la tabella di ancoraggio; l'impronta
  dell'archivio è esatta.
- **E1:** non applicabile (3 Alti, 2 Medi, 1 Basso).
- **E10:** cinque rilievi su sei sono riprodotti dall'autore con test rossi (`ROSSO_SU_8d911c3.txt`). Il commit
  `8d911c3` registra soltanto il pacchetto e ha lo stesso codice di `0f07474`.
  - G29-01, -02, -03 e -05: nel browser.
  - G29-04: sul ponte e sul coordinatore.
  - G29-06 (manca il motivo visibile dei controlli disabilitati, criterio F3): riscontrato sul codice. Il motivo ora
    è controllato nel test G29-01 e sorvegliato dalla prova G29-06.
- Il revisore non ha potuto eseguire la suite completa: dichiara 91 test eseguiti su un sottoinsieme.

## Verdetto

8,5/10 (giro 28: 8), **non idoneo**.

Indicazione strutturale: la durata del blocco dei campi (D-062) non coincideva con quella dell'operazione. Il blocco
finiva con la richiesta di scrittura, mentre la rilettura e il ridisegno potevano ancora sostituire i campi.

Il revisore ripropone l'invariante «I13» e le aggiunge una frase: il blocco deve coprire l'intero ciclo, fino al
ridisegno compreso.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G29-01 | Alta | Checklist: modifica persa durante la rilettura che segue il salvataggio | Riprodotto nel browser |
| G29-02 | Alta | Proposte: correzione persa mentre si carica la proposta successiva a quella approvata | Riprodotto nel browser |
| G29-03 | Alta | Procedura guidata: campi di nuovo modificabili prima del passaggio alla schermata successiva | Riprodotto nel browser (passo 3) |
| G29-04 | Media | Il pianificatore scarta in silenzio le indicazioni su compiti inesistenti | Riprodotto (ponte e coordinatore) |
| G29-05 | Media | Le note del piano compaiono senza il compito a cui si riferiscono | Riprodotto nel browser |
| G29-06 | Bassa (difetto oggettivo) | Controlli disabilitati senza motivo visibile (F3) | Riscontrato sul codice |

## Arbitrato

Tutti e sei i rilievi sono accolti.

G29-01, -02, -03 e -06 sono difetti della mia correzione del giro 28: avevo affidato a `bloccaDurante` solo la
richiesta di scrittura, non l'intera operazione.

G29-04 e G29-05 c'erano già prima.
