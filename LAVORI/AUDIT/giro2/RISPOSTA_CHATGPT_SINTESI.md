# Audit giro 2 — sintesi della risposta di ChatGPT

> Tipo di documento: **verbale** (§3.6). Sintesi dell'autore, non il testo del revisore.

- **Revisore:** ChatGPT, sforzo di ragionamento "Alto", conversazione «Audit avversariale rimediato»
  nell'account del committente. Commit esaminato: `628a22d` (ramo `sviluppo`).
- **Testo integrale:** letto per intero dalla pagina (estratti i caratteri 236 000 – 305 363 del testo
  della pagina, in due parti di 36 000 e 33 363 caratteri; la risposta inizia dentro la prima parte, dopo
  gli ultimi blocchi di analisi del revisore). **Non è copiato in questo pacchetto**: qui ci sono la
  sintesi e, in `RIMEDIAZIONE.md`, ogni rilievo con la risposta dell'autore.
- **Allegato del revisore:** `CONTESTO_giro2_verifica_revisore.md` (colonna «Verifica del revisore»
  compilata per R01–R20) — gli esiti sono riportati qui sotto e in `RIMEDIAZIONE.md`.

## Verdetto

Voto 6,5/10 · identità dell'artefatto confermata (ZIP 1 202 197 byte, SHA-256 coincidente, 80/80 file
e impronte) · **non idoneo** · criterio di stop non raggiunto · richiesto giro 3.

Problema strutturale indicato: **le invarianti non sono garantite in modo uniforme su tutti i canali**
(interfaccia, API, scambio, ripristino, approvazione AI, aggiornamento del percorso). Secondari:
verifica sintattica scambiata per verifica semantica (citazioni, date); sicurezza del collegamento
scambiata per riservatezza (Ollama); test troppo aderenti al controesempio originale.

## Esito dei rilievi del giro 1 secondo il revisore

Risolti 12: R03, R06, R07, R10, R11, R12, R15, R16, R17, R18, R19, R20.
Parziali 7: R01, R02, R04, R05, R08, R09, R14. Regressione 1: R13.

## Nuovi rilievi del giro 2

| ID | Gravità | Sintesi | Origine |
|---|---|---|---|
| G2-01 | Critica | giorni di altri anni scolastici contati dopo cambio d'anno; scambio senza controllo del mese | R01 |
| G2-02 | Alta | il ripristino accetta anno `xxxx` e obbligatori «non pertinenti» senza nota; avvio poi completabile | R05, R08 |
| G2-03 | Alta | l'approvazione riverifica solo la prima citazione: una risposta con citazione falsa diventa «trovata» | R13 |
| G2-04 | Critica | Ollama locale può usare modelli cloud: classificarlo «non in rete» salta l'avviso privacy | R09 |
| G2-05 | Alta | limite dei tre neoassunti contato su tutti gli anni; importazione senza motivazione | R04 |
| G2-06 | Media | data nel brano ≠ scadenza del compito: serve la conferma dell'utente | R02 |
| G2-07 | Media | pagine artificiali per TXT/DOCX nel prompt AI e nell'interfaccia | R14 |
| G2-08 | Media | riferimenti normativi: N11 → art. 9 c. 2; termine del bilancio → art. 5 c. 2; N07 c. 1-2; titolo N22 | nuovo |
| G2-09 | Bassa | riferimenti interni non risolvibili (file del giro 1 in STATO, cartella schermate di W2) | nuovo |
| G2-10 | Media | eliminazione della chiave dichiarata riuscita anche se il portachiavi fallisce | nuovo |
| G2-11 | Media | `pacchetto_audit.py`: controllo git non copre `LAVORI`; esito della raccolta pytest non controllato | nuovo |
| G2-12 | Bassa | controlli nativi in inglese nelle schermate («Choose File», «mm/dd/yyyy») | nuovo |

Altre osservazioni non numerate: T7 (la checklist «obbligatoria» del programma va distinta dalle
prescrizioni del DM); R11 (resta una debolezza nella validazione dei tipi numerici, non classificata);
contratto e criteri da riallineare (C12, C13, versione del contratto); D-019 «rinvio motivato
accettabile, compatibilità non certificata».

## Limiti dichiarati dal revisore

Suite completa non eseguibile nel suo ambiente (Flask non installabile): eseguiti 76 test su 204
(moduli senza Flask), tutti verdi. Prove di discriminazione non ripetute. Evidenze CI considerate
documentali, non autenticate. Nessuna chiamata reale ai servizi AI.
