# ESITO W2 — Rotte HTTP e interfaccia
## Fatto
- `tutorprova/rotte.py` (tutte le rotte dell'incarico + 3 di supporto, vedi BLOCCHI.md), gestione errori (ErroreDominio già gestito; imprevisti → 500 generico, dettaglio in registro.log, mai lo stack al browser).
- Interfaccia HTML/CSS/JS senza librerie né CDN: primo avvio guidato in 5 passi (C32), scadenzario (C31), ore, giorni, documenti+checklist, punti aperti, condivisione (sync all'apertura e ogni 5 min), assistente AI (ponte e servizi, avviso privacy, proposte una per volta), impostazioni.
- 23 test in `tests/test_api.py`, 14 in `tests/test_ui.py` (Playwright/Chromium, server waitress reale, console controllata). 19 schermate in `schermate/`.
## File scritti (con sha256)
- d82957b188724e887b1507502a0686f7a4655e9f6883d04cb408dda0b8ee216e  tutorprova/rotte.py
- 22f6d74032c00e963c3079a7d8d4fd93c3099fd1f28eb4a2794c44fe3c678019  tutorprova/static/index.html
- b2797be2b7fc6c7d1586ddfc4c4263c4b49518ec0468271aacc9475ef664ed60  tutorprova/static/app.js
- 4be124f7300ff0ae606da4f1d76c9c8fbd619f3adc869e5e30fd0b16df1e1bfb  tutorprova/static/stile.css
- 4d989d2e08ea63adbac14531283f28ee0fab0b598fdba413b73fbcd862286d3e  tests/test_api.py
- 0cac2fe04a9bc682f3637b3de63724c250ee1894baa4019008c3f29cc5fa5e94  tests/test_ui.py
- 710337dd59f103b5cf25cd446911aa394fe3664190b0f9dd546816c642ec4744  LAVORI/W2_rotte_interfaccia/prove.json
(più `schermate/*.png`, `BLOCCHI.md`, questo file)
## Criteri e prove di discriminazione
Strumento: copia di `strumenti/prova_discriminazione.py` in /tmp/disc_w2 con RADICE e JSON adattati (originale non toccato), prove in `prove.json`; usa `python -B` e PYTHONDONTWRITEBYTECODE=1. Comando: `cd /tmp/disc_w2 && PYTHONDONTWRITEBYTECODE=1 python3 -B prova.py`. Per ogni prova: rosso, messaggio atteso trovato, sha256 identico dopo il ripristino, verde dopo. Verificati anche gli sha256 di dominio.py, server.py, rotte.py, app.js prima/dopo (tutti OK).
| Prova | Test | Perturbazione | Messaggio rosso | Esito |
|---|---|---|---|---|
| C05 | test_api::test_stato_non_consentito | tolto controllo in dominio.cambia_stato | assert 200 == 403 | DISCRIMINA |
| C06 | test_api::test_definizione_altrui | tolto controllo in modifica_compito | 200 == 403 | DISCRIMINA |
| C09 (neo e tutor) | test_ore_altrui, test_ore_altrui_lato_tutor | tolto controllo categoria | 201 == 403 | DISCRIMINA |
| C13 | test_checklist_bloccante | `if mancanti` → `if False` | 200 == 409 | DISCRIMINA |
| C13-ui | test_ui::test_concludi_disabilitato… | `concludi.disabled=false` | Locator expected to be disabled | DISCRIMINA |
| C30 host / origin / intestazione | test_host_origin | tolto ciascun controllo in server.py | 200 == 403 | DISCRIMINA (3/3) |
| C31 disabled | test_cambio_stato_proprio_e_altrui | `disabled:false` | expected to be disabled | DISCRIMINA |
| C31 spiegazione | idem | rimossa la span .motivo | expected to be visible | DISCRIMINA |
| C31 cambio | idem | handler non invia il POST | Complessivo: Fatto (trovato "Da fare") | DISCRIMINA (alla prima esecuzione la stringa attesa era sbagliata: corretta, rieseguita) |
| chiavi | test_chiavi_mai_restituite | /api/chiavi restituisce il valore | SEGRETISSIMA | DISCRIMINA |
C32 (flusso end-to-end) non ha perturbazione prevista dai criteri.
## Suite completa
`cd /home/claude/tutoraggio_anno_di_prova && PYTHONDONTWRITEBYTECODE=1 python3 -B -m pytest -p no:cacheprovider -q` → `183 passed in 38.80s`
## NON provato / limiti
- Solo Chromium headless su Linux: non Firefox/Safari/Edge, non Windows/macOS, non schermi piccoli/mobile.
- Accessibilità: solo etichette, ruoli e navigazione da tastiera impostati; nessuna verifica con screen reader né misura formale del contrasto.
- Servizi AI reali (OpenAI/Anthropic/Gemini/Ollama) e portachiavi di sistema non provati; l'esecuzione diretta (`/ai/esegui`) è provata solo fino al rifiuto con assistente spento e fino all'avviso privacy nella UI, non con risposta di un server finto.
- Sincronizzazione automatica ogni 5 minuti: il timer non è stato atteso nei test (provati: avvio, pulsante, scrittura del file); indicazione di fallimento provata a livello API, non nel browser.
- Il pulsante "Chiudi il programma" non è stato premuto nei test UI (chiamata /api/esci provata via client Flask con ARRESTO finto).
- Ripristino backup dalla UI non provato (provato via API). Copia negli appunti: provata solo la comparsa dell'avviso, non il contenuto degli appunti.
- Console: i rifiuti provocati di proposito producono "Failed to load resource 4xx" nel browser, ammessi solo in 4 test (vedi BLOCCHI.md punto 9).
- Prove di discriminazione su file non miei (dominio.py, server.py) sono state temporanee e ripristinate con sha256 verificato.
## Bivi incontrati
Vedi BLOCCHI.md (9 bivi, più l'osservazione sul nome file sanificato).
