# Registro delle decisioni

> Tipo di documento: **decisione presa**. Una voce per decisione, numerata, mai riscritta (§3.5).
> "Committente" = Massimo Mengozzi (Emme Studio). "Tecnica" = scelta dell'esecutore entro il
> perimetro fissato dal committente, contestabile.

| N. | Data | Decisione | Alternative scartate | Perché | Chi |
|---|---|---|---|---|---|
| D-001 | 2026-11-30 | Due livelli di agente: PM + subagenti nello sviluppo **e** Coordinatore AI con subagenti dentro il programma | solo sviluppo; solo dentro | richiesta del committente (quesito 1 = 3) | Committente |
| D-002 | 2026-11-30 | App Python locale, interfaccia nel browser, compilata da GitHub Actions in .exe (Windows) e .app (macOS) | file HTML unico; sorgente + installatore | eseguibile vero, test su macchine reali | Committente |
| D-003 | 2026-11-30 | Rilascio a fasi: prima Windows (collaudo C del committente), poi macOS | entrambi insieme | indicazione del committente | Committente |
| D-004 | 2026-11-30 | Condivisione con file di scambio in cartella condivisa, proprietà per ruolo | nessuna; archivio unico | evita conflitti e corruzione | Committente |
| D-005 | 2026-11-30 | I compiti di proprietario `scuola` sono aggiornati dal tutor | da entrambi con ultimo-scrive-vince | ultimo-scrive-vince crea conflitti; il tutor è il riferimento interno | Tecnica |
| D-006 | 2026-11-30 | Programma generico senza dati del Mattei; al primo avvio chiede i documenti della scuola | profilo Mattei incluso | indicazione del committente (quesito 4) | Committente |
| D-007 | 2026-11-30 | AI: chiavi OpenAI e Anthropic, servizi gratuiti (Gemini API, Ollama) e ponte copia-incolla; programma pienamente funzionante con AI spenta (default) | un solo provider | quesiti 5 e 5-bis | Committente |
| D-008 | 2026-11-30 | Licenza proprietaria Emme Studio; nome provvisorio isolato in `APP_NAME` | GPL, MIT | quesito 7 | Committente |
| D-009 | 2026-11-30 | Versionamento ibrido: commit automatico per giro di audit e push automatico solo sul ramo `sviluppo`; merge su `main`, etichette, rilasci a mano | push a mano; tutto a mano | quesito 8 | Committente |
| D-010 | 2026-11-30 | Audit avversariali solo ChatGPT, inviati con Claude in Chrome | manuale | quesito 6 | Committente |
| D-011 | 2026-11-30 | Stack: Flask + waitress, SQLite, interfaccia HTML/JS senza passaggio di build, chiamate HTTP AI con libreria standard (niente SDK) | FastAPI/uvicorn; Electron; SDK ufficiali | meno dipendenze da impacchettare con PyInstaller; SDK cambiano spesso | Tecnica |
| D-012 | 2026-11-30 | Soglie 180/120 con orario ridotto: arrotondamento per eccesso | per difetto | il DM dice "proporzionalmente" senza regola di arrotondamento: si sceglie la lettura prudente e la si dichiara (§3.7) | Tecnica |
| D-013 | 2026-11-30 | Chiave API nel portachiavi di sistema; se assente solo in memoria per la sessione | file cifrato con password; file in chiaro | il file in chiaro è vietato; la password aggiunge attrito senza vero guadagno | Tecnica |
| D-014 | 2026-11-30 | Nomi dei modelli AI configurabili dall'utente, con valori proposti modificabili | nomi fissi nel codice | i nomi dei modelli cambiano spesso: un nome fisso diventa errato | Tecnica |
| D-015 | 2026-11-30 | Fonte del modello nazionale: testo del DM 226/2022 (copia pubblicata dall'USR Lazio). Le note ministeriali annuali non sono incorporate: le date annuali vengono dai documenti caricati | incorporare la nota 2025/26 | la nota 2026/27 non era uscita al 30/11/2026; incorporare quella vecchia darebbe date sbagliate | Tecnica |
| D-016 | 2026-11-30 | Scadenza stimata del bilancio iniziale = presa di servizio + 2 mesi − 1 giorno (01/09 → 31/10), natura `stimata` | ultimo giorno del secondo mese di calendario; +2 mesi esatti | "entro il secondo mese dalla presa di servizio" (art. 5 c. 1) non fissa il giorno: si sceglie la lettura che non fa mai cadere la scadenza dopo le altre letture, e la si dichiara nel dato (§3.4, §3.7). La scadenza del decreto della scuola, se caricato, prevale | Tecnica |
| D-017 | 2026-11-30 | Documenti e checklist sono locali a ogni installazione, non passano dal file di scambio; i dati della cartella di scambio sono solo percorso, compiti, stati, ore, giorni, punti aperti | scambiare anche i file | i file pesano e possono contenere dati di alunni; l'utente li condivide già con la cartella della scuola | Tecnica |
| D-018 | 2026-11-30 | Modelli proposti: OpenAI `gpt-6-luna`, Anthropic `claude-haiku-5-5`, Gemini `gemini-3.8-flash` (free tier), Ollama `llama3.1` | gpt-4o-mini, gemini-2.0-flash (prima bozza) | la prima bozza usava nomi superati (Gemini 2.x non più disponibile): sostituiti con i nomi letti sulle pagine ufficiali il 30/11/2026; restano modificabili (D-014) | Tecnica |
| D-019 | 2026-11-30 | Intestazione `anthropic-version: 2023-06-01` mantenuta | passare a `2026-10-21` | la documentazione ufficiale corrente usa ancora `2023-06-01` negli esempi; la `2026-10-21` rimuove i parametri di campionamento, che il programma non invia. Migrazione = voce di manutenzione futura, da fare con una chiamata reale di verifica | Tecnica |
| D-020 | 2026-11-30 | Accettati i bivi conservativi dichiarati da W1B (8) e W1C (7) nei rispettivi BLOCCHI.md, in particolare: `ponte.importa` richiede l'assistente acceso; citazioni sotto 10 caratteri = non trovate | — | coerenti con contratto e criteri; nessuno cambia il perimetro | Tecnica |
| D-021 | 2026-11-30 | Accettati i bivi di W2 (BLOCCHI.md): `/api/verifica-cartella` risponde 200 con `ok:false`; avviso privacy salvato per servizio nelle impostazioni; con percorso importato si saltano i passi 3-4 del primo avvio | — | coerenti col contratto; nessuno cambia il perimetro | Tecnica |
