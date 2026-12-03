# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 51 |
| Data di questa consegna | 2026-12-03 |
| Commit esaminato | `499b841` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 2135597 | `454e9236e78de368142c1a64e2b2cdaf4a3a3260dfce80de80213e6eecb4d55b` | artefatto principale: 265 file |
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
| 112 | `LAVORI/AUDIT/giro44/PROVE_PRIMA_ESECUZIONE.txt` | 480 | 72e6e8c8c988fd9d |
| 113 | `LAVORI/AUDIT/giro44/RIMEDIAZIONE.md` | 70 | 58d1534f7fc3ce3a |
| 114 | `LAVORI/AUDIT/giro44/RISPOSTA_CHATGPT_SINTESI.md` | 46 | 29339a379c82588a |
| 115 | `LAVORI/AUDIT/giro44/ROSSO_SU_d4d28a0.txt` | 115 | 222b31dfab193e2d |
| 116 | `LAVORI/AUDIT/giro45/RIMEDIAZIONE.md` | 58 | 0ba1a4777e2e2d9d |
| 117 | `LAVORI/AUDIT/giro45/RISPOSTA_CHATGPT_SINTESI.md` | 37 | c5fbfd4409281c50 |
| 118 | `LAVORI/AUDIT/giro45/ROSSO_SU_d59f942.txt` | 55 | f7764a0358553639 |
| 119 | `LAVORI/AUDIT/giro46/RIMEDIAZIONE.md` | 57 | 90017a733cbff16a |
| 120 | `LAVORI/AUDIT/giro46/RISPOSTA_CHATGPT_SINTESI.md` | 41 | 2e9c80bd4cfbd919 |
| 121 | `LAVORI/AUDIT/giro46/ROSSO_SU_bffa791.txt` | 123 | 77665e353de8ab37 |
| 122 | `LAVORI/AUDIT/giro47/RIMEDIAZIONE.md` | 101 | c9c603c2163cf5d7 |
| 123 | `LAVORI/AUDIT/giro47/RISPOSTA_CHATGPT_SINTESI.md` | 60 | 00c3bc83921aedcb |
| 124 | `LAVORI/AUDIT/giro47/ROSSO_SU_ecf037b.txt` | 43 | 8057417720eec6e5 |
| 125 | `LAVORI/AUDIT/giro48/RIMEDIAZIONE.md` | 92 | 1350f06b9744ee70 |
| 126 | `LAVORI/AUDIT/giro48/RISPOSTA_CHATGPT_SINTESI.md` | 61 | 554cbe0b847ae004 |
| 127 | `LAVORI/AUDIT/giro48/ROSSO_SU_118b5ab.txt` | 41 | 312b796900492290 |
| 128 | `LAVORI/AUDIT/giro49/RIMEDIAZIONE.md` | 82 | d20a3274c66c4c95 |
| 129 | `LAVORI/AUDIT/giro49/RISPOSTA_CHATGPT_SINTESI.md` | 58 | 137570095c6e0cd0 |
| 130 | `LAVORI/AUDIT/giro49/ROSSO_SU_8211b30.txt` | 40 | 8d7cdcba1c624ec6 |
| 131 | `LAVORI/AUDIT/giro5/RIMEDIAZIONE.md` | 68 | 5ff2ea018441b2b0 |
| 132 | `LAVORI/AUDIT/giro5/RISPOSTA_CHATGPT_SINTESI.md` | 51 | 4d78d568dccd5d26 |
| 133 | `LAVORI/AUDIT/giro50/RIMEDIAZIONE.md` | 107 | c3ff0757e86e56ad |
| 134 | `LAVORI/AUDIT/giro50/RISPOSTA_CHATGPT_SINTESI.md` | 62 | 7bd83cc77a7b19c1 |
| 135 | `LAVORI/AUDIT/giro50/ROSSO_SU_d129a1d.txt` | 47 | d37ec167a6433581 |
| 136 | `LAVORI/AUDIT/giro6/RIMEDIAZIONE.md` | 55 | bc88d9d9776fc376 |
| 137 | `LAVORI/AUDIT/giro6/RISPOSTA_CHATGPT_SINTESI.md` | 55 | dc30db1114802eaf |
| 138 | `LAVORI/AUDIT/giro7/RIMEDIAZIONE.md` | 51 | 0a157593a23c62b1 |
| 139 | `LAVORI/AUDIT/giro7/RISPOSTA_CHATGPT_SINTESI.md` | 47 | 70aed21e69c6e113 |
| 140 | `LAVORI/AUDIT/giro8/RIMEDIAZIONE.md` | 48 | d99c724cf0897531 |
| 141 | `LAVORI/AUDIT/giro8/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8c8d0b95ee521f95 |
| 142 | `LAVORI/AUDIT/giro9/RIMEDIAZIONE.md` | 69 | 5315132a26b6c00a |
| 143 | `LAVORI/AUDIT/giro9/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8f6cc4dadcb90607 |
| 144 | `LAVORI/AUDIT/giro9/ROSSO_SU_dec1457.txt` | 29 | f3bf345b99e33669 |
| 145 | `LAVORI/CI_EVIDENZE.md` | 24 | f9d195afa2f43eb9 |
| 146 | `LAVORI/D058/ROSSO_SU_01ea051.txt` | 72 | 2f79b25b56e55894 |
| 147 | `LAVORI/DISCRIMINAZIONE.md` | 568 | 56faad5f2be40be6 |
| 148 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 149 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 150 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 151 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 152 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 153 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 154 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 155 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 156 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 157 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 158 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 159 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 160 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 161 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 162 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 163 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 164 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 165 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 166 | `tutorprova/ai/chiavi.py` | 109 | 1ded30d0fc4777e3 |
| 167 | `tutorprova/ai/coordinatore.py` | 163 | 8b45ece7fd795122 |
| 168 | `tutorprova/ai/ponte.py` | 68 | 0c9d4937881d2100 |
| 169 | `tutorprova/ai/proposte.py` | 441 | 811126b4c62fa67d |
| 170 | `tutorprova/ai/servizi.py` | 344 | 20ecdf285cb27ba1 |
| 171 | `tutorprova/ai/subagenti.py` | 397 | 5c23923ec768e816 |
| 172 | `tutorprova/avvio.py` | 375 | 82e0d5a8a9f2c331 |
| 173 | `tutorprova/config.py` | 151 | bb0752df22cff14d |
| 174 | `tutorprova/db.py` | 335 | f6f31897b4995d94 |
| 175 | `tutorprova/documenti.py` | 655 | f35eea4ea28428b6 |
| 176 | `tutorprova/dominio.py` | 1559 | 1fc01454e7e6bc85 |
| 177 | `tutorprova/esporta.py` | 307 | 334056fe01803198 |
| 178 | `tutorprova/modello_nazionale.py` | 125 | 1178dca0501cd11d |
| 179 | `tutorprova/rotte.py` | 626 | 9862614402b626ac |
| 180 | `tutorprova/scambio.py` | 658 | bba9a2df411a59da |
| 181 | `tutorprova/server.py` | 57 | f49bb4d0a13cccf7 |
| 182 | `tutorprova/static/app.js` | 1533 | fc27c5e15937ebca |
| 183 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 184 | `tutorprova/static/stile.css` | 64 | c09e3ddc9ba5f21f |
| 185 | `tests/conftest.py` | 52 | 3fa8090ea869e20b |
| 186 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 187 | `tests/test_ai.py` | 910 | 9eda0904a8f855ce |
| 188 | `tests/test_api.py` | 711 | a580be19dad949fd |
| 189 | `tests/test_avvio.py` | 301 | 88aaab2ed1c270bb |
| 190 | `tests/test_d058.py` | 53 | 7eafe18345c93e11 |
| 191 | `tests/test_documenti.py` | 243 | 8e13aa4340c7e2b7 |
| 192 | `tests/test_dominio.py` | 347 | 9d2fc996e5b875ae |
| 193 | `tests/test_esporta.py` | 313 | fc037c49b5512cf7 |
| 194 | `tests/test_giro10.py` | 478 | 77ab6326e56c0cdc |
| 195 | `tests/test_giro11.py` | 287 | ff45e02706b9e56b |
| 196 | `tests/test_giro12.py` | 130 | 2287f37dfdbe850f |
| 197 | `tests/test_giro13.py` | 213 | 6938baa7141755da |
| 198 | `tests/test_giro14.py` | 253 | f202c443a0c2f096 |
| 199 | `tests/test_giro15.py` | 167 | dccac53a3268b0d9 |
| 200 | `tests/test_giro16.py` | 193 | 72669340a50cbb40 |
| 201 | `tests/test_giro17.py` | 258 | 723c71671d3ad540 |
| 202 | `tests/test_giro18.py` | 185 | cf257e974730471d |
| 203 | `tests/test_giro19.py` | 214 | 6cea29a71c7564bb |
| 204 | `tests/test_giro20.py` | 126 | 2c8d5c355c859b2d |
| 205 | `tests/test_giro21.py` | 205 | b514483448231453 |
| 206 | `tests/test_giro22.py` | 211 | 98dd5329bdc61553 |
| 207 | `tests/test_giro23.py` | 108 | 8b7469e494d99077 |
| 208 | `tests/test_giro24.py` | 49 | 0ab2b03543b49041 |
| 209 | `tests/test_giro25.py` | 115 | cdab775897b2f8ea |
| 210 | `tests/test_giro26.py` | 34 | 5474f61fc5f5d811 |
| 211 | `tests/test_giro28.py` | 17 | 8b5f7ce21bd47203 |
| 212 | `tests/test_giro29.py` | 24 | 6e09951a37b01ba8 |
| 213 | `tests/test_giro30.py` | 24 | e11cd03637fcaf7e |
| 214 | `tests/test_giro31.py` | 51 | c3a4173c15bba5f4 |
| 215 | `tests/test_giro4.py` | 446 | b38153b4f41af7da |
| 216 | `tests/test_giro40.py` | 40 | 1642a104a6c44b54 |
| 217 | `tests/test_giro41.py` | 65 | 9dcbc50170a36164 |
| 218 | `tests/test_giro42.py` | 73 | b312afcf5cc6cac9 |
| 219 | `tests/test_giro43.py` | 71 | 122873c898d83da0 |
| 220 | `tests/test_giro44.py` | 69 | c651ad4dd97cfab8 |
| 221 | `tests/test_giro45.py` | 31 | c5708505e03d0dd7 |
| 222 | `tests/test_giro46.py` | 78 | 2421c7b473f7a7d7 |
| 223 | `tests/test_giro47.py` | 174 | 1e9656e8a6cc5553 |
| 224 | `tests/test_giro48.py` | 178 | 385942db0cfa9688 |
| 225 | `tests/test_giro49.py` | 122 | 8643c1a9de786c82 |
| 226 | `tests/test_giro5.py` | 345 | 6baf6109f2b3e44f |
| 227 | `tests/test_giro50.py` | 151 | c3b9858e497a6993 |
| 228 | `tests/test_giro6.py` | 287 | 9bf798ad9cd330c7 |
| 229 | `tests/test_giro7.py` | 280 | 692da13a93817bce |
| 230 | `tests/test_giro8.py` | 240 | 39cc6de62adf2d87 |
| 231 | `tests/test_giro9.py` | 439 | 8e046d87f9ac8bce |
| 232 | `tests/test_modello.py` | 69 | f81484f7395a28ab |
| 233 | `tests/test_scambio.py` | 725 | baef82b664199158 |
| 234 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 235 | `tests/test_ui.py` | 2565 | 3cba89d9685c4c67 |
| 236 | `docs/COLLAUDO_LIVELLO_C.md` | 118 | 6b287ce131df7a0d |
| 237 | `docs/CONTRATTO_DATI.md` | 390 | 821fb59d566ff907 |
| 238 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | d742565a64bdecda |
| 239 | `docs/DECISIONI.md` | 97 | 2b95a9e2c448185b |
| 240 | `docs/GUIDA_UTENTE.md` | 204 | bec0eece3851dd44 |
| 241 | `docs/STATO.md` | 1113 | 07fa8488059080b9 |
| 242 | `docs/schermate/03_dati_percorso.jpg` | binario | f3dbc4b4630b09f4 |
| 243 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | e4594cb7c6e7ed5e |
| 244 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | e69c9889e6434888 |
| 245 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | 9305c96170a9f493 |
| 246 | `docs/schermate/09_assistente_proposta.jpg` | binario | fc0515136997b228 |
| 247 | `docs/schermate/10_avviso_privacy.jpg` | binario | 6b33fcb603d1dbbe |
| 248 | `docs/schermate/12_ore.jpg` | binario | a070c795e3479986 |
| 249 | `docs/schermate/13_giorni.jpg` | binario | 6920a9fbf3700f15 |
| 250 | `docs/schermate/16_condivisione.jpg` | binario | 6bc92748b34871a1 |
| 251 | `docs/schermate/18_impostazioni.jpg` | binario | 5c3c67a1fcf3d517 |
| 252 | `packaging/README_BUILD.md` | 48 | 5e9e08881b6690df |
| 253 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 254 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 255 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 256 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 257 | `strumenti/audit_contesto_modello.md` | 103 | cff6edf7469f080a |
| 258 | `strumenti/audit_prompt_modello.md` | 46 | f8c9e694d121cfbd |
| 259 | `strumenti/pacchetto_audit.py` | 122 | ca7f5313ac844ecd |
| 260 | `strumenti/prova_discriminazione.py` | 83 | 5119358cc5f001d0 |
| 261 | `strumenti/prove_discriminazione.json` | 4609 | f8414f95c03c9102 |
| 262 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 263 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 264 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 265 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 1413 tests collected in 0.66s); la CI GitHub è configurata per eseguirla su Ubuntu, Windows e macOS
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

# Rimediazione del giro 50 di audit

**Base congelata.** Commit `d129a1d`: contiene il codice di `eb6b083` più le evidenze CI. I test rossi sono stati
eseguiti su questo commit.
**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 3 Medi, nessun Critico, nessun Alto. Accettati 3, scartati 0, rimandati 0.

**Decisioni del committente**
- **D-086 (02/12/2026, ore 23:56).** Il ponte accetta la risposta in due sole forme:
  - solo il JSON;
  - un unico blocco ```json, con testo intorno senza parentesi { o [ (opzione C, fra tre).
- **Restano aperte, e sono sue:** Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (261 file su 261, SHA-256 esatto).
- **E10:** rilievi riprodotti con test rossi sul codice di `d129a1d` (`ROSSO_SU_d129a1d.txt`, worktree separato,
  esito per ogni test): 39 falliti per la ragione attesa.
  - I 6 verdi sono le forme ammesse da D-086, che il vecchio parser accettava già (5 casi), e il messaggio «nessun
    oggetto JSON».
  - Dopo quell'esecuzione sono cambiati due test. Il testo di `ACCENTI` contiene ora anche l'esempio del revisore
    («```a``` e ```b```»), e il test continua a fallire sul commit congelato per la stessa ragione. È stato aggiunto
    `test_g50_01_consenso_solo_booleano_anche_nella_rotta`, che sul commit congelato passa: la rotta faceva già quel
    controllo.
  - `test_g50_01_impostazioni_valide_invariate` falliva sul commit congelato perché la lettura non toglieva gli
    spazi ai bordi del nome del modello. Ora li toglie, con la stessa regola della scrittura.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su d129a1d) | Prove di discriminazione |
|---|---|---|---|---|---|
| D-086 | Decisione del committente | Applicata | `estrai_json` riscritto senza riconoscimento euristico della prosa. Si accettano due forme: (1) il testo intero è un oggetto JSON; (2) un unico blocco, preso dalla prima all'ultima ``` (dopo l'apertura serve l'a capo), con contenuto che è per intero un oggetto JSON e testo fuori senza { o [. Ogni altra forma si rifiuta con un messaggio che dice come copiare la risposta. Decodifica sempre rigorosa (`dominio.carica_json`). Il messaggio del ponte chiede di rispondere solo con l'oggetto JSON, in un solo blocco. Tolto il codice del vecchio parser (`_contenitori`, `_json_nel_testo`, `_sembra_json`, `_e_json_strutturato`) | `test_giro50.py::test_d086_prosa_senza_blocco_rifiutata` (7 forme); `…_ponte_nessuna_proposta` (7); `…_forme_ammesse` (5, protettivo); `…_il_messaggio_dice_perche` (4) | D-086-prosa, -prosa-ponte, -fuori, -una-riga; 19 prove dei giri 46–49 riposizionate sulla nuova regola |
| G50-01 | Media | Corretto | `config._valore_salvato`: ogni voce letta dal file si controlla con le regole della scrittura. Un valore non ammesso vale il predefinito, quindi l'assistente resta spento. Le voci non note si conservano | `…_modelli_non_validi` (6); `…_voci_non_valide_valgono_il_predefinito` (9); `…_consensi_solo_booleani_di_servizi_esistenti`; `…_impostazioni_valide_invariate` (protettivo) | G50-01, -attiva, -servizio, -modelli-tipo, -modelli-testo, -consensi, -ollama, -caratteri |
| G50-02 | Media | Corretto | Forma 1 di D-086: prima di cercare blocchi si decodifica il testo intero. Nel blocco si prende l'ultima ```, non la prima dopo l'apertura | `…_apici_nelle_stringhe_accettati` (3); `…_ponte_crea_la_proposta` | G50-02-forma1, G50-02-ultimo |
| G50-03 | Media | Corretto | Il nuovo testo è «Citazione NON riscontrata nel testo che il programma ha letto, nella posizione indicata: controllala sull'originale prima di approvare». Guida allineata | `test_ui.py::test_assistente_ponte_fino_all_approvazione` (asserzione aggiornata) | G50-03 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **G50-01.** Tutte le voci delle impostazioni lette dal programma subivano lo stesso difetto: `ai_attiva`,
   `ai_servizio`, `ai_privacy_ok`, `ollama_url` e `max_caratteri_documento`. Per esempio, un `"molti"` faceva fallire
   `int()` nel ponte e nel coordinatore. Ora sono tutte controllate.
2. **G50-03.** La stessa frase compariva nella guida, che è stata corretta.

## Test esistenti modificati (per D-086)

- **`test_ai.py::test_ponte_prepara`:** controlla la nuova frase finale del messaggio del ponte.
- **`test_ai.py::test_ponte_importa`:** tolta la forma con prosa senza blocco, ora rifiutata. Restano JSON puro,
  blocco solo, frase con blocco.
- **`test_giro46.py::test_g46_03_testo_con_graffe_chiuse_prima_del_json_resta_accettato`:** ora verifica il rifiuto
  e accetta la forma con blocco. Il nome resta per continuità.
- **`test_giro47.py`, `test_giro48.py`, `test_giro49.py`:**
  - tolti dai test protettivi i casi con prosa senza blocco (7 in tutto), che ora sono in `test_giro50.py` come
    rifiuti;
  - aggiornati i messaggi attesi di `test_g47_01_il_messaggio_dice_perche`;
  - in `test_g48_02_il_messaggio_dice_perche` l'annidamento è ora dentro la risposta intera.
- **Regressioni dei giri 46–49 (rifiuti):** invariate. Passano tutte con la nuova regola.

## Prove di discriminazione

- **Nuove:** 18 (D-086 ×4, G50-01 ×8, G50-02 ×2, G48-02-messaggio, G48-02-recinto, G48-02-intero, G50-03).
- **Riposizionate:** 21: le 19 dei giri 46–49 sul vecchio parser, più G3-08-consenso e G48-03.
  - **G3-08-consenso:** la lettura delle impostazioni ora scarta già i consensi non booleani, quindi la prova si fa
    sulla funzione della rotta isolata, con un test nuovo.
  - **G48-03:** la risposta «oggetto + annidamento» si rifiuta prima di arrivare all'annidamento, quindi la prova
    usa l'annidamento dentro il blocco.
  - L'esecuzione completa ha segnalato entrambe (545/547). Le due prove sono state poi rieseguite da sole.
  - **G47-01-elenco, G47-01-quadre:** controllo «non è un oggetto».
  - **G47-01-recinto-aperto, G47-01-piu-recinti:** provate sul messaggio, perché il contenuto si rifiuta comunque.
  - **G47-01-fuori-recinto:** controllo del testo fuori dal blocco.
  - **G46-03:** recupero dell'oggetto annidato.
  - **Le altre 13:** la stessa perturbazione, cioè la tolleranza della prosa reintrodotta, ciascuna sul proprio test
    di regressione.
- **Scartata:** G50-02-ultimo-due-blocchi. Con la chiusura cercata subito dopo l'apertura, il secondo blocco finisce
  nel testo esterno, che contiene { e si rifiuta comunque (difese sovrapposte). G50-02-ultimo resta.
- **Totale:** 547 prove (529 + 18). Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Numeri

- **Suite:** 1413 test verdi su Linux. Il conto: 1375, più 45 in `tests/test_giro50.py`, meno 7 casi protettivi tolti
  per D-086.
  - Prima delle prove era stata eseguita con 1412 test.
  - Dopo il test aggiunto per G3-08-consenso è stata rieseguita per intero: 1413 verdi.
- **Esecuzione delle prove:** a lotti, per i due riavvii dell'ambiente. Al secondo riavvio `app.js` era rimasto
  perturbato; è stato ripristinato dalla copia verificata. I dettagli sono in testa a `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- **Comodità ridotta (effetto voluto di D-086).**
  - Una risposta con testo intorno al JSON e senza blocco si rifiuta.
  - Si rifiuta anche un blocco con parentesi { o [ nel testo intorno, o un blocco su una sola riga.
  - Il messaggio dice come copiare la risposta.
- **Richiesta diretta.**
  - Si applica la stessa regola.
  - OpenAI, Gemini e Ollama sono configurati per rispondere solo in JSON.
  - Per Anthropic vale l'istruzione del messaggio di sistema: una risposta con testo intorno e senza blocco si
    rifiuterebbe con il messaggio.
- **Nessun avviso sulle impostazioni corrette in lettura.** Una voce non valida del file delle impostazioni vale il
  predefinito senza avviso all'utente. Il revisore suggerisce un avviso come soluzione definitiva: non è fatto.
- **C02:** manca ancora una tabella indipendente degli articoli (vedi giro 47).

## Non eseguito

- **Collaudo di livello C** (A2, H1–H34): da eseguire a cura del committente. Ora comprende anche il ponte con una
  risposta vera di ChatGPT o di Claude.
- **Test su macOS e Windows per questo commit:** dipendono dai runner della CI (`LAVORI/CI_EVIDENZE.md`).


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
