# Audit giro 23 — sintesi della risposta di ChatGPT

Giro di verifica. Conversazione: https://chatgpt.com/c/6b0eb20e-ab14-83ed-ae8b-d191c583c239 (sforzo Alto). Commit
esaminato: `62ec0ab` (codice di `6d81526`, rev28). Risposta: 48 762 caratteri, letta per intero (§1–12, test T1–T8).
Il revisore allega un registro dei 158 file che non ho scaricato.

## Controlli d'arbitrato preliminari

- **E2:** 158/158 file, SHA-256 dell'archivio `7bd656a3…` esatto, 1 826 644 byte, CRC superato; dieci ancoraggi citati
  con le impronte.
- **E1:** non applicabile (1 Critico, 1 Alto, 3 Medi, 1 Basso).
- **E10:** G23-01, -02, -03, -05, -06 riprodotti dall'autore con test rossi (`ROSSO_SU_467b52c.txt`; 467b52c differisce
  da 62ec0ab solo per il pacchetto e STATO.md). G23-04 verificato leggendo il contratto e il codice: la contraddizione
  esiste ed è nella frase del contratto v22 scritta dall'autore, non nel codice.
- Il revisore ha eseguito le funzioni JavaScript originali in Node con DOM e HTTP simulati (G23-01, G23-02) e le
  funzioni Python con SQLite; suite completa non eseguita (dipendenze mancanti), 91 test eseguiti.

## Verdetto

7,5/10, **non idoneo**. 1 Critico, 1 Alto, 3 Medi, 1 Basso (oggettivo). Indicazione strutturale: l'interfaccia tratta
come transizioni visive operazioni che hanno già effetti persistenti; regole di validazione non identiche fra Python e
SQLite; un valore ammesso dal dominio non conservato dall'esportazione.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G23-01 | Critica | Primo avvio: dal passo 4 «Indietro» riporta al modulo di creazione; «Avanti» crea un secondo percorso (tutor: 48 compiti; neoassunto: rifiuto) | Riprodotto nel browser; stessa forma dopo un riavvio (passo 5 → 4 → 3) e con un doppio invio |
| G23-02 | Alta | Un solo esito di sincronizzazione per tutti i percorsi: la risposta tardiva di A compare su B | Riprodotto nel browser; stessa forma sullo stesso percorso (risposta vecchia sopra una recente) |
| G23-03 | Media | `\d` accetta cifre non ASCII che il vincolo SQLite rifiuta: «２０２６/２７» → IntegrityError | Riprodotto (anno); per il mese la seconda difesa `mese_nell_anno` già rifiutava |
| G23-04 | Media | La frase v22 sui messaggi dei servizi (solo codici in forma chiusa) contraddice le descrizioni degli errori HTTP mostrate ripulite | Verificato: difetto della formulazione del contratto |
| G23-05 | Media | Una scadenza prima del 1900 diventa in Excel una cella che, riaperta, vale `time(0, 0)` | Riprodotto |
| G23-06 | Bassa | Il nome del ruolo che crea il percorso può restare vuoto (il contratto lo chiede) | Riprodotto |
