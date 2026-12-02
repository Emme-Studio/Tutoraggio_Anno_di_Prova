# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 44 |
| Data di questa consegna | 2026-12-02 |
| Commit esaminato | `b5b7192` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 2054941 | `3b3d9842ddab4f4a2649d3770fa4ea2994cd78dcd51e621f5da2eb089bc411f6` | artefatto principale: 236 file |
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
| 60 | `LAVORI/AUDIT/giro28/RIMEDIAZIONE.md` | 89 | 2b1da1ceeef324f7 |
| 61 | `LAVORI/AUDIT/giro28/RISPOSTA_CHATGPT_SINTESI.md` | 48 | 786501eafea53992 |
| 62 | `LAVORI/AUDIT/giro28/ROSSO_SU_3b7f5b0.txt` | 247 | 9dfdfe6bfc3fc944 |
| 63 | `LAVORI/AUDIT/giro29/RIMEDIAZIONE.md` | 72 | 863729746dade546 |
| 64 | `LAVORI/AUDIT/giro29/RISPOSTA_CHATGPT_SINTESI.md` | 47 | 5a73ef3ae0cac7e2 |
| 65 | `LAVORI/AUDIT/giro29/ROSSO_SU_8d911c3.txt` | 193 | e84f119af55cd48f |
| 66 | `LAVORI/AUDIT/giro3/RIMEDIAZIONE.md` | 60 | 5b8081e6a176d8a2 |
| 67 | `LAVORI/AUDIT/giro3/RISPOSTA_CHATGPT_SINTESI.md` | 51 | a90500e0fa43b87a |
| 68 | `LAVORI/AUDIT/giro30/RIMEDIAZIONE.md` | 80 | c98c4dccd484393d |
| 69 | `LAVORI/AUDIT/giro30/RISPOSTA_CHATGPT_SINTESI.md` | 42 | e03304a73395d6f3 |
| 70 | `LAVORI/AUDIT/giro30/ROSSO_SU_d2b4bce.txt` | 133 | 913b40af3817bc94 |
| 71 | `LAVORI/AUDIT/giro31/RIMEDIAZIONE.md` | 86 | 6c25f7ece1be9647 |
| 72 | `LAVORI/AUDIT/giro31/RISPOSTA_CHATGPT_SINTESI.md` | 43 | 2333e92a1e4df44d |
| 73 | `LAVORI/AUDIT/giro31/ROSSO_SU_e8038d2.txt` | 148 | 6c7bbd3760808862 |
| 74 | `LAVORI/AUDIT/giro32/RIMEDIAZIONE.md` | 89 | 52beb4696629a8f2 |
| 75 | `LAVORI/AUDIT/giro32/RISPOSTA_CHATGPT_SINTESI.md` | 38 | cfec981716244ece |
| 76 | `LAVORI/AUDIT/giro32/ROSSO_SU_7cf45a2.txt` | 104 | b9a3675d53153e5d |
| 77 | `LAVORI/AUDIT/giro33/RIMEDIAZIONE.md` | 71 | 0fab082d95cca02c |
| 78 | `LAVORI/AUDIT/giro33/RISPOSTA_CHATGPT_SINTESI.md` | 39 | 363153e9b6b187fe |
| 79 | `LAVORI/AUDIT/giro33/ROSSO_SU_4dacdbe.txt` | 114 | 31a2a2630923e138 |
| 80 | `LAVORI/AUDIT/giro34/RIMEDIAZIONE.md` | 70 | 437aa5f7903e7b1e |
| 81 | `LAVORI/AUDIT/giro34/RISPOSTA_CHATGPT_SINTESI.md` | 39 | 963c476d8dd5c7ea |
| 82 | `LAVORI/AUDIT/giro34/ROSSO_SU_2f5a3de.txt` | 105 | 1fe39349ef92e6da |
| 83 | `LAVORI/AUDIT/giro35/RIMEDIAZIONE.md` | 66 | 080bd48ffa8276bb |
| 84 | `LAVORI/AUDIT/giro35/RISPOSTA_CHATGPT_SINTESI.md` | 39 | dd3e7e0333a698f2 |
| 85 | `LAVORI/AUDIT/giro35/ROSSO_SU_e032207.txt` | 114 | be671ac3412297e7 |
| 86 | `LAVORI/AUDIT/giro36/RIMEDIAZIONE.md` | 69 | 2d93f24f88ca0446 |
| 87 | `LAVORI/AUDIT/giro36/RISPOSTA_CHATGPT_SINTESI.md` | 31 | 9e86d459c7d281eb |
| 88 | `LAVORI/AUDIT/giro36/ROSSO_SU_bff08fa.txt` | 690 | da62ff8114d5856f |
| 89 | `LAVORI/AUDIT/giro37/RIMEDIAZIONE.md` | 82 | 7e63bea698c7beec |
| 90 | `LAVORI/AUDIT/giro37/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 889e8aae4af77c9e |
| 91 | `LAVORI/AUDIT/giro37/ROSSO_SU_d982e61.txt` | 257 | d7886ec9a2c5fd56 |
| 92 | `LAVORI/AUDIT/giro38/RIMEDIAZIONE.md` | 87 | a27de3d5aa4b8dca |
| 93 | `LAVORI/AUDIT/giro38/RISPOSTA_CHATGPT_SINTESI.md` | 55 | ed5bf2862b48d3ff |
| 94 | `LAVORI/AUDIT/giro38/ROSSO_SU_efa51da.txt` | 240 | 62fad88a489520e7 |
| 95 | `LAVORI/AUDIT/giro39/RIMEDIAZIONE.md` | 72 | 394c5b1f4c4174f7 |
| 96 | `LAVORI/AUDIT/giro39/RISPOSTA_CHATGPT_SINTESI.md` | 48 | 365d45c023a73fc3 |
| 97 | `LAVORI/AUDIT/giro39/ROSSO_SU_86c7ebc.txt` | 80 | 37d03d132c8514c8 |
| 98 | `LAVORI/AUDIT/giro4/RIMEDIAZIONE.md` | 54 | 7cc8992c73cf08ea |
| 99 | `LAVORI/AUDIT/giro4/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8ae190b74ecaad5c |
| 100 | `LAVORI/AUDIT/giro40/RIMEDIAZIONE.md` | 66 | ae8b701097ff144b |
| 101 | `LAVORI/AUDIT/giro40/RISPOSTA_CHATGPT_SINTESI.md` | 49 | 1ee0368fc655783e |
| 102 | `LAVORI/AUDIT/giro40/ROSSO_SU_564ef98.txt` | 92 | 46dfba94a486a17e |
| 103 | `LAVORI/AUDIT/giro41/RIMEDIAZIONE.md` | 72 | fb61f574f3345852 |
| 104 | `LAVORI/AUDIT/giro41/RISPOSTA_CHATGPT_SINTESI.md` | 41 | 846a1d0c059578f9 |
| 105 | `LAVORI/AUDIT/giro41/ROSSO_SU_4006416.txt` | 296 | c956d03ca82b1d12 |
| 106 | `LAVORI/AUDIT/giro42/RIMEDIAZIONE.md` | 74 | 644345f4992a2e7d |
| 107 | `LAVORI/AUDIT/giro42/RISPOSTA_CHATGPT_SINTESI.md` | 46 | 17b7d4441280f093 |
| 108 | `LAVORI/AUDIT/giro42/ROSSO_SU_dfa3f49.txt` | 127 | 52506344a46bda60 |
| 109 | `LAVORI/AUDIT/giro43/RIMEDIAZIONE.md` | 76 | e13635d9f70e0ebf |
| 110 | `LAVORI/AUDIT/giro43/RISPOSTA_CHATGPT_SINTESI.md` | 42 | 34bf212d73e1d97e |
| 111 | `LAVORI/AUDIT/giro43/ROSSO_SU_9c28250.txt` | 168 | c5b9c399cccf06ee |
| 112 | `LAVORI/AUDIT/giro5/RIMEDIAZIONE.md` | 68 | 5ff2ea018441b2b0 |
| 113 | `LAVORI/AUDIT/giro5/RISPOSTA_CHATGPT_SINTESI.md` | 51 | 4d78d568dccd5d26 |
| 114 | `LAVORI/AUDIT/giro6/RIMEDIAZIONE.md` | 55 | bc88d9d9776fc376 |
| 115 | `LAVORI/AUDIT/giro6/RISPOSTA_CHATGPT_SINTESI.md` | 55 | dc30db1114802eaf |
| 116 | `LAVORI/AUDIT/giro7/RIMEDIAZIONE.md` | 51 | 0a157593a23c62b1 |
| 117 | `LAVORI/AUDIT/giro7/RISPOSTA_CHATGPT_SINTESI.md` | 47 | 70aed21e69c6e113 |
| 118 | `LAVORI/AUDIT/giro8/RIMEDIAZIONE.md` | 48 | d99c724cf0897531 |
| 119 | `LAVORI/AUDIT/giro8/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8c8d0b95ee521f95 |
| 120 | `LAVORI/AUDIT/giro9/RIMEDIAZIONE.md` | 69 | 5315132a26b6c00a |
| 121 | `LAVORI/AUDIT/giro9/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8f6cc4dadcb90607 |
| 122 | `LAVORI/AUDIT/giro9/ROSSO_SU_dec1457.txt` | 29 | f3bf345b99e33669 |
| 123 | `LAVORI/CI_EVIDENZE.md` | 24 | f1b122c3fef9533c |
| 124 | `LAVORI/D058/ROSSO_SU_01ea051.txt` | 72 | 2f79b25b56e55894 |
| 125 | `LAVORI/DISCRIMINAZIONE.md` | 479 | 8a7a1a44f91b8061 |
| 126 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 127 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 128 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 129 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 130 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 131 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 132 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 133 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 134 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 135 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 136 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 137 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 138 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 139 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 140 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 141 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 142 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 143 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 144 | `tutorprova/ai/chiavi.py` | 109 | 1ded30d0fc4777e3 |
| 145 | `tutorprova/ai/coordinatore.py` | 163 | 8b45ece7fd795122 |
| 146 | `tutorprova/ai/ponte.py` | 67 | bce8d89c47218d50 |
| 147 | `tutorprova/ai/proposte.py` | 441 | 811126b4c62fa67d |
| 148 | `tutorprova/ai/servizi.py` | 299 | 05284cf4ed4be713 |
| 149 | `tutorprova/ai/subagenti.py` | 356 | c442c55dc6c75a79 |
| 150 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 151 | `tutorprova/config.py` | 115 | 6ea6fd56f70967a7 |
| 152 | `tutorprova/db.py` | 335 | f6f31897b4995d94 |
| 153 | `tutorprova/documenti.py` | 655 | f35eea4ea28428b6 |
| 154 | `tutorprova/dominio.py` | 1473 | f2fa2677fb6b850e |
| 155 | `tutorprova/esporta.py` | 304 | bd0c043bf22b99cf |
| 156 | `tutorprova/modello_nazionale.py` | 125 | 1178dca0501cd11d |
| 157 | `tutorprova/rotte.py` | 617 | e4dc679bf4efd0ac |
| 158 | `tutorprova/scambio.py` | 658 | 57e98698d3774033 |
| 159 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 160 | `tutorprova/static/app.js` | 1514 | 60cc18f647ac894f |
| 161 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 162 | `tutorprova/static/stile.css` | 64 | c09e3ddc9ba5f21f |
| 163 | `tests/conftest.py` | 52 | 3fa8090ea869e20b |
| 164 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 165 | `tests/test_ai.py` | 907 | f29382d0ffd56f90 |
| 166 | `tests/test_api.py` | 711 | a580be19dad949fd |
| 167 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 168 | `tests/test_d058.py` | 53 | 7eafe18345c93e11 |
| 169 | `tests/test_documenti.py` | 243 | 8e13aa4340c7e2b7 |
| 170 | `tests/test_dominio.py` | 347 | 9d2fc996e5b875ae |
| 171 | `tests/test_esporta.py` | 313 | fc037c49b5512cf7 |
| 172 | `tests/test_giro10.py` | 476 | 8ab88068022ac42f |
| 173 | `tests/test_giro11.py` | 287 | ff45e02706b9e56b |
| 174 | `tests/test_giro12.py` | 130 | 2287f37dfdbe850f |
| 175 | `tests/test_giro13.py` | 213 | 6938baa7141755da |
| 176 | `tests/test_giro14.py` | 253 | f202c443a0c2f096 |
| 177 | `tests/test_giro15.py` | 167 | dccac53a3268b0d9 |
| 178 | `tests/test_giro16.py` | 193 | 72669340a50cbb40 |
| 179 | `tests/test_giro17.py` | 258 | 723c71671d3ad540 |
| 180 | `tests/test_giro18.py` | 185 | cf257e974730471d |
| 181 | `tests/test_giro19.py` | 214 | 6cea29a71c7564bb |
| 182 | `tests/test_giro20.py` | 126 | 2c8d5c355c859b2d |
| 183 | `tests/test_giro21.py` | 205 | b514483448231453 |
| 184 | `tests/test_giro22.py` | 211 | 98dd5329bdc61553 |
| 185 | `tests/test_giro23.py` | 108 | 8b7469e494d99077 |
| 186 | `tests/test_giro24.py` | 49 | 0ab2b03543b49041 |
| 187 | `tests/test_giro25.py` | 115 | cdab775897b2f8ea |
| 188 | `tests/test_giro26.py` | 34 | 5474f61fc5f5d811 |
| 189 | `tests/test_giro28.py` | 17 | 8b5f7ce21bd47203 |
| 190 | `tests/test_giro29.py` | 24 | 6e09951a37b01ba8 |
| 191 | `tests/test_giro30.py` | 24 | e11cd03637fcaf7e |
| 192 | `tests/test_giro31.py` | 51 | c3a4173c15bba5f4 |
| 193 | `tests/test_giro4.py` | 446 | b38153b4f41af7da |
| 194 | `tests/test_giro40.py` | 40 | 1642a104a6c44b54 |
| 195 | `tests/test_giro41.py` | 65 | 9dcbc50170a36164 |
| 196 | `tests/test_giro42.py` | 73 | b312afcf5cc6cac9 |
| 197 | `tests/test_giro43.py` | 71 | 122873c898d83da0 |
| 198 | `tests/test_giro5.py` | 345 | 6baf6109f2b3e44f |
| 199 | `tests/test_giro6.py` | 286 | 8768851c8572f115 |
| 200 | `tests/test_giro7.py` | 280 | 692da13a93817bce |
| 201 | `tests/test_giro8.py` | 240 | cbb51ea133b29f76 |
| 202 | `tests/test_giro9.py` | 439 | 8e046d87f9ac8bce |
| 203 | `tests/test_modello.py` | 69 | f81484f7395a28ab |
| 204 | `tests/test_scambio.py` | 725 | baef82b664199158 |
| 205 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 206 | `tests/test_ui.py` | 2422 | b7b0aebd2dc82ebe |
| 207 | `docs/COLLAUDO_LIVELLO_C.md` | 118 | 6b287ce131df7a0d |
| 208 | `docs/CONTRATTO_DATI.md` | 390 | 821fb59d566ff907 |
| 209 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | d742565a64bdecda |
| 210 | `docs/DECISIONI.md` | 89 | b2001e21b98df3ab |
| 211 | `docs/GUIDA_UTENTE.md` | 201 | 15e11ccb5fad2544 |
| 212 | `docs/STATO.md` | 982 | 406eb534a3fd2ea4 |
| 213 | `docs/schermate/03_dati_percorso.jpg` | binario | f3dbc4b4630b09f4 |
| 214 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | e4594cb7c6e7ed5e |
| 215 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | e69c9889e6434888 |
| 216 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | 9305c96170a9f493 |
| 217 | `docs/schermate/09_assistente_proposta.jpg` | binario | fc0515136997b228 |
| 218 | `docs/schermate/10_avviso_privacy.jpg` | binario | 6b33fcb603d1dbbe |
| 219 | `docs/schermate/12_ore.jpg` | binario | a070c795e3479986 |
| 220 | `docs/schermate/13_giorni.jpg` | binario | 6920a9fbf3700f15 |
| 221 | `docs/schermate/16_condivisione.jpg` | binario | 6bc92748b34871a1 |
| 222 | `docs/schermate/18_impostazioni.jpg` | binario | 5c3c67a1fcf3d517 |
| 223 | `packaging/README_BUILD.md` | 48 | 5e9e08881b6690df |
| 224 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 225 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 226 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 227 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 228 | `strumenti/audit_contesto_modello.md` | 103 | cff6edf7469f080a |
| 229 | `strumenti/audit_prompt_modello.md` | 46 | f8c9e694d121cfbd |
| 230 | `strumenti/pacchetto_audit.py` | 122 | ca7f5313ac844ecd |
| 231 | `strumenti/prova_discriminazione.py` | 78 | a0b89baa5e008a13 |
| 232 | `strumenti/prove_discriminazione.json` | 3955 | 547baf0b18baf4cd |
| 233 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 234 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 235 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 236 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 1232 tests collected in 0.64s); la CI GitHub è configurata per eseguirla su Ubuntu, Windows e macOS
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

I criteri C01–C35 sono in `docs/CRITERI_ACCETTAZIONE.md` e le invarianti I1–I13 (contratto dei dati v27) in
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

# Rimediazione del giro 43 di audit

Base congelata: commit `6d2b307` (codice di `c014e77`). I test rossi sono stati eseguiti su `9c28250`, che registra
soltanto il pacchetto del giro 43 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto).

Rilievi ricevuti: 3 (Medio 2, Basso oggettivo 1). Accettati: 3. Scartati: 0. Rimandati: 0.

Decisioni del committente (02/12/2026, in chat):
- **D-077: invariante I13 aggiunta al contratto dei dati (opzione 1),** senza la precondizione di revisione nel
  server (opzione 2).
- **D-078: una nuova attività oraria con data fuori dall'anno scolastico del percorso si rifiuta all'inserimento**
  (opzione B, quella raccomandata). Le attività fuori anno che arrivano dallo scambio, dal ripristino o da un cambio
  d'anno restano accettate, escluse dalle soglie e segnalate (D-075).
- Contratto dei dati: **v27**. I modelli del prompt e del contesto d'audit sono aggiornati a «I1–I13, contratto
  v27». Il prompt del giro 44 differisce quindi dai precedenti anche in questo, non solo nel numero del giro.
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E10:** i tre rilievi e la nuova regola D-078 sono riprodotti con test rossi sul codice di c014e77
  (`ROSSO_SU_9c28250.txt`, worktree separato: 8 falliti, per la ragione attesa).

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 9c28250) | Prove di discriminazione |
|---|---|---|---|---|---|
| G43-01 | Media | Corretto | `packaging/README_BUILD.md` non ripete la procedura: rimanda alla guida §1, che è l'unica descrizione completa. Dice che da Sequoia il clic destro non basta, e non suggerisce né `xattr` né la disattivazione di Gatekeeper | `test_giro43.py::test_g43_01_packaging_senza_la_procedura_mac_superata` | G43-01 |
| G43-02 | Media | Corretto, per la classe | `_ore_mostrate` lascia invariata una quantità positiva sotto il centesimo, quindi il contatore e l'Excel la ricevono positiva. `fmt` nell'interfaccia e `_fmt_ore` in Python scrivono «meno di 0,01» con la stessa soglia (< 0,01) | `…_ore_minime_restano_positive` (contatore, totale, Excel); `test_ui.py::test_g43_02_contatore_mostra_ore_minime` | G43-02, G43-02-interfaccia; G42-02 e G42-02-interfaccia riposizionate |
| G43-03 | Bassa | Corretto | `_intero`: un `ValueError`/`OverflowError` della conversione diventa il rifiuto di dominio con il suo messaggio | `…_intero_di_migliaia_di_cifre_rifiutato`, `…_anche_via_http` (400, non 500) | G43-03 |
| D-078 | Decisione | Applicata | `aggiungi_attivita` rifiuta una data fuori dall'anno scolastico del percorso, con il motivo. Scambio, ripristino e cambio d'anno invariati (D-075) | `…_d078_nuova_attivita_fuori_anno_rifiutata` (31/8 e 1/9 di confine, anno precedente) | D-078 |
| D-077 | Decisione | Applicata | Contratto v27: invariante I13 con i mezzi dell'interfaccia che la realizzano (D-061…D-076) | (le regressioni dei giri 27–39) | (le prove dei giri 27–39) |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Altre istruzioni del Mac:** ho cercato «clic destro», «Ctrl+clic», «tasto destro» e «xattr» in tutti i `.md` e
   `.py` fuori dallo storico dell'audit.
   - Restano la guida §1, che lo dice come metodo superato, e la guida §2, dove il tasto destro serve per copiare il
     percorso di una cartella e non c'entra.
2. **Altre conversioni intere di testi forniti dall'utente:** passano tutte da `_intero` o da `_numero`, che già
   intercettava `OverflowError` (G12-02). Le altre `int(...)` lavorano su valori già validati (anno, mese) o sul file
   delle impostazioni del programma.
3. **Altri arrotondamenti che azzerano:** quello delle ore era l'unico in `_ore_mostrate`. I giorni sono interi.

## Test esistenti modificati

Per D-078 (nuova regola), i test che creavano attività fuori anno con l'inserimento ordinario ora le creano come
arriverebbero dallo scambio o dal ripristino, con l'aiuto `conftest.attivita_ricevuta`:

- `test_giro41.py`: i casi fuori anno e il test dell'Excel;
- `test_giro42.py`: i test G42-02 e G42-03;
- `test_ui.py::test_g41_01_…`: l'attività è creata nell'anno, poi il percorso cambia anno scolastico.

Le asserzioni non cambiano.

## Prove di discriminazione

- Nuove (5): G43-01, G43-02, G43-02-interfaccia, G43-03, D-078.
- Riposizionate: G42-02, G42-02-interfaccia.
- Totale: 470 prove (465 + 5 nuove).

## Numeri

- Suite: 1232 test verdi su Linux (1224 + 7 in `tests/test_giro43.py` + 1 in `tests/test_ui.py`).
- Prove di discriminazione: 470, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- I13 non ha un test unico: la realizzano le regressioni dei giri 27–39, ciascuna sulla sua operazione.
- D-078: l'interfaccia mostra il rifiuto come errore del modulo (regola generale dei rifiuti). Non c'è un test
  dell'interfaccia dedicato: il rifiuto è provato nel dominio.

## Non eseguito

- Test su macOS e Windows per questo commit: dipende dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- Collaudo di livello C (A2, H22–H34): da eseguire a cura del committente.


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
