# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 28 |
| Data di questa consegna | 2026-12-01 |
| Commit esaminato | `cb4d762` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 1892844 | `a1437ba7f276902250185bbb1744870bc50348609feb5542a5b762a3dbaa1ee5` | artefatto principale: 180 file |
| `CONTESTO.md` | (questo file) | vedi MANIFEST lato autore | contesto |

## 2-bis. Tabella di ancoraggio (estratta programmaticamente dall'archivio)

Unità = file. Prima dell'esame granulare verifica il tuo elenco contro questa tabella su almeno
cinque punti distribuiti (primo, ultimo, e i confini fra le cartelle `docs/`, `tests/`, `tutorprova/`);
se il tuo conteggio diverge, fermati e ricalcola.

| N. | File | Righe | SHA-256 (primi 16) |
|---|---|---|---|
| 1 | `LAVORI/AUDIT/ELENCO_CRITICI.md` | 22 | 31169612d48d7eb5 |
| 2 | `LAVORI/AUDIT/giro1/RIMEDIAZIONE.md` | 40 | dcbb0a8333f23ee9 |
| 3 | `LAVORI/AUDIT/giro1/RISPOSTA_CHATGPT.md` | 2573 | 14dbda3b4923e567 |
| 4 | `LAVORI/AUDIT/giro10/RIMEDIAZIONE.md` | 62 | e4dffde7f83c855a |
| 5 | `LAVORI/AUDIT/giro10/RISPOSTA_CHATGPT_SINTESI.md` | 48 | ae15c2a49c69730f |
| 6 | `LAVORI/AUDIT/giro10/ROSSO_SU_72a0188.txt` | 58 | 0b8dd37282abf6f3 |
| 7 | `LAVORI/AUDIT/giro11/RIMEDIAZIONE.md` | 56 | a6efd9dab387cfd1 |
| 8 | `LAVORI/AUDIT/giro11/RISPOSTA_CHATGPT_SINTESI.md` | 42 | cda632ad2974fef7 |
| 9 | `LAVORI/AUDIT/giro11/ROSSO_SU_2d5fbbd.txt` | 17 | 10e0b42fdf93a035 |
| 10 | `LAVORI/AUDIT/giro12/RIMEDIAZIONE.md` | 38 | cdd77bca7025f714 |
| 11 | `LAVORI/AUDIT/giro12/RISPOSTA_CHATGPT_SINTESI.md` | 38 | a553889864593f98 |
| 12 | `LAVORI/AUDIT/giro12/ROSSO_SU_b90d4bf.txt` | 19 | 31fb3867210697d7 |
| 13 | `LAVORI/AUDIT/giro13/RIMEDIAZIONE.md` | 77 | a21d83d9cd660ff2 |
| 14 | `LAVORI/AUDIT/giro13/RISPOSTA_CHATGPT_SINTESI.md` | 37 | 39a3b999aca04b51 |
| 15 | `LAVORI/AUDIT/giro13/ROSSO_SU_b7bf0e7.txt` | 25 | 3af9c02b18aa4b29 |
| 16 | `LAVORI/AUDIT/giro14/RIMEDIAZIONE.md` | 61 | 255bf1c8c0ae52b0 |
| 17 | `LAVORI/AUDIT/giro14/RISPOSTA_CHATGPT_SINTESI.md` | 43 | ef1a6789b373c3f5 |
| 18 | `LAVORI/AUDIT/giro14/ROSSO_SU_be3fa84.txt` | 146 | 1b684bd55048d8d3 |
| 19 | `LAVORI/AUDIT/giro15/RIMEDIAZIONE.md` | 73 | b85cd533a45dea3c |
| 20 | `LAVORI/AUDIT/giro15/RISPOSTA_CHATGPT_SINTESI.md` | 39 | 5dc11e60c1275355 |
| 21 | `LAVORI/AUDIT/giro15/ROSSO_SU_13facb0.txt` | 453 | eef1f2d5c16542e7 |
| 22 | `LAVORI/AUDIT/giro16/RIMEDIAZIONE.md` | 63 | a69bd765ac949842 |
| 23 | `LAVORI/AUDIT/giro16/RISPOSTA_CHATGPT_SINTESI.md` | 34 | fb7189e71a324d27 |
| 24 | `LAVORI/AUDIT/giro16/ROSSO_SU_2ace224.txt` | 481 | feab7d584f4caf4a |
| 25 | `LAVORI/AUDIT/giro17/RIMEDIAZIONE.md` | 68 | 8c0933241eddbfda |
| 26 | `LAVORI/AUDIT/giro17/RISPOSTA_CHATGPT_SINTESI.md` | 33 | 5fca525527f1cd9d |
| 27 | `LAVORI/AUDIT/giro17/ROSSO_SU_a4310a6.txt` | 133 | 4e7d806ee1eba2d3 |
| 28 | `LAVORI/AUDIT/giro18/RIMEDIAZIONE.md` | 55 | 7d72d846b315e553 |
| 29 | `LAVORI/AUDIT/giro18/RISPOSTA_CHATGPT_SINTESI.md` | 31 | f31aba6678b3ade5 |
| 30 | `LAVORI/AUDIT/giro18/ROSSO_SU_2db1e16.txt` | 84 | 5bb646a96b97496c |
| 31 | `LAVORI/AUDIT/giro19/RIMEDIAZIONE.md` | 57 | e10f9bc68c8a596b |
| 32 | `LAVORI/AUDIT/giro19/RISPOSTA_CHATGPT_SINTESI.md` | 35 | dd3fc7c2a1660550 |
| 33 | `LAVORI/AUDIT/giro19/ROSSO_SU_19f1298.txt` | 118 | f112d716bf67c973 |
| 34 | `LAVORI/AUDIT/giro2/RIMEDIAZIONE.md` | 72 | a85f12fb95ee486d |
| 35 | `LAVORI/AUDIT/giro2/RISPOSTA_CHATGPT_SINTESI.md` | 56 | ce76cb14060f483a |
| 36 | `LAVORI/AUDIT/giro20/RIMEDIAZIONE.md` | 57 | b29b59cb49d5a5fb |
| 37 | `LAVORI/AUDIT/giro20/RISPOSTA_CHATGPT_SINTESI.md` | 30 | eeec2f94793026bd |
| 38 | `LAVORI/AUDIT/giro20/ROSSO_SU_223b627.txt` | 88 | b5d992c62d8ffff6 |
| 39 | `LAVORI/AUDIT/giro21/RIMEDIAZIONE.md` | 75 | 22c5c67f06b70f92 |
| 40 | `LAVORI/AUDIT/giro21/RISPOSTA_CHATGPT_SINTESI.md` | 38 | 7fd67462c7dc0b08 |
| 41 | `LAVORI/AUDIT/giro21/ROSSO_SU_a3d11e8.txt` | 117 | 8b064ec65cabea16 |
| 42 | `LAVORI/AUDIT/giro22/RIMEDIAZIONE.md` | 88 | 3d25fa6805b92bd1 |
| 43 | `LAVORI/AUDIT/giro22/RISPOSTA_CHATGPT_SINTESI.md` | 32 | ed712a7cbf14e936 |
| 44 | `LAVORI/AUDIT/giro22/ROSSO_SU_9129961.txt` | 110 | 223f358bdb3e478c |
| 45 | `LAVORI/AUDIT/giro23/RIMEDIAZIONE.md` | 86 | 2993e8208a8d8874 |
| 46 | `LAVORI/AUDIT/giro23/RISPOSTA_CHATGPT_SINTESI.md` | 32 | f97e96b3f094172c |
| 47 | `LAVORI/AUDIT/giro23/ROSSO_SU_467b52c.txt` | 136 | eed188a5bcbd1d15 |
| 48 | `LAVORI/AUDIT/giro24/RIMEDIAZIONE.md` | 83 | 847a262d8edb40ef |
| 49 | `LAVORI/AUDIT/giro24/RISPOSTA_CHATGPT_SINTESI.md` | 31 | 073d9358f47c0705 |
| 50 | `LAVORI/AUDIT/giro24/ROSSO_SU_6e29949.txt` | 117 | b2fd07c890c888eb |
| 51 | `LAVORI/AUDIT/giro25/RIMEDIAZIONE.md` | 66 | ea0bacfa8a953c9a |
| 52 | `LAVORI/AUDIT/giro25/RISPOSTA_CHATGPT_SINTESI.md` | 32 | 23149e563486055a |
| 53 | `LAVORI/AUDIT/giro25/ROSSO_SU_a7889c0.txt` | 62 | 2d13262d1e0f4148 |
| 54 | `LAVORI/AUDIT/giro26/RIMEDIAZIONE.md` | 64 | 9ff40dcc95eb038a |
| 55 | `LAVORI/AUDIT/giro26/RISPOSTA_CHATGPT_SINTESI.md` | 28 | ec80ab55b1452783 |
| 56 | `LAVORI/AUDIT/giro26/ROSSO_SU_9ea4f9c.txt` | 43 | 799bf21498441f51 |
| 57 | `LAVORI/AUDIT/giro27/RIMEDIAZIONE.md` | 90 | 9ea3ab544f618e02 |
| 58 | `LAVORI/AUDIT/giro27/RISPOSTA_CHATGPT_SINTESI.md` | 49 | ecac30863c36d8fc |
| 59 | `LAVORI/AUDIT/giro27/ROSSO_SU_8fa039c.txt` | 233 | 57d0ec8c9c7834f4 |
| 60 | `LAVORI/AUDIT/giro3/RIMEDIAZIONE.md` | 60 | 5b8081e6a176d8a2 |
| 61 | `LAVORI/AUDIT/giro3/RISPOSTA_CHATGPT_SINTESI.md` | 51 | a90500e0fa43b87a |
| 62 | `LAVORI/AUDIT/giro4/RIMEDIAZIONE.md` | 54 | 7cc8992c73cf08ea |
| 63 | `LAVORI/AUDIT/giro4/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8ae190b74ecaad5c |
| 64 | `LAVORI/AUDIT/giro5/RIMEDIAZIONE.md` | 68 | 5ff2ea018441b2b0 |
| 65 | `LAVORI/AUDIT/giro5/RISPOSTA_CHATGPT_SINTESI.md` | 51 | 4d78d568dccd5d26 |
| 66 | `LAVORI/AUDIT/giro6/RIMEDIAZIONE.md` | 55 | bc88d9d9776fc376 |
| 67 | `LAVORI/AUDIT/giro6/RISPOSTA_CHATGPT_SINTESI.md` | 55 | dc30db1114802eaf |
| 68 | `LAVORI/AUDIT/giro7/RIMEDIAZIONE.md` | 51 | 0a157593a23c62b1 |
| 69 | `LAVORI/AUDIT/giro7/RISPOSTA_CHATGPT_SINTESI.md` | 47 | 70aed21e69c6e113 |
| 70 | `LAVORI/AUDIT/giro8/RIMEDIAZIONE.md` | 48 | d99c724cf0897531 |
| 71 | `LAVORI/AUDIT/giro8/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8c8d0b95ee521f95 |
| 72 | `LAVORI/AUDIT/giro9/RIMEDIAZIONE.md` | 69 | 5315132a26b6c00a |
| 73 | `LAVORI/AUDIT/giro9/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8f6cc4dadcb90607 |
| 74 | `LAVORI/AUDIT/giro9/ROSSO_SU_dec1457.txt` | 29 | f3bf345b99e33669 |
| 75 | `LAVORI/CI_EVIDENZE.md` | 26 | b31d94cf028f6776 |
| 76 | `LAVORI/D058/ROSSO_SU_01ea051.txt` | 72 | 2f79b25b56e55894 |
| 77 | `LAVORI/DISCRIMINAZIONE.md` | 403 | 9853aa227b14b91a |
| 78 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 79 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 80 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 81 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 82 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 83 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 84 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 85 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 86 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 87 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 88 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 89 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 90 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 91 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 92 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 93 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 94 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 95 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 96 | `tutorprova/ai/chiavi.py` | 97 | f8d98cedbd3ffb7b |
| 97 | `tutorprova/ai/coordinatore.py` | 161 | 6d5c178cbeec1bc5 |
| 98 | `tutorprova/ai/ponte.py` | 66 | fdacc461d4cc9a59 |
| 99 | `tutorprova/ai/proposte.py` | 441 | 811126b4c62fa67d |
| 100 | `tutorprova/ai/servizi.py` | 299 | 05284cf4ed4be713 |
| 101 | `tutorprova/ai/subagenti.py` | 332 | 9d2f7ac8244b2d73 |
| 102 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 103 | `tutorprova/config.py` | 115 | 6ea6fd56f70967a7 |
| 104 | `tutorprova/db.py` | 335 | f6f31897b4995d94 |
| 105 | `tutorprova/documenti.py` | 655 | f35eea4ea28428b6 |
| 106 | `tutorprova/dominio.py` | 1423 | 32e1514b248b020f |
| 107 | `tutorprova/esporta.py` | 302 | a3a664053e7a2b7f |
| 108 | `tutorprova/modello_nazionale.py` | 124 | fcfaffedc09ebf8a |
| 109 | `tutorprova/rotte.py` | 590 | ad55307f4cfcbd2b |
| 110 | `tutorprova/scambio.py` | 658 | 57e98698d3774033 |
| 111 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 112 | `tutorprova/static/app.js` | 1196 | b327a8734e1ee221 |
| 113 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 114 | `tutorprova/static/stile.css` | 63 | 60132b8163dbb057 |
| 115 | `tests/conftest.py` | 41 | 4202a0df0296e7a2 |
| 116 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 117 | `tests/test_ai.py` | 880 | bd21da9d341e5f46 |
| 118 | `tests/test_api.py` | 711 | a580be19dad949fd |
| 119 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 120 | `tests/test_d058.py` | 53 | 7eafe18345c93e11 |
| 121 | `tests/test_documenti.py` | 243 | 8e13aa4340c7e2b7 |
| 122 | `tests/test_dominio.py` | 347 | 9d2fc996e5b875ae |
| 123 | `tests/test_esporta.py` | 313 | fc037c49b5512cf7 |
| 124 | `tests/test_giro10.py` | 476 | 8ab88068022ac42f |
| 125 | `tests/test_giro11.py` | 287 | ff45e02706b9e56b |
| 126 | `tests/test_giro12.py` | 130 | 2287f37dfdbe850f |
| 127 | `tests/test_giro13.py` | 213 | 6938baa7141755da |
| 128 | `tests/test_giro14.py` | 253 | f202c443a0c2f096 |
| 129 | `tests/test_giro15.py` | 167 | dccac53a3268b0d9 |
| 130 | `tests/test_giro16.py` | 193 | 72669340a50cbb40 |
| 131 | `tests/test_giro17.py` | 258 | 723c71671d3ad540 |
| 132 | `tests/test_giro18.py` | 185 | cf257e974730471d |
| 133 | `tests/test_giro19.py` | 214 | 6cea29a71c7564bb |
| 134 | `tests/test_giro20.py` | 126 | 2c8d5c355c859b2d |
| 135 | `tests/test_giro21.py` | 205 | b514483448231453 |
| 136 | `tests/test_giro22.py` | 211 | 98dd5329bdc61553 |
| 137 | `tests/test_giro23.py` | 108 | 8b7469e494d99077 |
| 138 | `tests/test_giro24.py` | 49 | 0ab2b03543b49041 |
| 139 | `tests/test_giro25.py` | 115 | cdab775897b2f8ea |
| 140 | `tests/test_giro26.py` | 34 | 5474f61fc5f5d811 |
| 141 | `tests/test_giro4.py` | 446 | b38153b4f41af7da |
| 142 | `tests/test_giro5.py` | 345 | 6baf6109f2b3e44f |
| 143 | `tests/test_giro6.py` | 286 | 8768851c8572f115 |
| 144 | `tests/test_giro7.py` | 280 | 692da13a93817bce |
| 145 | `tests/test_giro8.py` | 240 | cbb51ea133b29f76 |
| 146 | `tests/test_giro9.py` | 439 | 8e046d87f9ac8bce |
| 147 | `tests/test_modello.py` | 40 | 6d57152694ef788e |
| 148 | `tests/test_scambio.py` | 725 | baef82b664199158 |
| 149 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 150 | `tests/test_ui.py` | 1291 | 1ddfbc07ecf4ffb1 |
| 151 | `docs/COLLAUDO_LIVELLO_C.md` | 106 | 96cda3974d51818b |
| 152 | `docs/CONTRATTO_DATI.md` | 375 | 91d672df999c5ef7 |
| 153 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | d742565a64bdecda |
| 154 | `docs/DECISIONI.md` | 71 | 146528277e1b86ba |
| 155 | `docs/GUIDA_UTENTE.md` | 174 | ef2ffc08f02a301d |
| 156 | `docs/STATO.md` | 688 | 0036dfd42b282724 |
| 157 | `docs/schermate/03_dati_percorso.jpg` | binario | f3dbc4b4630b09f4 |
| 158 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | e4594cb7c6e7ed5e |
| 159 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | e69c9889e6434888 |
| 160 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | 9305c96170a9f493 |
| 161 | `docs/schermate/09_assistente_proposta.jpg` | binario | fc0515136997b228 |
| 162 | `docs/schermate/10_avviso_privacy.jpg` | binario | 6b33fcb603d1dbbe |
| 163 | `docs/schermate/12_ore.jpg` | binario | a070c795e3479986 |
| 164 | `docs/schermate/13_giorni.jpg` | binario | 6920a9fbf3700f15 |
| 165 | `docs/schermate/16_condivisione.jpg` | binario | 6bc92748b34871a1 |
| 166 | `docs/schermate/18_impostazioni.jpg` | binario | 5c3c67a1fcf3d517 |
| 167 | `packaging/README_BUILD.md` | 47 | 9998c4c993929400 |
| 168 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 169 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 170 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 171 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 172 | `strumenti/audit_contesto_modello.md` | 103 | 2f5dc4b052b1cb9a |
| 173 | `strumenti/audit_prompt_modello.md` | 46 | d1cb6184cee93247 |
| 174 | `strumenti/pacchetto_audit.py` | 122 | ca7f5313ac844ecd |
| 175 | `strumenti/prova_discriminazione.py` | 78 | a0b89baa5e008a13 |
| 176 | `strumenti/prove_discriminazione.json` | 3302 | 0db2fe6851e447b0 |
| 177 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 178 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 179 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 180 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 1164 tests collected in 0.66s); la CI GitHub è configurata per eseguirla su Ubuntu, Windows e macOS
(`.github/workflows/ci.yml`) e compila gli eseguibili (`build.yml`).

**Evidenze allegate nell'archivio:** esiti della CI per il commit del codice, con i sistemi su cui la suite è
stata eseguita davvero e i job non eseguiti dichiarati (`LAVORI/CI_EVIDENZE.md`), esito integrale delle prove di discriminazione (`LAVORI/DISCRIMINAZIONE.md`),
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
caratteri in un ordine diverso da quello di lettura può dare un testo diverso da quello visibile). **Da D-058 (decisione del
committente) il programma non dichiara mai che una citazione è nel documento:** se il brano compare nel testo
letto lo presenta come riferimento da controllare sull'originale, se non compare avvisa. I limiti dell'estrazione
qui sopra producono quindi al più un avviso in più o in meno, non un'attestazione falsa.

## 4. Criteri di accettazione

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I12 (contratto dei dati v26) in
`docs/CONTRATTO_DATI.md` §2. Vanno verificati uno per uno **sul codice**, non sulla
documentazione. In aggiunta:

| # | Criterio | Come verificarlo |
|---|---|---|
| A1 | Ogni regola presentata come derivante dal DM 226/2022 corrisponde al testo del decreto (articolo e comma) | apri dal vivo il testo del DM 226 del 16/08/2022 e confronta `tutorprova/modello_nazionale.py` |
| A2 | Nessuna data annuale o dato di una scuola specifica inserito nel codice | ricerca testuale |
| A3 | Sicurezza locale: server solo su 127.0.0.1, protezione da richieste di altri siti (Host, Origin, intestazione), chiavi API mai su disco | leggere `server.py`, `avvio.py`, `ai/chiavi.py`, `config.py` |
| A4 | Ogni rifiuto all'utente ha un messaggio leggibile, mai un'azione muta | rotte, `dominio.py`, interfaccia |
| A5 | L'AI non crea mai dati senza approvazione esplicita una per una; le citazioni sono confrontate dal codice con il testo letto e mai presentate come verificate (D-058) | `ai/proposte.py`, `ai/coordinatore.py`, `ai/ponte.py` |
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

# Rimediazione del giro 27 di audit

Base congelata: commit `4905921` (codice di `4a6b7ca`). I test rossi sono stati eseguiti su `8fa039c`, che registra
soltanto il pacchetto del giro 27 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto).

Rilievi ricevuti: 4 (Critici 1, Alti 3). Accettati: 4. Scartati: 0. Rimandati: 0.

Decisioni del committente:
- Nessuna nuova decisione necessaria: sono correzioni tecniche (D-061).
- Resta da sottoporre al committente l'invariante sulle operazioni asincrone, riproposta dal revisore anche in questo
  giro.
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato. Il revisore ha confrontato tutti i 177 file del pacchetto.
- **E10:** tutti e quattro i rilievi sono riprodotti con test rossi sul codice di 4a6b7ca (`ROSSO_SU_8fa039c.txt`,
  worktree separato: 6 falliti). Due dei sei test sono miei: uno per G27-03 nella stessa vista, uno per la stessa forma
  nella checklist.
- **Responsabilità:** tutti e quattro sono difetti delle mie protezioni trasversali del giro 26 (D-060):
  - G27-01 e G27-04 vengono dalla chiave di deduplicazione;
  - G27-02 viene dal segnale di bozza, limitato ai moduli;
  - G27-03 viene dalle ricostruzioni dopo una scrittura, che non guardavano il contesto. Questa la D-060 non l'aveva
    toccata, e così il difetto è rimasto.
- **Indicazione strutturale accolta:** l'identità di una richiesta HTTP non è l'identità dell'operazione dell'utente.
  Un file conta per identità dell'oggetto. Le richieste senza contenuto non si accorpano. Una scrittura porta con sé
  il proprio contesto (vista, percorso, generazione, revisione, ambito) e alla risposta ridisegna solo se quel
  contesto vale ancora.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 8fa039c) | Prove di discriminazione |
|---|---|---|---|---|---|
| G27-01 | Critica | Corretto | Nella chiave di `api()` un file è identificato dall'oggetto scelto (`WeakMap` → `idFile`), non da nome, dimensione e data | `test_ui.py::test_g27_01_file_diversi_con_metadati_uguali_si_caricano_entrambi` | G27-01 |
| G27-02 | Alta | Corretto | Ogni `input`, `textarea` o `select` modificato nella vista entra nell'insieme `campiModificati`, anche fuori da un modulo. Esclusi i controlli `data-non-bozza` (filtri dello scadenzario, stato del compito). Il segnale tiene conto solo dei campi ancora presenti | `test_ui.py::test_g27_02_risposta_a_un_punto_resiste_alla_sincronizzazione` | G27-02 |
| G27-03 | Alta | Corretto | `contestoScrittura(ambito)` al clic, `aggiornaDopoScrittura(c)` alla risposta. Si ridisegna solo con stessa vista, nessuna battitura dopo il clic e nessun campo modificato fuori dall'ambito. Altrimenti si avvisa e il modulo salvato si svuota. Applicato a ogni scrittura che ridisegnava la vista: ore, giorni, documenti, punti, compiti, condivisione, assistente, chiavi | `test_ui.py::test_g27_03_scrittura_tardiva_non_cancella_la_bozza_in_un_altro_percorso`, `…_non_cancella_la_risposta_in_un_altro_punto` | G27-03, -punto, -svuota |
| G27-04 | Alta | Corretto | Nessuna richiesta senza contenuto viene accorpata (`corpo === undefined` → nessuna chiave) | `test_ui.py::test_g27_04_seconda_sincronizzazione_parte_davvero` | G27-04 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Checklist dei documenti:** salvare una voce (file, «non disponibile», «non pertinente») ridisegnava tutte le voci
   e cancellava il motivo che si stava scrivendo in un'altra. Ora si ridisegna solo la voce salvata. Test
   `test_g27_03_checklist_salva_una_voce_senza_cancellare_le_altre` (rosso su 8fa039c), prova G27-03-checklist.
   Vale anche al passo 5 della procedura guidata, che usa la stessa checklist.
2. **Stessa vista, due campi:** salvare un punto aperto cancellava la risposta in corso a un altro punto. Il revisore
   aveva riprodotto solo il caso fra due percorsi. Coperto con l'ambito della scrittura (test e prova
   G27-03-punto).
3. **Altre richieste senza contenuto** (conclusione dell'avvio, sincronizzazione manuale): coperte dalla stessa
   regola di G27-04.
4. **Proposte dell'assistente:** se ne mostra una alla volta, e approvarla sostituisce solo la propria scheda. Non
   ci sono altri campi da proteggere: nessuna modifica.

## Test esistenti modificati

- Nessuno.

## Prove di discriminazione ritirate o riposizionate

- **G26-03-segno** riposizionata: il segnale di bozza ora nasce dall'insieme dei campi modificati.
- **G27-03:** nel caso fra due percorsi le tre difese si sovrappongono (contesto, revisione, campi fuori
  dall'ambito). Si perturbano insieme, tornando alla ricostruzione incondizionata; la nota è nel JSON. La difesa dei
  campi fuori dall'ambito è sorvegliata da sola da G27-03-punto.
- **Controllo della revisione da solo** (l'utente scrive nello stesso modulo dopo il clic): nessuna prova dedicata.
  Dichiarato qui come non sorvegliato da solo.
- **Incidente durante l'esecuzione:** ho interrotto a metà una prima esecuzione completa delle prove, per aggiungere
  la correzione della checklist. L'interruzione ha lasciato `app.js` con la perturbazione della prova C13-ui. L'ho
  ripristinata: l'impronta è tornata identica a quella registrata, `14548a72…`. Poi ho rieseguito da capo suite e
  prove.
- Totale: 392 prove (385 + 7 nuove).

## Numeri

- Suite: 1164 test verdi su Linux (1158 + 6 in `tests/test_ui.py`).
- Prove di discriminazione: 392, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- **Nuovo:** quando una scrittura termina mentre ci sono campi in compilazione, la vista non mostra subito il dato
  salvato (lo dice il messaggio). Si vede dopo aver salvato il resto o riaprendo la sezione.
- **Nuovo:** due «Sincronizza ora» premuti di seguito inviano ora due richieste. La pubblicazione del file è già
  serializzata sul server (G6-01). La coda di sincronizzazione per percorso suggerita dal revisore non è stata
  introdotta.
- Invariato: il blocco del doppio invio vale solo mentre la prima richiesta è in corso.

## Non eseguito

- Test su macOS per questo commit: dipende dalla disponibilità dei runner della CI. L'esito è in
  `LAVORI/CI_EVIDENZE.md`.
- Collaudo di livello C (H22 compresa): da eseguire a cura del committente.


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
