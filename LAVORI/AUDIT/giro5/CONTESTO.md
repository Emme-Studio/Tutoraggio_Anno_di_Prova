# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 5 |
| Data di questa consegna | 2026-11-30 |
| Commit esaminato | `a45a825` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 1475578 | `673c7f8600165bf9be0a3ee1b627468b4c7b0fa06656496efdaa31ad7e7b8279` | artefatto principale: 90 file |
| `CONTESTO.md` | (questo file) | vedi MANIFEST lato autore | contesto |

## 2-bis. Tabella di ancoraggio (estratta programmaticamente dall'archivio)

Unità = file. Prima dell'esame granulare verifica il tuo elenco contro questa tabella su almeno
cinque punti distribuiti (primo, ultimo, e i confini fra le cartelle `docs/`, `tests/`, `tutorprova/`);
se il tuo conteggio diverge, fermati e ricalcola.

| N. | File | Righe | SHA-256 (primi 16) |
|---|---|---|---|
| 1 | `LAVORI/AUDIT/giro1/RIMEDIAZIONE.md` | 40 | dcbb0a8333f23ee9 |
| 2 | `LAVORI/AUDIT/giro1/RISPOSTA_CHATGPT.md` | 2573 | 14dbda3b4923e567 |
| 3 | `LAVORI/AUDIT/giro2/RIMEDIAZIONE.md` | 72 | a85f12fb95ee486d |
| 4 | `LAVORI/AUDIT/giro2/RISPOSTA_CHATGPT_SINTESI.md` | 56 | ce76cb14060f483a |
| 5 | `LAVORI/AUDIT/giro3/RIMEDIAZIONE.md` | 60 | 5b8081e6a176d8a2 |
| 6 | `LAVORI/AUDIT/giro3/RISPOSTA_CHATGPT_SINTESI.md` | 51 | a90500e0fa43b87a |
| 7 | `LAVORI/AUDIT/giro4/RIMEDIAZIONE.md` | 54 | 7cc8992c73cf08ea |
| 8 | `LAVORI/AUDIT/giro4/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8ae190b74ecaad5c |
| 9 | `LAVORI/CI_EVIDENZE.md` | 28 | 9e2cb2ce9c841ac4 |
| 10 | `LAVORI/DISCRIMINAZIONE.md` | 119 | 9573e8e76e340539 |
| 11 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 12 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 13 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 14 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 15 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 16 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 17 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 18 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 19 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 20 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 21 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 22 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 23 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 24 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 25 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 26 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 27 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 28 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 29 | `tutorprova/ai/chiavi.py` | 92 | 3873143492f69938 |
| 30 | `tutorprova/ai/coordinatore.py` | 152 | 45cabbc1bc1b8de6 |
| 31 | `tutorprova/ai/ponte.py` | 64 | 51567ce5fd959c97 |
| 32 | `tutorprova/ai/proposte.py` | 257 | e6602f8876097263 |
| 33 | `tutorprova/ai/servizi.py` | 239 | 4684eaa2c303ed5e |
| 34 | `tutorprova/ai/subagenti.py` | 313 | 73a4dc49caba0b04 |
| 35 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 36 | `tutorprova/config.py` | 100 | e1d48fc260792617 |
| 37 | `tutorprova/db.py` | 312 | d1878145b3907f09 |
| 38 | `tutorprova/documenti.py` | 313 | 3cb2e85707048477 |
| 39 | `tutorprova/dominio.py` | 936 | 086d790e790ce7ec |
| 40 | `tutorprova/esporta.py` | 257 | 8c5e2cfa87599ca8 |
| 41 | `tutorprova/modello_nazionale.py` | 124 | fcfaffedc09ebf8a |
| 42 | `tutorprova/rotte.py` | 558 | b56376623f8679e6 |
| 43 | `tutorprova/scambio.py` | 586 | a8fbcf7393f9d244 |
| 44 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 45 | `tutorprova/static/app.js` | 972 | 21c7d516e6b4b778 |
| 46 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 47 | `tutorprova/static/stile.css` | 64 | 18c38654014dda6e |
| 48 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 49 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 50 | `tests/test_ai.py` | 860 | aea562f6779adff5 |
| 51 | `tests/test_api.py` | 619 | dd6482156f0a39c5 |
| 52 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 53 | `tests/test_documenti.py` | 243 | 60725d53ba4e2825 |
| 54 | `tests/test_dominio.py` | 342 | 9b29214c8632d633 |
| 55 | `tests/test_esporta.py` | 306 | 0228fb277b3f4813 |
| 56 | `tests/test_giro4.py` | 445 | 67622fdd52c83ed4 |
| 57 | `tests/test_modello.py` | 40 | 6d57152694ef788e |
| 58 | `tests/test_scambio.py` | 721 | d1824bc9d185c158 |
| 59 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 60 | `tests/test_ui.py` | 638 | 5b7a41369a2cc2d7 |
| 61 | `docs/COLLAUDO_LIVELLO_C.md` | 93 | 24bee78c77a6e822 |
| 62 | `docs/CONTRATTO_DATI.md` | 198 | bcca2936239b0ee0 |
| 63 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | 6b0221502d27d87d |
| 64 | `docs/DECISIONI.md` | 46 | 429c7a6be5e5f044 |
| 65 | `docs/GUIDA_UTENTE.md` | 155 | e1c1e4a0ea615e42 |
| 66 | `docs/STATO.md` | 162 | ce97811229e1bad1 |
| 67 | `docs/schermate/03_dati_percorso.jpg` | binario | 232cd4285203f480 |
| 68 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | ab2d682f2c69d08f |
| 69 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | 3cf17adb3e32bee3 |
| 70 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | 65e14ad96748d7de |
| 71 | `docs/schermate/09_assistente_proposta.jpg` | binario | daa873efd1eabeb6 |
| 72 | `docs/schermate/10_avviso_privacy.jpg` | binario | 05dc9a6dcec10313 |
| 73 | `docs/schermate/12_ore.jpg` | binario | 224fb58d5586f3d6 |
| 74 | `docs/schermate/13_giorni.jpg` | binario | 7d362ba257964f16 |
| 75 | `docs/schermate/16_condivisione.jpg` | binario | 336152f166cdaacd |
| 76 | `docs/schermate/18_impostazioni.jpg` | binario | 11769518f1416df1 |
| 77 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 78 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 79 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 80 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 81 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 82 | `strumenti/audit_contesto_modello.md` | 94 | 66126ceaca237920 |
| 83 | `strumenti/audit_prompt_modello.md` | 46 | c5178dd68cc0bf48 |
| 84 | `strumenti/pacchetto_audit.py` | 120 | 331988dbbb5f3553 |
| 85 | `strumenti/prova_discriminazione.py` | 69 | 6c78ed50ec46f0d0 |
| 86 | `strumenti/prove_discriminazione.json` | 905 | 722fbe7a3d2b0e2b |
| 87 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 88 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 89 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 90 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 255 tests collected in 0.64s); la CI GitHub la esegue su Ubuntu, Windows e macOS
(`.github/workflows/ci.yml`) e compila gli eseguibili (`build.yml`).

**Evidenze allegate nell'archivio:** esiti della CI su Ubuntu, Windows e macOS per il commit del codice
(`LAVORI/CI_EVIDENZE.md`), esito integrale delle prove di discriminazione (`LAVORI/DISCRIMINAZIONE.md`),
schermate dell'interfaccia prese da Chromium con Playwright dai test UI (`docs/schermate/*.jpg`, utili per T5),
incarichi ed esiti dei subagenti (`LAVORI/*/`), risposte e rimediazioni dei giri di audit precedenti
(`LAVORI/AUDIT/giro*/`). Esclusi per dimensione: le schermate PNG citate in
`LAVORI/W2_rotte_interfaccia/INCARICO.md` (sostituite dalle schermate aggiornate in `docs/schermate/`).

**Limiti già dichiarati dall'autore (non ripresentarli come rilievi indipendenti; puoi contestarli se
ritieni la dichiarazione insufficiente):** servizi AI reali mai chiamati (solo server finti locali);
portachiavi reale provato solo in CI; nessun collaudo a occhio ancora eseguito
(`docs/COLLAUDO_LIVELLO_C.md`); licenza provvisoria da rivedere con un legale; le date annuali
dell'anno di prova non sono nel programma per scelta (D-015).

## 4. Criteri di accettazione

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I12 (contratto dei dati v4) in
`docs/CONTRATTO_DATI.md` §2. Vanno verificati uno per uno **sul codice**, non sulla
documentazione. In aggiunta:

| # | Criterio | Come verificarlo |
|---|---|---|
| A1 | Ogni regola presentata come derivante dal DM 226/2022 corrisponde al testo del decreto (articolo e comma) | apri dal vivo il testo del DM 226 del 16/08/2022 e confronta `tutorprova/modello_nazionale.py` |
| A2 | Nessuna data annuale o dato di una scuola specifica inserito nel codice | ricerca testuale |
| A3 | Sicurezza locale: server solo su 127.0.0.1, protezione da richieste di altri siti (Host, Origin, intestazione), chiavi API mai su disco | leggere `server.py`, `avvio.py`, `ai/chiavi.py`, `config.py` |
| A4 | Ogni rifiuto all'utente ha un messaggio leggibile, mai un'azione muta | rotte, `dominio.py`, interfaccia |
| A5 | L'AI non crea mai dati senza approvazione esplicita una per una; le citazioni sono verificate dal codice | `ai/proposte.py`, `ai/coordinatore.py`, `ai/ponte.py` |
| A6 | Test che sorvegliano davvero ciò che dichiarano (un test che non può fallire è un difetto) | per i criteri principali indica una perturbazione del codice che il test NON intercetterebbe |

### 4-bis. Criteri di forma (codice e interfaccia)

| # | Criterio | Come verificarlo |
|---|---|---|
| F1 | Interfaccia interamente in italiano, nessun testo segnaposto o residuo di modello | ricerca testuale in `tutorprova/static/` |
| F2 | Nessuna risorsa esterna (CDN, font, script remoti): il programma lavora offline | ricerca di `http` in HTML/JS/CSS |
| F3 | Controlli disabilitati sempre accompagnati dalla spiegazione visibile | `app.js` |
| F4 | Riferimenti interni validi: ogni file citato dalla documentazione o dagli spec esiste | confronto con l'archivio |
| F5 | Nessun codice morto o duplicato evidente fra moduli | lettura |

Tolleranze: nessuna.

## 5. Regole di calibrazione (vedi PROMPT)

## 6. Tabella di rimediazione

## Tabella di rimediazione del giro 4 (commit esaminato 3c6bc7c → commit corretto: vedi CONTESTO §1)

Arbitrato dell'autore, prima di entrare nel merito:

- **E2, identità dell'esame:** superato (87/87 file e impronte; righe e funzioni citate esistenti).
- **E1:** non applicabile (9 rilievi, 4 Critici e 4 Alti).
- **E10, verifiche dichiarate:** G4-03 e il punto «a capo» di G4-06 **riprodotti dall'autore** con uno script
  indipendente prima di correggere; G4-07 confermato leggendo `_applica_stati` (proprietario corrente invece di
  quello valido quando lo stato fu impostato). G4-01, G4-02, G4-04 (concorrenza) confermati con test deterministici
  che fermano un thread fra controllo e scrittura e osservano l'interferenza sulla versione esaminata (ogni prova
  di discriminazione G4-* riporta il codice al comportamento esaminato e osserva il rosso). G4-05, G4-08, G4-09
  confermati per lettura e da test che falliscono sulla versione esaminata.
- **Raccomandazione strutturale accolta:** confine transazionale unico per ogni operazione di dominio
  (D-036), istantanea del backup, validatori per tutte le entità persistenti, consenso nel punto della chiamata,
  test di concorrenza deterministici e sequenze multiple riproducibili.

Una scelta architetturale è stata chiesta al committente: D-035 per G4-07 (opzione B, consigliata: stati con la
revisione d'origine e storia dei proprietari).

| # | Gravità | Correzione | Test / prova | Verifica del revisore |
|---|---|---|---|---|
| G4-01 | Critica | `dominio.atomica` su ogni funzione che controlla una precondizione e poi scrive (giorni, eliminazione mese, aggiornamento percorso, compiti, stati, ore, punti, checklist, profilo, conclusione dell'avvio); la transazione tiene il blocco dell'archivio: nessuna richiesta concorrente si inserisce | `test_g4_01_giorni_e_cambio_anno_concorrenti` (thread A fermato dopo il controllo del mese; B deve restare in attesa); prova G4-01 | |
| G4-02 | Critica | `elimina_documento` tiene il blocco dell'archivio per tutta l'operazione (controllo dell'ultimo file, spostamento in quarantena, cancellazione, compensazione) | `test_g4_02_eliminazioni_concorrenti_dell_ultimo_obbligatorio`; prova G4-02 | |
| G4-03 | Critica | Regola unica `scadenza_derivata_coerente`: le scadenze calcolate dal percorso (N24 «norma», bilancio «stimata») corrispondono al percorso. Nello scambio una definizione che non corrisponde resta in sospeso (revisione locale invariata); la lettura ha esito `parziale` e l'intestazione lo dice; la stessa regola vale per la modifica a mano e per il ripristino | `test_g4_03_scadenza_di_norma_resta_con_l_anno_in_sospeso`, `test_g4_03_intestazione_sincronizzazione_parziale` (UI); prove G4-03, G4-03-modifica, G4-03-ui, G4-03-sequenze | |
| G4-04 | Critica | `backup_json` legge tutte le tabelle nella stessa transazione; nel ripristino il controllo «archivio vuoto» è dentro la transazione delle scritture | `test_g4_04_backup_come_istantanea` (caricamento fermato a metà backup); prova G4-04 | |
| G4-05 | Alta | `_valida_altre_entita`: UUID4 di installazione, compiti, giorni, attività, punti, documenti e proposte; istanti ISO; JSON delle proposte (oggetti), coerenza stato/decisione; documenti (tipo, SHA-256, byte, pagine, autore); pagine del testo; storia dei proprietari e origine degli stati (D-035) | `test_g4_05_ripristino_verifica_tutte_le_entita` (6 casi); prove G4-05, G4-05-origine | |
| G4-06 | Alta | `valida_uuid4` con `fullmatch`; l'importazione iniziale legge tramite `_dentro` (risolve anche i collegamenti simbolici), rifiuta percorsi assoluti esterni e controlla che il nome del file corrisponda a percorso e ruolo | `test_g4_06_importazione_dentro_la_cartella_e_uuid_esatto` (salta dove i collegamenti simbolici non sono disponibili); prove G4-06-uuid, G4-06-importazione | |
| G4-07 | Alta | **D-035 (scelta del committente):** `rifdef_stato_R` su ogni stato e `storia_proprietario` per revisione, scritta dal creatore e trasmessa con la definizione; nello scambio lo stato si valuta con il proprietario della sua revisione; uno stato che si riferisce a una definizione non ancora arrivata resta in sospeso. Il controllo di R07 resta | `test_g4_07_convergenza_in_ogni_ordine`, `test_g4_07_stato_non_autorizzato_resta_rifiutato`; prove G4-07, G4-07-sequenze, R07 | |
| G4-08 | Media | Confronti sulle ore effettive; l'arrotondamento a due decimali serve solo a mostrarle; totale calcolato dalle somme effettive | `test_g4_08_soglie_confrontate_sul_valore_effettivo`; prove G4-08, R12 | |
| G4-09 | Alta | `servizi.richiedi_consenso` nel punto in cui i dati partono, per il servizio chiamato e con le impostazioni lette in quel momento; i test dei server finti danno il consenso esplicitamente | `test_g4_09_consenso_verificato_per_il_servizio_chiamato`; prova G4-09 | |

### Test di composizione esteso

`test_g4_sequenze_multiple_valide_ripristinabili_e_convergenti`: 12 sequenze di 20 passi (semi fissi, quindi
riproducibili; con `TUTORPROVA_SEMI=N` se ne eseguono N) con operazioni ammesse dei due ruoli (stati, cambi di
proprietario, giorni ed eliminazioni, cambi d'anno con percentuale e presa di servizio, proposte AI approvate o
rifiutate, ore, punti aperti) e sincronizzazioni in ordine casuale, spesso assenti per far incrociare le modifiche.
Dopo ogni passo entrambe le installazioni sono valide e il loro backup si ripristina identico; alla fine le due
copie coincidono su tutti i dati scambiati, revisioni comprese. Eseguito anche con 80 semi: tutti verdi.

**Capacità discriminante misurata (§1):** riportando G4-07 al comportamento esaminato, su 60 semi falliscono i semi
2, 35 e 56 (3/60); il seme 2 è fra i 12 predefiniti, quindi la prova G4-07-sequenze discrimina. Le prove
G4-03-sequenze e G3-01-sequenze discriminano anch'esse. Il test mirato `test_g4_07_*` resta la difesa principale
per G4-07; il generatore è una rete in più, non una dimostrazione universale.

**Difetto del test trovato e corretto durante la misura:** la prima versione del generatore sceglieva i compiti in
ordine di id, che sono casuali: le sequenze non erano riproducibili (3 o 4 fallimenti su 60 a seconda
dell'esecuzione). Ora l'ordine è per `ordine` e titolo.

### Residui del giro 3 secondo il revisore

G3-01, G3-02, G3-04, G3-05, G3-07, G3-08, G3-11 (parziali) sono chiusi dalle righe G4 corrispondenti
(G4-01, G4-03, G4-05, G4-06, G4-02, G4-09, G4-03).


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
