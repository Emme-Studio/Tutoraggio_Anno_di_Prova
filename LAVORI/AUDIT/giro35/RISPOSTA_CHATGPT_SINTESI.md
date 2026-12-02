# Audit giro 35 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0f8010-5c0c-83eb-8cfe-4ae9c7e8ef1b (sforzo Alto). Commit esaminato:
`e92ba9f` (codice di `ca9b2c4`). Risposta: 41 275 caratteri. Letti per intero §1–4, con le due schede dei rilievi
(circa 10 500 caratteri). Il resto non è stato riletto per questa sintesi.

## Controlli d'arbitrato preliminari

- **E2:** superato. Il revisore ha esaminato tutti i 205 file e trovato l'impronta esatta.
- **E1:** non applicabile (1 Alto, 1 Medio).
- **E10:** entrambi i rilievi sono riprodotti dall'autore con test rossi nel browser (`ROSSO_SU_e032207.txt`). Il
  commit `e032207` registra soltanto il pacchetto e ha lo stesso codice di `ca9b2c4`. Il revisore li aveva
  riprodotti in Node con funzioni estratte dal codice.
- **Incidente di processo:** una prima versione dell'asserzione di G35-02 (`get_by_text(...).to_have_count(0)`)
  passava anche sul codice congelato, benché il messaggio fosse presente. L'ho trovata con la verifica del rosso e
  sostituita con un controllo esplicito del testo dei messaggi.

## Verdetto

8,5/10 (giro 34: 8,5), **non idoneo**.

Indicazione strutturale: il programma non distingueva sistematicamente fra operazione annullata, riuscita, fallita e
conclusa. In particolare il blocco `finally` eseguiva azioni che presuppongono il successo.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G35-01 | Alta | Avviso sulla privacy: dopo «Ho capito, continua», «Annulla» chiude la finestra, ma alla risposta la richiesta parte lo stesso verso il servizio esterno | Riprodotto nel browser |
| G35-02 | Media | Una scrittura fallita può far comparire «Salvataggio completato» (rilettura della vista eseguita nel `finally`) | Riprodotto nel browser |

## Arbitrato

Entrambi i rilievi sono accolti.

- G35-02 è un difetto della mia correzione del giro 34.
- G35-01 c'era già prima.

Riproducendo G35-02 ho trovato anche un difetto collegato (stessa forma, §4.2): l'errore di una voce ridisegnata
veniva scritto in un riquadro non più presente nella pagina, quindi il rifiuto restava invisibile.
