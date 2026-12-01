# Rimediazione del giro 12 di audit

Base congelata: commit `278b060` (codice di `650e938`, rev17). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 4 (Critici 0, Alti 1, Medi 2, Bassi oggettivi 1). Accettati: 4. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria per la correzione (tecniche, D-044). Restano aperte, del committente:
Gemini (giro 10) e firma degli eseguibili.

## Arbitrato

- **E2:** superato (114/114 nomi e impronte, SHA-256 e CRC).
- **E10:** ogni rilievo riprodotto con un test rosso sul codice di 650e938 (`ROSSO_SU_b90d4bf.txt`: 16 falliti,
  13 passati fra protettivi e parametri già respinti). G12-04 riprodotto nel browser vero con Playwright.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su b90d4bf) | Prove di discriminazione |
|---|---|---|---|---|---|
| G12-01 | Alta | Corretto | `_riga_proposta` ricalcola alla lettura la verifica delle proposte in attesa (elenco, rotta, lettura singola); `_in_attesa` legge l'esito salvato, così `approva` lo aggiorna nell'archivio quando cambia; la lettura non scrive | `test_g12_01_proposta_in_attesa_riverificata_quando_si_presenta`, `…_anche_dopo_il_ripristino`, `…_rotta_dell_elenco` (strato dell'interfaccia); protettivo `…_la_lettura_non_scrive` | G12-01, G12-01-rotta, G12-01-decisione (trovata durante la correzione: con la sola lettura aggiornata `approva` non salvava più l'esito nuovo, lo ha segnalato `test_ai.py::test_citazione_riverificata_all_approvazione`) |
| G12-02 | Media | Corretto | `_numero` intercetta anche `OverflowError` (vale per tutti i chiamanti: ore delle attività e dei compiti) | `test_g12_02_numero_troppo_grande` (2), `…_api_ore_e_compiti` (400 e archivio invariato) | G12-02, G12-02-api |
| G12-03 | Media | Corretto | Natura della scadenza: tipo controllato prima del predefinito; assente o vuota → predefinito | `test_g12_03_natura_di_tipo_non_valido` (8; True, 1, ["utente"] erano già respinti); protettivo `…_valori_ammessi_e_campo_assente` | G12-03 |
| G12-04 | Bassa (oggettivo) | Corretto | `isoDaIt`: `setUTCFullYear`, anni 0001–9999, anno a quattro cifre | `test_ui.py::test_g12_04_date_dell_interfaccia_come_il_dominio` (10 casi, nel browser; con controllo che ogni risultato sia accettato dal dominio Python) | G12-04-anno, G12-04-utc |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Decisione su un esito già ricalcolato** (vedi G12-01-decisione): corretto prima del commit.
2. Altre conversioni di date nell'interfaccia: `itDaIso` lavora sul testo AAAA-MM-GG (quattro cifre garantite dal
   dominio); `fmtOra` riguarda solo istanti scritti dal programma. Nessun altro caso.
3. Altre conversioni `float()` nel codice: solo il riepilogo delle ore su valori già validati. Nessun altro caso.

## Numeri

- Suite: 584 test verdi su Linux (555 + 19 in `tests/test_giro12.py` + 10 in `tests/test_ui.py`).
- Prove di discriminazione: 248 (240 + 8), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Non eseguito

- Collaudo di livello C: a carico del committente.
