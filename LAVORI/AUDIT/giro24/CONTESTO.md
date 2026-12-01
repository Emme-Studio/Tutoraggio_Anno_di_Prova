# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 24 |
| Data di questa consegna | 2026-12-01 |
| Commit esaminato | `9e2cdb5` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 1841179 | `7d6b3fad0bfa533d91503f4cd16fa076d3263b375f56224d5740f2187495d3e2` | artefatto principale: 162 file |
| `CONTESTO.md` | (questo file) | vedi MANIFEST lato autore | contesto |

## 2-bis. Tabella di ancoraggio (estratta programmaticamente dall'archivio)

Unità = file. Prima dell'esame granulare verifica il tuo elenco contro questa tabella su almeno
cinque punti distribuiti (primo, ultimo, e i confini fra le cartelle `docs/`, `tests/`, `tutorprova/`);
se il tuo conteggio diverge, fermati e ricalcola.

| N. | File | Righe | SHA-256 (primi 16) |
|---|---|---|---|
| 1 | `LAVORI/AUDIT/giro1/RIMEDIAZIONE.md` | 40 | dcbb0a8333f23ee9 |
| 2 | `LAVORI/AUDIT/giro1/RISPOSTA_CHATGPT.md` | 2573 | 14dbda3b4923e567 |
| 3 | `LAVORI/AUDIT/giro10/RIMEDIAZIONE.md` | 62 | e4dffde7f83c855a |
| 4 | `LAVORI/AUDIT/giro10/RISPOSTA_CHATGPT_SINTESI.md` | 48 | ae15c2a49c69730f |
| 5 | `LAVORI/AUDIT/giro10/ROSSO_SU_72a0188.txt` | 58 | 0b8dd37282abf6f3 |
| 6 | `LAVORI/AUDIT/giro11/RIMEDIAZIONE.md` | 56 | a6efd9dab387cfd1 |
| 7 | `LAVORI/AUDIT/giro11/RISPOSTA_CHATGPT_SINTESI.md` | 42 | cda632ad2974fef7 |
| 8 | `LAVORI/AUDIT/giro11/ROSSO_SU_2d5fbbd.txt` | 17 | 10e0b42fdf93a035 |
| 9 | `LAVORI/AUDIT/giro12/RIMEDIAZIONE.md` | 38 | cdd77bca7025f714 |
| 10 | `LAVORI/AUDIT/giro12/RISPOSTA_CHATGPT_SINTESI.md` | 38 | a553889864593f98 |
| 11 | `LAVORI/AUDIT/giro12/ROSSO_SU_b90d4bf.txt` | 19 | 31fb3867210697d7 |
| 12 | `LAVORI/AUDIT/giro13/RIMEDIAZIONE.md` | 77 | a21d83d9cd660ff2 |
| 13 | `LAVORI/AUDIT/giro13/RISPOSTA_CHATGPT_SINTESI.md` | 37 | 39a3b999aca04b51 |
| 14 | `LAVORI/AUDIT/giro13/ROSSO_SU_b7bf0e7.txt` | 25 | 3af9c02b18aa4b29 |
| 15 | `LAVORI/AUDIT/giro14/RIMEDIAZIONE.md` | 61 | 255bf1c8c0ae52b0 |
| 16 | `LAVORI/AUDIT/giro14/RISPOSTA_CHATGPT_SINTESI.md` | 43 | ef1a6789b373c3f5 |
| 17 | `LAVORI/AUDIT/giro14/ROSSO_SU_be3fa84.txt` | 146 | 1b684bd55048d8d3 |
| 18 | `LAVORI/AUDIT/giro15/RIMEDIAZIONE.md` | 73 | b85cd533a45dea3c |
| 19 | `LAVORI/AUDIT/giro15/RISPOSTA_CHATGPT_SINTESI.md` | 39 | 5dc11e60c1275355 |
| 20 | `LAVORI/AUDIT/giro15/ROSSO_SU_13facb0.txt` | 453 | eef1f2d5c16542e7 |
| 21 | `LAVORI/AUDIT/giro16/RIMEDIAZIONE.md` | 63 | a69bd765ac949842 |
| 22 | `LAVORI/AUDIT/giro16/RISPOSTA_CHATGPT_SINTESI.md` | 34 | fb7189e71a324d27 |
| 23 | `LAVORI/AUDIT/giro16/ROSSO_SU_2ace224.txt` | 481 | feab7d584f4caf4a |
| 24 | `LAVORI/AUDIT/giro17/RIMEDIAZIONE.md` | 68 | 8c0933241eddbfda |
| 25 | `LAVORI/AUDIT/giro17/RISPOSTA_CHATGPT_SINTESI.md` | 33 | 5fca525527f1cd9d |
| 26 | `LAVORI/AUDIT/giro17/ROSSO_SU_a4310a6.txt` | 133 | 4e7d806ee1eba2d3 |
| 27 | `LAVORI/AUDIT/giro18/RIMEDIAZIONE.md` | 55 | 7d72d846b315e553 |
| 28 | `LAVORI/AUDIT/giro18/RISPOSTA_CHATGPT_SINTESI.md` | 31 | f31aba6678b3ade5 |
| 29 | `LAVORI/AUDIT/giro18/ROSSO_SU_2db1e16.txt` | 84 | 5bb646a96b97496c |
| 30 | `LAVORI/AUDIT/giro19/RIMEDIAZIONE.md` | 57 | e10f9bc68c8a596b |
| 31 | `LAVORI/AUDIT/giro19/RISPOSTA_CHATGPT_SINTESI.md` | 35 | dd3fc7c2a1660550 |
| 32 | `LAVORI/AUDIT/giro19/ROSSO_SU_19f1298.txt` | 118 | f112d716bf67c973 |
| 33 | `LAVORI/AUDIT/giro2/RIMEDIAZIONE.md` | 72 | a85f12fb95ee486d |
| 34 | `LAVORI/AUDIT/giro2/RISPOSTA_CHATGPT_SINTESI.md` | 56 | ce76cb14060f483a |
| 35 | `LAVORI/AUDIT/giro20/RIMEDIAZIONE.md` | 57 | b29b59cb49d5a5fb |
| 36 | `LAVORI/AUDIT/giro20/RISPOSTA_CHATGPT_SINTESI.md` | 30 | eeec2f94793026bd |
| 37 | `LAVORI/AUDIT/giro20/ROSSO_SU_223b627.txt` | 88 | b5d992c62d8ffff6 |
| 38 | `LAVORI/AUDIT/giro21/RIMEDIAZIONE.md` | 75 | 22c5c67f06b70f92 |
| 39 | `LAVORI/AUDIT/giro21/RISPOSTA_CHATGPT_SINTESI.md` | 38 | 7fd67462c7dc0b08 |
| 40 | `LAVORI/AUDIT/giro21/ROSSO_SU_a3d11e8.txt` | 117 | 8b064ec65cabea16 |
| 41 | `LAVORI/AUDIT/giro22/RIMEDIAZIONE.md` | 88 | 3d25fa6805b92bd1 |
| 42 | `LAVORI/AUDIT/giro22/RISPOSTA_CHATGPT_SINTESI.md` | 32 | ed712a7cbf14e936 |
| 43 | `LAVORI/AUDIT/giro22/ROSSO_SU_9129961.txt` | 110 | 223f358bdb3e478c |
| 44 | `LAVORI/AUDIT/giro23/RIMEDIAZIONE.md` | 86 | 2993e8208a8d8874 |
| 45 | `LAVORI/AUDIT/giro23/RISPOSTA_CHATGPT_SINTESI.md` | 32 | f97e96b3f094172c |
| 46 | `LAVORI/AUDIT/giro23/ROSSO_SU_467b52c.txt` | 136 | eed188a5bcbd1d15 |
| 47 | `LAVORI/AUDIT/giro3/RIMEDIAZIONE.md` | 60 | 5b8081e6a176d8a2 |
| 48 | `LAVORI/AUDIT/giro3/RISPOSTA_CHATGPT_SINTESI.md` | 51 | a90500e0fa43b87a |
| 49 | `LAVORI/AUDIT/giro4/RIMEDIAZIONE.md` | 54 | 7cc8992c73cf08ea |
| 50 | `LAVORI/AUDIT/giro4/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8ae190b74ecaad5c |
| 51 | `LAVORI/AUDIT/giro5/RIMEDIAZIONE.md` | 68 | 5ff2ea018441b2b0 |
| 52 | `LAVORI/AUDIT/giro5/RISPOSTA_CHATGPT_SINTESI.md` | 51 | 4d78d568dccd5d26 |
| 53 | `LAVORI/AUDIT/giro6/RIMEDIAZIONE.md` | 55 | bc88d9d9776fc376 |
| 54 | `LAVORI/AUDIT/giro6/RISPOSTA_CHATGPT_SINTESI.md` | 55 | dc30db1114802eaf |
| 55 | `LAVORI/AUDIT/giro7/RIMEDIAZIONE.md` | 51 | 0a157593a23c62b1 |
| 56 | `LAVORI/AUDIT/giro7/RISPOSTA_CHATGPT_SINTESI.md` | 47 | 70aed21e69c6e113 |
| 57 | `LAVORI/AUDIT/giro8/RIMEDIAZIONE.md` | 48 | d99c724cf0897531 |
| 58 | `LAVORI/AUDIT/giro8/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8c8d0b95ee521f95 |
| 59 | `LAVORI/AUDIT/giro9/RIMEDIAZIONE.md` | 69 | 5315132a26b6c00a |
| 60 | `LAVORI/AUDIT/giro9/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8f6cc4dadcb90607 |
| 61 | `LAVORI/AUDIT/giro9/ROSSO_SU_dec1457.txt` | 29 | f3bf345b99e33669 |
| 62 | `LAVORI/CI_EVIDENZE.md` | 23 | 3c77ef34e7aa77b8 |
| 63 | `LAVORI/DISCRIMINAZIONE.md` | 374 | 5288368546eaedcf |
| 64 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 65 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 66 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 67 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 68 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 69 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 70 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 71 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 72 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 73 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 74 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 75 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 76 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 77 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 78 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 79 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 80 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 81 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 82 | `tutorprova/ai/chiavi.py` | 97 | f8d98cedbd3ffb7b |
| 83 | `tutorprova/ai/coordinatore.py` | 155 | f6e178d609b27f03 |
| 84 | `tutorprova/ai/ponte.py` | 66 | fdacc461d4cc9a59 |
| 85 | `tutorprova/ai/proposte.py` | 424 | 8295b610e67f0340 |
| 86 | `tutorprova/ai/servizi.py` | 299 | 05284cf4ed4be713 |
| 87 | `tutorprova/ai/subagenti.py` | 332 | 9d2f7ac8244b2d73 |
| 88 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 89 | `tutorprova/config.py` | 115 | 6ea6fd56f70967a7 |
| 90 | `tutorprova/db.py` | 335 | f6f31897b4995d94 |
| 91 | `tutorprova/documenti.py` | 655 | f35eea4ea28428b6 |
| 92 | `tutorprova/dominio.py` | 1416 | 1acce94785b1784d |
| 93 | `tutorprova/esporta.py` | 302 | a3a664053e7a2b7f |
| 94 | `tutorprova/modello_nazionale.py` | 124 | fcfaffedc09ebf8a |
| 95 | `tutorprova/rotte.py` | 583 | 30a8c7542363c489 |
| 96 | `tutorprova/scambio.py` | 655 | 2a4a1a13e623cd67 |
| 97 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 98 | `tutorprova/static/app.js` | 1018 | bab60e33b84c9f32 |
| 99 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 100 | `tutorprova/static/stile.css` | 63 | 60132b8163dbb057 |
| 101 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 102 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 103 | `tests/test_ai.py` | 879 | 568b46b19772a6dc |
| 104 | `tests/test_api.py` | 711 | e3f133026b7a0762 |
| 105 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 106 | `tests/test_documenti.py` | 243 | 8e13aa4340c7e2b7 |
| 107 | `tests/test_dominio.py` | 347 | 9d2fc996e5b875ae |
| 108 | `tests/test_esporta.py` | 313 | fc037c49b5512cf7 |
| 109 | `tests/test_giro10.py` | 474 | c92404b1f60c2f35 |
| 110 | `tests/test_giro11.py` | 287 | ff45e02706b9e56b |
| 111 | `tests/test_giro12.py` | 130 | 2287f37dfdbe850f |
| 112 | `tests/test_giro13.py` | 213 | 6938baa7141755da |
| 113 | `tests/test_giro14.py` | 253 | f202c443a0c2f096 |
| 114 | `tests/test_giro15.py` | 167 | dccac53a3268b0d9 |
| 115 | `tests/test_giro16.py` | 193 | 72669340a50cbb40 |
| 116 | `tests/test_giro17.py` | 258 | 723c71671d3ad540 |
| 117 | `tests/test_giro18.py` | 185 | cf257e974730471d |
| 118 | `tests/test_giro19.py` | 214 | 6cea29a71c7564bb |
| 119 | `tests/test_giro20.py` | 126 | 2c8d5c355c859b2d |
| 120 | `tests/test_giro21.py` | 205 | b514483448231453 |
| 121 | `tests/test_giro22.py` | 211 | 98dd5329bdc61553 |
| 122 | `tests/test_giro23.py` | 108 | 8b7469e494d99077 |
| 123 | `tests/test_giro4.py` | 446 | b38153b4f41af7da |
| 124 | `tests/test_giro5.py` | 345 | 6baf6109f2b3e44f |
| 125 | `tests/test_giro6.py` | 286 | 8768851c8572f115 |
| 126 | `tests/test_giro7.py` | 280 | 692da13a93817bce |
| 127 | `tests/test_giro8.py` | 240 | cbb51ea133b29f76 |
| 128 | `tests/test_giro9.py` | 439 | 8e046d87f9ac8bce |
| 129 | `tests/test_modello.py` | 40 | 6d57152694ef788e |
| 130 | `tests/test_scambio.py` | 725 | baef82b664199158 |
| 131 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 132 | `tests/test_ui.py` | 845 | 28964a1d503989f3 |
| 133 | `docs/COLLAUDO_LIVELLO_C.md` | 104 | 15c2e376ba0020e6 |
| 134 | `docs/CONTRATTO_DATI.md` | 354 | 7d25f89628e4ee81 |
| 135 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | 6b0221502d27d87d |
| 136 | `docs/DECISIONI.md` | 66 | 238ff5d18fe6da17 |
| 137 | `docs/GUIDA_UTENTE.md` | 167 | d7f5e47ed6eef34c |
| 138 | `docs/STATO.md` | 583 | 3a4d54321c900d0f |
| 139 | `docs/schermate/03_dati_percorso.jpg` | binario | f3dbc4b4630b09f4 |
| 140 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | e4594cb7c6e7ed5e |
| 141 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | e69c9889e6434888 |
| 142 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | 9305c96170a9f493 |
| 143 | `docs/schermate/09_assistente_proposta.jpg` | binario | fc0515136997b228 |
| 144 | `docs/schermate/10_avviso_privacy.jpg` | binario | 6b33fcb603d1dbbe |
| 145 | `docs/schermate/12_ore.jpg` | binario | a070c795e3479986 |
| 146 | `docs/schermate/13_giorni.jpg` | binario | 6920a9fbf3700f15 |
| 147 | `docs/schermate/16_condivisione.jpg` | binario | 6bc92748b34871a1 |
| 148 | `docs/schermate/18_impostazioni.jpg` | binario | 5c3c67a1fcf3d517 |
| 149 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 150 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 151 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 152 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 153 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 154 | `strumenti/audit_contesto_modello.md` | 100 | 4ed52107abc2c4e9 |
| 155 | `strumenti/audit_prompt_modello.md` | 46 | aadf6942e87c24e6 |
| 156 | `strumenti/pacchetto_audit.py` | 122 | ca7f5313ac844ecd |
| 157 | `strumenti/prova_discriminazione.py` | 78 | a0b89baa5e008a13 |
| 158 | `strumenti/prove_discriminazione.json` | 3049 | 41eb8e0c4f840841 |
| 159 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 160 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 161 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 162 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 1132 tests collected in 0.61s); la CI GitHub la esegue su Ubuntu, Windows e macOS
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
dell'anno di prova non sono nel programma per scelta (D-015). La verifica delle citazioni confronta il testo
**estratto**: per i Word è letto per intero dentro ogni paragrafo, con esclusioni dichiarate e un controllo di
completezza nei due sensi, con un segnaposto per ciò che non si sa rendere come testo (D-048, D-049); delle
intestazioni e dei piè di pagina si leggono le varianti attive, ma il programma non calcola l'impaginazione (una
variante attiva potrebbe non comparire su nessuna pagina); la formattazione degli stili di tabella non è
considerata (D-052); per i PDF dipende da pypdf, senza una verità con cui confrontarlo (un PDF che disegna i
caratteri in un ordine diverso da quello di lettura può dare un testo diverso da quello visibile).

## 4. Criteri di accettazione

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I12 (contratto dei dati v23) in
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

# Rimediazione del giro 23 di audit

Base congelata: commit `62ec0ab` (codice di `6d81526`, rev28). Revisore: ChatGPT (sforzo Alto). Giro di verifica.
Rilievi ricevuti: 6 (Critici 1, Alti 1, Medi 3, Bassi 1). Accettati: 6. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna nuova necessaria (correzioni tecniche, D-056). Per G23-04 il revisore lasciava
due strade (restringere il codice o dichiarare un'eccezione nel contratto); ho corretto la frase del contratto che io
stesso avevo scritto troppo larga in v22, riportandola alla regola in vigore dal giro 7 (motivo sotto). Restano
aperte, del committente: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (158/158 file; SHA-256, dimensione e CRC dell'archivio).
- **E10:** G23-01, -02, -03, -05, -06 riprodotti con test rossi sul codice di 6d81526 (`ROSSO_SU_467b52c.txt`, in un
  worktree separato di 467b52c con la versione finale dei test nuovi: 14 falliti, 5 passati, elencati sotto).
  G23-01 e G23-02 sono riprodotti **nel browser** (Playwright), allo strato dell'interfaccia: il revisore li aveva
  riprodotti in Node con DOM e HTTP simulati. G23-04: contraddizione verificata leggendo contratto e codice.
- **Indicazione strutturale accolta:** il primo avvio ora distingue «creare» da «correggere» in base allo stato
  persistente (percorso già creato e non concluso), non allo stato della pagina; l'esito della sincronizzazione è
  legato al percorso e alla richiesta che lo hanno prodotto.
- **Responsabilità:** G23-01 e G23-02 sono difetti originari dell'interfaccia (primo avvio e intestazione); G23-03
  originario del giro 10; G23-04 è un errore di formulazione dell'autore nel contratto v22; G23-05 originario
  dell'esportazione; G23-06 originario del dominio.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 467b52c) | Prove di discriminazione |
|---|---|---|---|---|---|
| G23-01 | Critica | Corretto | `app.js`: `percorsoDelWizard()` (percorso corrente non concluso, anche dopo un riavvio); il passo 3 lo precompila e lo corregge con PATCH; senza «Indietro» verso il passo 2 dopo la creazione; secondo invio ignorato durante il primo | `test_ui.py::test_g23_01_indietro_dopo_la_creazione_non_duplica_il_percorso` (rosso: due identificativi), `…_indietro_dopo_un_riavvio` (rosso: «un solo percorso»), `…_doppio_invio_del_passo_3` (aggiunto dopo la prova rossa; discrimina per perturbazione) | G23-01, -riavvio, -doppio |
| G23-02 | Alta | Corretto | `app.js`: `S.syncPer` per percorso; l'esito si registra per il percorso della richiesta e solo se è la sua richiesta più recente; ricarica della vista solo se il percorso è ancora quello selezionato | `test_ui.py::test_g23_02_risposta_tardiva_della_sincronizzazione` (altro percorso, stesso percorso) | G23-02, -percorso |
| G23-03 | Media | Corretto | `dominio`: `_RE_ANNO`, `_RE_MESE`, `mese_nell_anno` con `[0-9]` e `fullmatch`; `subagenti`: data delle uscite con `[0-9]` | `test_g23_03_anno_con_cifre_non_ascii` (3); protettivi `…_mese_con_cifre_non_ascii_o_a_capo` (2, vedi sotto), `…_anno_valido_resta_valido` | G23-03 |
| G23-04 | Media | Corretto (contratto) | `CONTRATTO_DATI` v23: la frase v22 sui messaggi vale per i campi interpretati della risposta; la descrizione degli errori HTTP resta mostrata come dal giro 7 (ripulita della chiave, una riga, ≤300 caratteri, mai nel registro) | — (nessun cambiamento del codice; comportamento già coperto dai test del giro 7) | — |
| G23-05 | Media | Corretto | `esporta._data_excel`: prima del 1° marzo 1900 la scadenza è il testo AAAA-MM-GG (formato «@») | `test_g23_05_data_prima_del_1900_resta_quella` (3); protettivo `…_date_normali_restano_date` | G23-05 |
| G23-06 | Bassa | Corretto | `dominio._nome_del_creatore` alla creazione (dal profilo se manca, altrimenti rifiuto); `aggiorna_percorso` rifiuta lo svuotamento del nome di chi ha creato il percorso | `test_g23_06_nome_del_creatore_dal_profilo` (2), `…_senza_profilo_si_rifiuta`, `…_nome_del_creatore_non_si_svuota`; protettivo `…_nome_dell_altro_ruolo_resta_facoltativo` | G23-06, -svuota |

Test passati su 467b52c (5): `test_g23_03_mese_con_cifre_non_ascii_o_a_capo` (2: lì il mese era già rifiutato da
`mese_nell_anno`, che usava `fullmatch`; la correzione di `_RE_MESE` allinea la regola, non chiude un difetto
osservabile, e nessuna prova la sorveglia), `…_anno_valido_resta_valido`, `…_date_normali_restano_date`,
`…_nome_dell_altro_ruolo_resta_facoltativo` (protettivi).

## Perché G23-04 si corregge nel contratto

La frase v22 («un valore ricevuto da un servizio AI entra in un messaggio d'errore solo se è un codice in forma
chiusa») l'ho scritta io registrando D-055, più larga della decisione: D-055 riguardava il motivo del blocco di
Gemini, e la rimediazione del giro 22 dichiarava esplicitamente che le descrizioni degli errori HTTP, ripulite della
chiave, restavano. Restringere il codice toglierebbe all'utente l'indicazione di che cosa correggere (un nome di
modello sbagliato, una quota esaurita); la descrizione è mostrata solo a lui e non è mai scritta nel registro
(`rotte.py` scrive nel registro solo il tipo degli errori imprevisti; gli `ErroreDominio` non sono registrati). Se il
committente preferisce la regola stretta, il cambiamento è in `servizi._dettaglio_errore`.

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Primo avvio ripreso dopo un riavvio** (passo 5 → 4 → 3 → Avanti) e **doppio invio** del passo 3: stessa forma di
   G23-01.
2. **Due risposte dello stesso percorso in ordine inverso**: stessa forma di G23-02.
3. **Mese con «a capo» finale** e **date delle uscite dei servizi** con `\d`: allineati alle cifre 0-9.

## Test esistenti modificati

- `tests/test_ui.py::test_g4_03_intestazione_sincronizzazione_parziale`: impostava l'esito globale `S.sync`, che non
  esiste più; ora imposta `S.syncPer[S.pid]`. La proprietà (un esito parziale non si annuncia come riuscito) è
  invariata.
- `tests/test_dominio.py::test_g2_numeri_esatti_niente_troncamenti`: crea un percorso del tutor in un archivio del
  neoassunto senza `nome_tutor`; perturbando il controllo della percentuale (prova G2-intero) il rifiuto arrivava
  dalla nuova regola del nome (G23-06) e la prova risultava «NON DISCRIMINA» (prima esecuzione completa: 361/362).
  Il test ora passa `nome_tutor`, così il rifiuto viene solo dalla percentuale; proprietà invariata.

## Prove di discriminazione ritirate o riposizionate

- Nessuna ritirata.
- Riposizionate (la riga perturbata è cambiata con `S.syncPer`): G3-11-intestazione, G4-03-ui.

## Numeri

- Suite: 1132 test verdi su Linux (1112 + 15 in `tests/test_giro23.py` + 5 in `tests/test_ui.py`).
- Prove di discriminazione: 362 (353 + 9 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- Invariati rispetto al giro 22 (scambio e nature riservate; fedeltà del PDF; intestazioni; stili di tabella).
- **Nuovo:** i percorsi già esistenti con il nome di chi li ha creati vuoto restano validi (G23-06 vale per le nuove
  creazioni e le modifiche).

## Non eseguito

- Collaudo di livello C: a carico del committente.


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
