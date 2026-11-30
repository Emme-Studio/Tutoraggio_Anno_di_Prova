# Regole comuni a tutti gli incarichi (leggere per intero prima di iniziare)

Progetto: programma locale Python (Flask + SQLite, interfaccia nel browser) per organizzare l'anno
di formazione e prova dei docenti (DM 226/2022), per due ruoli: tutor e neoassunto. Radice del
repository: `/home/claude/tutoraggio_anno_di_prova`. Lingua di codice, commenti, messaggi: italiano.

Documenti vincolanti da leggere: `docs/CONTRATTO_DATI.md`, `docs/CRITERI_ACCETTAZIONE.md`,
`docs/DECISIONI.md`. Codice esistente da usare (non modificare): `tutorprova/__init__.py`,
`tutorprova/config.py`, `tutorprova/db.py`, `tutorprova/dominio.py`,
`tutorprova/modello_nazionale.py`, `tutorprova/server.py`, `tests/conftest.py`.

Regole:
1. **Scrivi solo nei file elencati come tuoi nell'incarico** e nella tua cartella `LAVORI/<codice>/`.
   Non modificare nessun altro file. Se ti serve una modifica a un file non tuo, NON farla:
   scrivila in `LAVORI/<codice>/BLOCCHI.md` (in aggiunta, mai sovrascrivere) e prosegui con il resto.
2. **Nessuna operazione git** (niente commit, push, branch, reset). Il consolidamento lo fa il PM.
3. **Nessuna decisione di perimetro.** Se incontri un bivio che non è risolto dai documenti,
   scegli la soluzione più conservativa, scrivi il bivio in `BLOCCHI.md` e dichiara la scelta.
4. **"Non eseguito" non si scrive "presumibilmente a posto".** Ciò che non hai provato lo dichiari
   non provato nell'esito.
5. **Prova di discriminazione** per ogni criterio che dichiari soddisfatto: perturba il codice di
   produzione (non il test) in modo da violare il criterio, esegui il test e verifica che diventi
   rosso **per la ragione attesa** (leggi il messaggio), ripristina, verifica con `sha256sum` che il
   file sia identico all'originale, riesegui e verifica il verde. Riporta nell'esito i comandi e gli
   esiti.
6. Ogni rifiuto verso l'utente produce un messaggio leggibile in italiano (`ErroreDominio`), mai un
   silenzio.
7. Niente dipendenze nuove oltre a quelle in `requirements.txt` / `requirements-dev.txt` e alla
   libreria standard. Niente accessi di rete nei test (usa server finti su 127.0.0.1).
8. Idempotenza: prima di scrivere, elenca la tua cartella `LAVORI/<codice>/`. Se contiene già un
   `ESITO.md`, non sovrascriverlo: scrivi `ESITO_run2.md` e segnala in `BLOCCHI.md`.
9. La suite si lancia dalla radice: `cd /home/claude/tutoraggio_anno_di_prova && python3 -m pytest -q`.
   Alla fine l'intera suite deve essere verde, non solo i tuoi test.

Modello di `ESITO.md`:
```
# ESITO <codice>
## Fatto
## File scritti (con sha256)
## Criteri e prove di discriminazione (criterio, test, perturbazione, esito rosso con messaggio, ripristino sha256, verde)
## Suite completa (comando e riga finale di pytest)
## NON provato / limiti
## Bivi incontrati (rimando a BLOCCHI.md)
```
