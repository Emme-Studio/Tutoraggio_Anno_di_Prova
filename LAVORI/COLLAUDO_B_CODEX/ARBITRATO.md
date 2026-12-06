# Arbitrato finale del collaudo B su Windows (6/12/2026, 03:00–03:30)

> **Tipo di documento:** verbale di ragionamento. Le modifiche agli esiti attesi del protocollo **non sono applicate**:
> le decide Massimo (§2.3, §5.2). Prima parte (righe A1–H16): `ARBITRATO_PARZIALE.md`.

## Consegna di Codex

Copiata in `consegna_codex/` il 6/12 alle 03:05. File e SHA-256:

| File | SHA-256 |
|---|---|
| `ESITO.md` | `3b37b162…450f` |
| `BLOCCHI.md` | `2e3d750d…764b` |
| `risultati.jsonl` | `7a13944a…6f4b` |

Il resto delle evidenze (schermate e testi) è sul PC di Massimo, in `C:\Users\utente\CollaudoTutorProva\evidenze\`.

- **Artefatti collaudati:**
  - run 47513198121 (commit 73a22d2), per le 69 righe;
  - run 47536189895 (commit 2222aec), per G7 e K4 ripetute.
  - Per entrambi lo SHA-256 coincide con `SHA256SUMS.txt`.
- **Portachiavi `TutorProva`:** vuoto prima e dopo (anche `cmdkey /list`).
- **Esito di Codex:** 55 superate · 9 non superate · 5 parziali · 0 non eseguite su 69; ripetizioni 2/2 superate.

## Righe nuove arbitrate (H17–K6)

| Riga | Esito di Codex | Verdetto | Motivo (evidenza) |
|---|---|---|---|
| H17 | NON SUPERATA | **testo del protocollo**, programma conforme | La proposta mostra «Citazione NON riscontrata nel testo che il programma ha letto…» (testo cambiato al giro 50, G50-03); il protocollo cita «Citazione NON trovata». La fonte del compito approvato ha «[citazione non verificata]», come atteso |
| H22 | NON SUPERATA | **conforme** | Messaggio «Salvataggio completato…», modulo vuoto, bozza «H22 risposta in bozza» ancora nel primo punto (H22.png). Il terzo punto è salvato: l'archivio del tutor contiene «H22 domanda tre» (letto da `dati_tutor\archivio.sqlite3`, 00:05:21 UTC). Non è ancora nell'elenco perché, con una bozza aperta, la pagina non si ridisegna (G27-03), e il messaggio lo dice. Codex si aspettava di vederlo subito: il protocollo non lo chiede |
| H26 | PARZIALE | **conforme** | Durante il salvataggio «Elimina la chiave» è grigio, dopo la chiave risulta salvata: è esattamente l'esito atteso. Codex ha usato la stessa chiave due volte perché l'INCARICO gli dava un solo valore per OpenAI; il protocollo non chiede un valore diverso |
| H30 | PARZIALE | **limite dello strumento** | La conclusione è troppo rapida per fotografare lo stato intermedio. Il blocco è coperto dal test automatico `test_g38_02_concludi_resta_bloccato_durante_la_conclusione` (livello A). A livello B resta **non verificata** |
| K5 | PARZIALE | **evidenza insufficiente**, da spostare a Massimo | Il programma non parte, come deve. Il messaggio si mostra con una finestra tkinter (avvio.py r. 61–68) intitolata «Tutor & Prova», e tkinter è incluso nell'eseguibile (log della CI del run 47536189895: `hook-_tkinter.py`, `pyi_rth__tkinter.py`). Codex dichiara che Computer Use non ha trovato una finestra «di TutorProva»: può averla cercata con il nome sbagliato, oppure il processo è stato chiuso prima. Il registro non riceve la riga, perché la cartella dei dati non è preparabile, e il messaggio lo dichiara. Una finestra di sistema va vista da una persona |
| G7 (2222aec) | SUPERATA | conforme | Campo presente; l'indirizzo di rete viene rifiutato con il motivo |
| K4 (2222aec) | SUPERATA | conforme | Avviso di Ollama, locale e cloud |

## Sintesi dell'intero collaudo B

- **Difetti del programma con rischio per i dati:** nessuno.
- **Lacune funzionali:** 1, G7. Corretta con D-109 e verificata da Codex sull'eseguibile 2222aec.
- **Righe conformi una volta arbitrate:** A3 (parte verificata), C1, D5, E3-bis, H12, H13, H17, H22, H26, F3, H10.
- **Righe con esito atteso da riscrivere nel protocollo (decisione di Massimo):** C1, C5, D5, E3-bis, H9, H12, H17.
- **Non verificate a livello B:**
  - A3: la scheda del browser predefinito;
  - H30: lo stato intermedio, coperto solo dal livello A;
  - K5: la finestra del messaggio;
  - H10: il motivo del primo esito diverso.
- **Proposta:** A3 (scheda) e K5 (finestra) passano alla lista di Massimo. Sono due controlli a vista da circa 2 minuti ciascuno.
- **Correzioni al programma dopo il collaudo:** nessuna, oltre a D-109.

## Quesiti per Massimo (uno alla volta)

1. H9: riscrivere la riga con uno scenario ancora possibile, oppure ritirarla.
2. C5: lasciare l'etichetta «Solo i miei», che comprende i compiti della scuola, oppure renderla esplicita.
3. Testi attesi da aggiornare: C1, D5, E3-bis, H12, H17, più i numeri di C5.
4. Spostare A3 (scheda del browser) e K5 (finestra del messaggio) nella sua lista di livello C.

## Ripetizioni del 6/12 sul run 47641097067 (commit 752b7c3) — 12:39

- H9, C5 e H27 sono tutte e tre **NON ESEGUITE**. L'eseguibile (SHA-256 coincidente) è stato bloccato da Windows prima
  dell'avvio: `CreateProcess: [WinError 4551] Un criterio di controllo dell'applicazione ha bloccato il file`.
  Il registro CodeIntegrity riporta gli eventi 3033 e 3077 (livello di firma richiesto non soddisfatto), con policy
  `{0283ac0f-fff1-49ae-ada1-8a933130cad6}`; `Get-AuthenticodeSignature` dà `NotSigned`. Evidenza: `consegna_codex/blocco_avvio_752b7c3.txt`.
- **Verdetto:** non è un difetto del codice. L'eseguibile non è firmato e un criterio di Windows lo blocca. Probabilmente
  si tratta di Smart App Control (da confermare in Sicurezza di Windows). Gli eseguibili 73a22d2 e 2222aec erano partiti
  sullo stesso PC fra il 5/12 e la notte del 6/12. Non è stato verificato se il cambiamento dipende dal file nuovo o da un
  cambio di stato del criterio.
- **Conseguenza per la distribuzione:** un docente con lo stesso criterio attivo non potrebbe avviare il programma, e
  per Smart App Control non esiste un «Esegui comunque» per il singolo file. È un tema di firma del codice,
  da decidere (quesito a Massimo).

## Ripetizioni dai sorgenti del 6/12 (commit 752b7c3, codice identico in HEAD 71261c6) — arbitrato delle 13:30

| Riga | Esito di Codex | Verdetto | Motivo |
|---|---|---|---|
| H9 (sorgenti) | SUPERATA | **conforme**, con una riserva | Seconda scheda non ricaricata: attività del 2026 rifiutata con il testo atteso, attività del 2027/28 registrata, backup ripristinato in un archivio vuoto con l'attività presente. Riserva: il cambio d'anno nella prima scheda è stato fatto con l'API dalla pagina, non con la finestra del percorso (lo stesso era successo in H10). Il cambio d'anno **dall'interfaccia** resta non provato a livello B |
| C5 (sorgenti) | SUPERATA | **conforme** | 25 compiti; «Solo quelli che aggiorno io» ne mostra 11 (Tutor 4, Entrambi 3, Scuola 4); con «Da fare» 10, dopo aver segnato fatto un compito, che esce dall'elenco |
| H27 (sorgenti) | SUPERATA | **conforme** | Con il filtro rinominato, durante il salvataggio il selettore è grigio e compare «Salvataggio dello stato in corso…»; dopo si riattiva con il valore salvato |

**Non provato:**
- l'eseguibile compilato del commit 752b7c3, bloccato da Windows perché non firmato;
- il cambio d'anno fatto dalla finestra del percorso.
