# FILE DI CONTESTO — AUDIT AVVERSARIALE ESTERNO

## 1. Identità del progetto

| Campo | Valore |
|---|---|
| Nome progetto | "Tutor & Prova" (nome provvisorio) — programma locale per organizzare l'anno di formazione e prova dei docenti (DM 226/2022), per tutor e neoassunto |
| Tipo di artefatto | codice Python (Flask + SQLite + interfaccia HTML/JS), test, documentazione di progetto, workflow CI |
| Giro di audit | 69 |
| Data di questa consegna | 2026-12-04 |
| Commit esaminato | `7d79d8c` (ramo `sviluppo`) |
| Piattaforma di audit | ChatGPT (unica, per decisione del committente) |

## 2. Inventario degli artefatti allegati (coincide esattamente con ciò che viene inviato)

| File | Byte | SHA-256 | Ruolo |
|---|---|---|---|
| `codice.zip` | 2320779 | `266a31e865cbec4807076c76711c93cda4655f1578340eabae7cc0ce3829a9b5` | artefatto principale: 335 file |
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
| 136 | `LAVORI/AUDIT/giro51/RIMEDIAZIONE.md` | 79 | 9b845c3448b1b5e2 |
| 137 | `LAVORI/AUDIT/giro51/RISPOSTA_CHATGPT_SINTESI.md` | 49 | 743088047f060863 |
| 138 | `LAVORI/AUDIT/giro51/ROSSO_SU_499b841.txt` | 19 | dd7a324dd794fd8d |
| 139 | `LAVORI/AUDIT/giro52/RIMEDIAZIONE.md` | 88 | ae9ecece9e6a88a3 |
| 140 | `LAVORI/AUDIT/giro52/RISPOSTA_CHATGPT_SINTESI.md` | 57 | 7caf1ebdc04cc846 |
| 141 | `LAVORI/AUDIT/giro52/ROSSO_SU_f9c53f7.txt` | 24 | 2c29132c4acee3a2 |
| 142 | `LAVORI/AUDIT/giro53/RIMEDIAZIONE.md` | 90 | 6d173a87bfb5af80 |
| 143 | `LAVORI/AUDIT/giro53/RISPOSTA_CHATGPT.md` | 2392 | b1df4885bcac935c |
| 144 | `LAVORI/AUDIT/giro53/RISPOSTA_CHATGPT_SINTESI.md` | 53 | 3deeb72699484133 |
| 145 | `LAVORI/AUDIT/giro53/ROSSO_SU_91e77d8.txt` | 553 | 5c6d1d41d9b32fcc |
| 146 | `LAVORI/AUDIT/giro54/RIMEDIAZIONE.md` | 58 | a84fc70d56b5f421 |
| 147 | `LAVORI/AUDIT/giro54/RISPOSTA_CHATGPT_SINTESI.md` | 54 | 380475bfc7c49d35 |
| 148 | `LAVORI/AUDIT/giro54/ROSSO_SU_20d9a10.txt` | 192 | 9b2d4d254648c124 |
| 149 | `LAVORI/AUDIT/giro55/RIMEDIAZIONE.md` | 69 | 0a033cd0d941beb7 |
| 150 | `LAVORI/AUDIT/giro55/RISPOSTA_CHATGPT_SINTESI.md` | 53 | 03caf4a7d153ed40 |
| 151 | `LAVORI/AUDIT/giro55/ROSSO_SU_68456c6.txt` | 151 | c3e0cb01bbc48211 |
| 152 | `LAVORI/AUDIT/giro56/RIMEDIAZIONE.md` | 60 | 0c11de051dcc3767 |
| 153 | `LAVORI/AUDIT/giro56/RISPOSTA_CHATGPT_SINTESI.md` | 43 | b91b523026a9ffba |
| 154 | `LAVORI/AUDIT/giro56/ROSSO_SU_bdca96c.txt` | 75 | d26c920da544a437 |
| 155 | `LAVORI/AUDIT/giro57/RIMEDIAZIONE.md` | 72 | bf91e935ed256a3d |
| 156 | `LAVORI/AUDIT/giro57/RISPOSTA_CHATGPT_SINTESI.md` | 48 | 70b274c04e453b69 |
| 157 | `LAVORI/AUDIT/giro57/ROSSO_SU_39cab23.txt` | 136 | f677885519807453 |
| 158 | `LAVORI/AUDIT/giro58/RIMEDIAZIONE.md` | 59 | 743e31fa8218bb0b |
| 159 | `LAVORI/AUDIT/giro58/RISPOSTA_CHATGPT_SINTESI.md` | 28 | 507d374dee6b3e06 |
| 160 | `LAVORI/AUDIT/giro58/ROSSO_SU_0cf3767.txt` | 355 | a3bfcbbd4bb0fabb |
| 161 | `LAVORI/AUDIT/giro59/RIMEDIAZIONE.md` | 70 | 4d1e067e5b6d35f5 |
| 162 | `LAVORI/AUDIT/giro59/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 2d91a60d3eab5cd0 |
| 163 | `LAVORI/AUDIT/giro59/ROSSO_SU_b63f72d.txt` | 93 | 1c2276b48fa0ea5f |
| 164 | `LAVORI/AUDIT/giro6/RIMEDIAZIONE.md` | 55 | bc88d9d9776fc376 |
| 165 | `LAVORI/AUDIT/giro6/RISPOSTA_CHATGPT_SINTESI.md` | 55 | dc30db1114802eaf |
| 166 | `LAVORI/AUDIT/giro60/RIMEDIAZIONE.md` | 68 | 8ef41d7dfce33504 |
| 167 | `LAVORI/AUDIT/giro60/RISPOSTA_CHATGPT_SINTESI.md` | 38 | 69ed299f612483e9 |
| 168 | `LAVORI/AUDIT/giro60/ROSSO_SU_5b5f478.txt` | 274 | 1994e52915349375 |
| 169 | `LAVORI/AUDIT/giro61/RIMEDIAZIONE.md` | 69 | d4fa3e92990a7c6f |
| 170 | `LAVORI/AUDIT/giro61/RISPOSTA_CHATGPT_SINTESI.md` | 33 | 04ee7257787bfdf4 |
| 171 | `LAVORI/AUDIT/giro61/ROSSO_SU_351b5af.txt` | 343 | e34214f5816a9f18 |
| 172 | `LAVORI/AUDIT/giro62/RIMEDIAZIONE.md` | 59 | 285ccaa561e55cd7 |
| 173 | `LAVORI/AUDIT/giro62/RISPOSTA_CHATGPT_SINTESI.md` | 25 | 9d0494c95b657bcd |
| 174 | `LAVORI/AUDIT/giro62/ROSSO_SU_2728a7a.txt` | 153 | c17345243804b6d7 |
| 175 | `LAVORI/AUDIT/giro63/RIMEDIAZIONE.md` | 51 | 3a06d50c8f5fa7ba |
| 176 | `LAVORI/AUDIT/giro63/RISPOSTA_CHATGPT_SINTESI.md` | 21 | e05192e402ddeb5e |
| 177 | `LAVORI/AUDIT/giro63/ROSSO_SU_369d47b.txt` | 159 | 25a2c89368bab567 |
| 178 | `LAVORI/AUDIT/giro64/RIMEDIAZIONE.md` | 52 | df4a58947bcb553b |
| 179 | `LAVORI/AUDIT/giro64/RISPOSTA_CHATGPT_SINTESI.md` | 18 | 67b4c9d5e1957fa7 |
| 180 | `LAVORI/AUDIT/giro64/ROSSO_SU_87697b7.txt` | 98 | c9a584db9ecc3358 |
| 181 | `LAVORI/AUDIT/giro65/RIMEDIAZIONE.md` | 48 | cb6e599be950215d |
| 182 | `LAVORI/AUDIT/giro65/RISPOSTA_CHATGPT_SINTESI.md` | 19 | 817b2499b1338709 |
| 183 | `LAVORI/AUDIT/giro65/ROSSO_SU_d6e1314.txt` | 62 | ebb6670a59956e3d |
| 184 | `LAVORI/AUDIT/giro66/RIMEDIAZIONE.md` | 49 | 7b708b15ce191383 |
| 185 | `LAVORI/AUDIT/giro66/RISPOSTA_CHATGPT_SINTESI.md` | 19 | 35e53269f6227a08 |
| 186 | `LAVORI/AUDIT/giro66/ROSSO_SU_1aabaf8.txt` | 59 | a48b99ac8d0b68a5 |
| 187 | `LAVORI/AUDIT/giro67/RIMEDIAZIONE.md` | 52 | 3811956e6d42efd8 |
| 188 | `LAVORI/AUDIT/giro67/RISPOSTA_CHATGPT_SINTESI.md` | 14 | 6eacc8da8d9967d7 |
| 189 | `LAVORI/AUDIT/giro67/ROSSO_SU_b98abfa.txt` | 51 | af8472d6c4e14937 |
| 190 | `LAVORI/AUDIT/giro68/RIMEDIAZIONE.md` | 69 | 0fb8c39e01feaa93 |
| 191 | `LAVORI/AUDIT/giro68/RISPOSTA_CHATGPT_SINTESI.md` | 17 | cf997bdb84781a60 |
| 192 | `LAVORI/AUDIT/giro68/ROSSO_SU_713d0b5.txt` | 210 | d1ef952614656bc3 |
| 193 | `LAVORI/AUDIT/giro7/RIMEDIAZIONE.md` | 51 | 0a157593a23c62b1 |
| 194 | `LAVORI/AUDIT/giro7/RISPOSTA_CHATGPT_SINTESI.md` | 47 | 70aed21e69c6e113 |
| 195 | `LAVORI/AUDIT/giro8/RIMEDIAZIONE.md` | 48 | d99c724cf0897531 |
| 196 | `LAVORI/AUDIT/giro8/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8c8d0b95ee521f95 |
| 197 | `LAVORI/AUDIT/giro9/RIMEDIAZIONE.md` | 69 | 5315132a26b6c00a |
| 198 | `LAVORI/AUDIT/giro9/RISPOSTA_CHATGPT_SINTESI.md` | 44 | 8f6cc4dadcb90607 |
| 199 | `LAVORI/AUDIT/giro9/ROSSO_SU_dec1457.txt` | 29 | f3bf345b99e33669 |
| 200 | `LAVORI/CI_EVIDENZE.md` | 29 | 22e9d487bb5d3532 |
| 201 | `LAVORI/D058/ROSSO_SU_01ea051.txt` | 72 | 2f79b25b56e55894 |
| 202 | `LAVORI/DISCRIMINAZIONE.md` | 666 | 79dc2d644832fe05 |
| 203 | `LAVORI/REGOLE_COMUNI.md` | 45 | ceced1c3b2cdac6f |
| 204 | `LAVORI/W1A_documenti_esporta/ESITO.md` | 39 | d972a4a25696fa24 |
| 205 | `LAVORI/W1A_documenti_esporta/INCARICO.md` | 46 | cbc2219b0b5c7a04 |
| 206 | `LAVORI/W1B_scambio/BLOCCHI.md` | 10 | de84813b2b979a9d |
| 207 | `LAVORI/W1B_scambio/ESITO.md` | 40 | c88388d0af896fcc |
| 208 | `LAVORI/W1B_scambio/INCARICO.md` | 51 | 9793793fe1c9b36b |
| 209 | `LAVORI/W1C_ai/BLOCCHI.md` | 21 | 0175697d1d1d7cad |
| 210 | `LAVORI/W1C_ai/ESITO.md` | 102 | 245d98b99e9240f8 |
| 211 | `LAVORI/W1C_ai/INCARICO.md` | 121 | 3a06036ceea23166 |
| 212 | `LAVORI/W1D_avvio_pacchetti/ESITO.md` | 103 | ddfeab7f1db2981a |
| 213 | `LAVORI/W1D_avvio_pacchetti/INCARICO.md` | 79 | 765948abd42ea5b7 |
| 214 | `LAVORI/W2_rotte_interfaccia/BLOCCHI.md` | 17 | 3836e44508358b70 |
| 215 | `LAVORI/W2_rotte_interfaccia/ESITO.md` | 43 | dce4a6426adb94f7 |
| 216 | `LAVORI/W2_rotte_interfaccia/INCARICO.md` | 105 | 330c4481f505de67 |
| 217 | `LAVORI/W2_rotte_interfaccia/prove.json` | 55 | 710337dd59f103b5 |
| 218 | `tutorprova/__init__.py` | 10 | 5c70b3c4f0582a2b |
| 219 | `tutorprova/__main__.py` | 7 | 21939cbe43d976a7 |
| 220 | `tutorprova/ai/__init__.py` | 7 | 0138e60bcfd853db |
| 221 | `tutorprova/ai/chiavi.py` | 328 | 37bb5c3cb8aed4de |
| 222 | `tutorprova/ai/coordinatore.py` | 162 | b541667c1c1e704b |
| 223 | `tutorprova/ai/ponte.py` | 68 | 0c9d4937881d2100 |
| 224 | `tutorprova/ai/proposte.py` | 448 | 51c44fe217ed30ab |
| 225 | `tutorprova/ai/servizi.py` | 374 | f95fdfa529495fae |
| 226 | `tutorprova/ai/subagenti.py` | 409 | dc0a7f474c99bd18 |
| 227 | `tutorprova/avvio.py` | 447 | 07a9b617db88e64b |
| 228 | `tutorprova/config.py` | 162 | 5d93eec125689b2b |
| 229 | `tutorprova/db.py` | 430 | f174862e9725310c |
| 230 | `tutorprova/documenti.py` | 655 | f35eea4ea28428b6 |
| 231 | `tutorprova/dominio.py` | 1565 | 7452f1e526e03b5f |
| 232 | `tutorprova/esporta.py` | 307 | ffecb09295bfc800 |
| 233 | `tutorprova/modello_nazionale.py` | 125 | 1178dca0501cd11d |
| 234 | `tutorprova/rotte.py` | 636 | 8487ae82a15128f3 |
| 235 | `tutorprova/scambio.py` | 664 | bdc1ff4ef02af8d3 |
| 236 | `tutorprova/server.py` | 62 | 809c3c0b814e0b3f |
| 237 | `tutorprova/static/app.js` | 1567 | 6cd1a650bdff0cd3 |
| 238 | `tutorprova/static/index.html` | 18 | 4c4966dad984a110 |
| 239 | `tutorprova/static/stile.css` | 64 | c09e3ddc9ba5f21f |
| 240 | `tests/conftest.py` | 85 | bfe2888e3aa12171 |
| 241 | `tests/dati/schema_v1.sql` | 134 | 2e54f66beee3c473 |
| 242 | `tests/test_ai.py` | 913 | 0b60138c943de515 |
| 243 | `tests/test_api.py` | 711 | a580be19dad949fd |
| 244 | `tests/test_avvio.py` | 303 | 842768933b78a4fa |
| 245 | `tests/test_d058.py` | 53 | 7eafe18345c93e11 |
| 246 | `tests/test_documenti.py` | 243 | 8e13aa4340c7e2b7 |
| 247 | `tests/test_dominio.py` | 347 | 9d2fc996e5b875ae |
| 248 | `tests/test_esporta.py` | 313 | fc037c49b5512cf7 |
| 249 | `tests/test_giro10.py` | 478 | 77ab6326e56c0cdc |
| 250 | `tests/test_giro11.py` | 287 | ff45e02706b9e56b |
| 251 | `tests/test_giro12.py` | 130 | 2287f37dfdbe850f |
| 252 | `tests/test_giro13.py` | 213 | 6938baa7141755da |
| 253 | `tests/test_giro14.py` | 253 | f202c443a0c2f096 |
| 254 | `tests/test_giro15.py` | 167 | dccac53a3268b0d9 |
| 255 | `tests/test_giro16.py` | 193 | 72669340a50cbb40 |
| 256 | `tests/test_giro17.py` | 258 | 723c71671d3ad540 |
| 257 | `tests/test_giro18.py` | 185 | cf257e974730471d |
| 258 | `tests/test_giro19.py` | 214 | 6cea29a71c7564bb |
| 259 | `tests/test_giro20.py` | 126 | 2c8d5c355c859b2d |
| 260 | `tests/test_giro21.py` | 205 | b514483448231453 |
| 261 | `tests/test_giro22.py` | 211 | 98dd5329bdc61553 |
| 262 | `tests/test_giro23.py` | 108 | 8b7469e494d99077 |
| 263 | `tests/test_giro24.py` | 49 | 0ab2b03543b49041 |
| 264 | `tests/test_giro25.py` | 115 | cdab775897b2f8ea |
| 265 | `tests/test_giro26.py` | 34 | 5474f61fc5f5d811 |
| 266 | `tests/test_giro28.py` | 17 | 8b5f7ce21bd47203 |
| 267 | `tests/test_giro29.py` | 24 | 6e09951a37b01ba8 |
| 268 | `tests/test_giro30.py` | 24 | e11cd03637fcaf7e |
| 269 | `tests/test_giro31.py` | 51 | c3a4173c15bba5f4 |
| 270 | `tests/test_giro4.py` | 446 | b38153b4f41af7da |
| 271 | `tests/test_giro40.py` | 40 | 1642a104a6c44b54 |
| 272 | `tests/test_giro41.py` | 65 | 9dcbc50170a36164 |
| 273 | `tests/test_giro42.py` | 73 | b312afcf5cc6cac9 |
| 274 | `tests/test_giro43.py` | 71 | 122873c898d83da0 |
| 275 | `tests/test_giro44.py` | 69 | c651ad4dd97cfab8 |
| 276 | `tests/test_giro45.py` | 31 | c5708505e03d0dd7 |
| 277 | `tests/test_giro46.py` | 78 | 2421c7b473f7a7d7 |
| 278 | `tests/test_giro47.py` | 174 | 1e9656e8a6cc5553 |
| 279 | `tests/test_giro48.py` | 178 | 385942db0cfa9688 |
| 280 | `tests/test_giro49.py` | 122 | 8643c1a9de786c82 |
| 281 | `tests/test_giro5.py` | 345 | 6baf6109f2b3e44f |
| 282 | `tests/test_giro50.py` | 151 | c3b9858e497a6993 |
| 283 | `tests/test_giro51.py` | 160 | f3ab5415c0b8a879 |
| 284 | `tests/test_giro52.py` | 140 | 86393859c0a2949f |
| 285 | `tests/test_giro53.py` | 211 | 45c6d989ca6fd717 |
| 286 | `tests/test_giro54.py` | 164 | 67b7aa0b26aca64d |
| 287 | `tests/test_giro55.py` | 155 | e578f7ea87434d7b |
| 288 | `tests/test_giro56.py` | 175 | 871f7064e76470b1 |
| 289 | `tests/test_giro57.py` | 183 | d4c9cfe8755f3963 |
| 290 | `tests/test_giro58.py` | 172 | f633456c25032d47 |
| 291 | `tests/test_giro59.py` | 137 | b22989d8443c10b6 |
| 292 | `tests/test_giro6.py` | 287 | 9bf798ad9cd330c7 |
| 293 | `tests/test_giro60.py` | 119 | 15b090f3af9a3b51 |
| 294 | `tests/test_giro61.py` | 132 | 2c212818445c4258 |
| 295 | `tests/test_giro62.py` | 97 | 4afb809681ec849d |
| 296 | `tests/test_giro63.py` | 280 | 0eb371600c180798 |
| 297 | `tests/test_giro67.py` | 96 | 8ad434838903d33e |
| 298 | `tests/test_giro68.py` | 123 | e097768d2e68c4fd |
| 299 | `tests/test_giro7.py` | 280 | 692da13a93817bce |
| 300 | `tests/test_giro8.py` | 240 | 39cc6de62adf2d87 |
| 301 | `tests/test_giro9.py` | 439 | 8e046d87f9ac8bce |
| 302 | `tests/test_modello.py` | 69 | f81484f7395a28ab |
| 303 | `tests/test_scambio.py` | 725 | baef82b664199158 |
| 304 | `tests/test_strumenti.py` | 38 | 07200b92d85087b9 |
| 305 | `tests/test_ui.py` | 2761 | 4a1e2a824807535d |
| 306 | `docs/COLLAUDO_LIVELLO_C.md` | 118 | 5c85c5ffec749ae7 |
| 307 | `docs/CONTRATTO_DATI.md` | 390 | 821fb59d566ff907 |
| 308 | `docs/CRITERI_ACCETTAZIONE.md` | 48 | d742565a64bdecda |
| 309 | `docs/DECISIONI.md` | 115 | 331b3c04c3b39b5a |
| 310 | `docs/GUIDA_UTENTE.md` | 205 | 190de7daace8e6c4 |
| 311 | `docs/STATO.md` | 1455 | 5f434bbaca897a82 |
| 312 | `docs/schermate/03_dati_percorso.jpg` | binario | f3dbc4b4630b09f4 |
| 313 | `docs/schermate/05_documenti_della_scuola.jpg` | binario | e4594cb7c6e7ed5e |
| 314 | `docs/schermate/07_scadenzario_neoassunto.jpg` | binario | e69c9889e6434888 |
| 315 | `docs/schermate/07_scadenzario_tutor.jpg` | binario | 9305c96170a9f493 |
| 316 | `docs/schermate/09_assistente_proposta.jpg` | binario | fc0515136997b228 |
| 317 | `docs/schermate/10_avviso_privacy.jpg` | binario | 6b33fcb603d1dbbe |
| 318 | `docs/schermate/12_ore.jpg` | binario | a070c795e3479986 |
| 319 | `docs/schermate/13_giorni.jpg` | binario | 6920a9fbf3700f15 |
| 320 | `docs/schermate/16_condivisione.jpg` | binario | 6bc92748b34871a1 |
| 321 | `docs/schermate/18_impostazioni.jpg` | binario | 5c3c67a1fcf3d517 |
| 322 | `packaging/README_BUILD.md` | 48 | 5e9e08881b6690df |
| 323 | `packaging/lancia.py` | 8 | 3b0d99fcff02bcbd |
| 324 | `packaging/tutorprova.spec` | 74 | 163504c0edc45ef5 |
| 325 | `.github/workflows/build.yml` | 87 | fca00ae2617241cf |
| 326 | `.github/workflows/ci.yml` | 40 | 49657e650e6091a8 |
| 327 | `strumenti/audit_contesto_modello.md` | 103 | cff6edf7469f080a |
| 328 | `strumenti/audit_prompt_modello.md` | 46 | f8c9e694d121cfbd |
| 329 | `strumenti/pacchetto_audit.py` | 122 | ca7f5313ac844ecd |
| 330 | `strumenti/prova_discriminazione.py` | 83 | 5119358cc5f001d0 |
| 331 | `strumenti/prove_discriminazione.json` | 5490 | 94e2fa10728dd38a |
| 332 | `requirements.txt` | 7 | 749cd16dcb84180a |
| 333 | `requirements-dev.txt` | 6 | 4814c5be324afd3b |
| 334 | `LICENSE` | 14 | 95c1eaec00c0fd7d |
| 335 | `README.md` | 11 | 746e106bcb853236 |

## 3. Metodologia di generazione

Codice scritto da Claude (Opus come project manager e architetto, subagenti Sonnet per i moduli),
secondo una disciplina che richiede: contratto dei dati e criteri di accettazione scritti prima del
codice (`docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`), registro delle decisioni
(`docs/DECISIONI.md`), file di stato (`docs/STATO.md`), prove di discriminazione dei test
(`strumenti/prova_discriminazione.py` con `strumenti/prove_discriminazione.json`).

**Fonte di verità:** il codice in `tutorprova/` è la fonte; non ci sono file generati da altri file.
**Prova di esecuzione:** la suite si lancia dalla radice con `python -m pytest -q`
(raccolta attuale: 1596 tests collected in 1.04s); la CI GitHub è configurata per eseguirla su Ubuntu, Windows e macOS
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

# Rimediazione del giro 68 di audit

**Base congelata:** commit `713d0b5`, cioè il codice di `2e0ac2e` (rev74) più le evidenze CI.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 4 (1 Alto condizionato, 2 Medi, 1 Basso; tutti oggettivi). Accettati 4, scartati 0,
rimandati 0.

**Decisioni del committente:** nessuna nuova per il codice. Percorso: «vai avanti con i giri fino a domani alle 14».

## Arbitrato

- **E2: superato** (righe citate verificate in `chiavi.py`, `config.py` righe 137–151, `COLLAUDO_LIVELLO_C.md`
  righe 77 e 115, `GUIDA_UTENTE.md` righe 143–148, `dominio.py` righe 846–848).
- **E10:** test sul commit congelato (`ROSSO_SU_713d0b5.txt`): 7 test, 5 falliti per la ragione attesa (stato
  «assente» con la chiave nel secondo componente; `PermissionError` grezzo in scrittura e in cancellazione del
  temporaneo; «Gemini gratuito» e «solo dallo scambio» nel protocollo; interfaccia con «Nessuna chiave salvata» e senza
  «Elimina la chiave»), 2 protettivi verdi.
- **Origine:** G68-01 dalla mia scelta di D-103 (letture di stato sull'aggregato); G68-04 da una riga scritta da me
  al giro 67; G68-02 e G68-03 da righe precedenti.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 713d0b5) | Prove di discriminazione |
|---|---|---|---|---|---|
| G68-01 | Alta (cond.) | Corretto | `stato_chiave`: «chiave salvata» (`stato_portachiavi`) si decide per componente, contando anche una voce vuota; «chiave utilizzabile» (`presente`) resta la lettura dell'aggregato. Interfaccia: se c'è una voce salvata ma il programma non la può usare, lo dice e offre «Elimina la chiave» | `test_giro68.py::test_g68_01_voce_vuota_nel_primo_non_nasconde_la_chiave_salvata`; `test_ui.py::test_g68_01_voce_vuota_non_nasconde_la_chiave_salvata`; protettivi `…_chiave_utilizzabile_resta_presente`, `…_nessuna_voce_resta_assente` | G68-01, G68-01-interfaccia |
| G68-02 | Media | Corretto | `config._scrivi_impostazioni`: un errore nella scrittura del temporaneo diventa `ErroreDominio` (503) che spiega; un errore nella sua cancellazione non cambia l'esito | `…_scrittura_del_temporaneo_fallita_e_errore_che_spiega`; `…_cancellazione_del_temporaneo_fallita_non_cambia_l_esito` | G68-02, G68-02-temporaneo |
| G68-03 | Media | Corretto | Collaudo G4: Gemini solo con un progetto con fatturazione attiva, come la guida | `…_collaudo_coerente_con_la_guida_e_con_il_codice` | G68-03 |
| G68-04 | Bassa | Corretto | Collaudo H33: l'attività fuori anno può arrivare dallo scambio, da un backup o da un cambio d'anno del percorso | stesso test | G68-04 |

## Trovato dall'autore durante la rimediazione: test dipendenti dall'ordine

- Eseguendo solo alcuni file di test, tre test dell'interfaccia fallivano: il portachiavi attivo all'inizio di un
  test dipendeva da quali portachiavi finti erano stati importati (keyring registra ogni sottoclasse di
  `KeyringBackend` e compone la catena da sé). Nella suite completa passavano per caso; sui computer della CI con un
  portachiavi vero il risultato dipendeva dalla catena composta automaticamente, e in linea di principio un test
  avrebbe potuto scrivere nel portachiavi reale.
- Correzione: fixture automatica `_portachiavi_neutro` in `tests/conftest.py` (portachiavi `keyring.backends.fail`
  all'inizio di ogni test); test `test_g68_autore_ogni_test_parte_con_il_portachiavi_neutro`; prova
  G68-autore-portachiavi. Non era un difetto del programma ma dei test: lo dichiaro perché i giri precedenti hanno
  avuto la suite verde anche grazie a questa casualità.

## Cercando la stessa forma (§4.2)

- **Letture di stato del portachiavi:** `stato_chiave` è l'unica che dice «salvata»; `leggi_chiave` dice «in uso».
- **Altre scritture di file con un temporaneo** (ricerca di `os.replace` e `.tmp` nel pacchetto): oltre a
  `config._scrivi_impostazioni` ce ne sono due. `scambio.scrivi_scambio` traduce già ogni `OSError` in
  `ErroreDominio` con il motivo. `avvio.scrivi_blocco` (file del blocco all'avvio) non lo traduce, ma un errore lì
  arriva a `principale`, che chiude l'avvio con «Errore di avvio: …» e i dettagli nel registro se scritto
  (G58-03): l'utente vede un messaggio, non un'eccezione grezza. Nessuna modifica. (Una prima stesura di questo
  paragrafo diceva che le impostazioni erano l'unico caso: era sbagliata, l'ho verificata con la ricerca e corretta.)
- **Protocollo di collaudo e servizi esterni:** cercati «gratuit», «Gemini», «solo dallo», «fuori dall'anno»: nessun'altra
  riga in contrasto con la guida o con il codice fra quelle trovate. Riesame completo riga per riga non fatto.

## Prove di discriminazione

- Nuove: 7. Riposizionate: 4 (`chiavi-mai-restituite`, `G61-02-lettura`, `G61-02-senza` sulla nuova
  `stato_chiave`; `G52-autore-isolamento`, perché in `conftest.py` ora ci sono due fixture automatiche).
- Totale: 655 prove (648 + 7). Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- Portachiavi reali non eseguiti qui.

## Non eseguito

- **Collaudo di livello C**, a cura del committente.


## 7. Criterio di stop

Zero rilievi Bloccanti/Critici e Alti; ogni rilievo Medio o Basso chiuso oppure motivatamente
rimandato dall'autore. Il voto numerico non è criterio di stop.
