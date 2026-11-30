<!-- Risposta integrale di ChatGPT (sforzo High), raccolta il 2026-11-30 dalla chat https://chatgpt.com/c/6b0d43ac-30f0-83ed-b763-ad487cbf26fe; file inviati: codice.zip sha256 a7a116e5..., CONTESTO.md f1337ceb..., PROMPT.md 866fa518... -->
Title: Audit avversariale giro uno
URL: https://chatgpt.com/c/6b0d43ac-30f0-83ed-b763-ad487cbf26fe
Source element: <main>
---
Audit avversariale giro uno
Hai detto:
codice.zip
File
CONTESTO.md
Documento
PROMPT.md
Documento
Audit avversariale, giro 1. Segui alla lettera le istruzioni del file allegato PROMPT.md: l'artefatto da esaminare è codice.zip, il contesto è CONTESTO.md. Usa lo strumento di analisi file per estrarre l'archivio e la ricerca web per le verifiche dal vivo. Rispondi in italiano con il formato in 12 parti e gli 8 test di fallimento.
Elaborato per 3m 19s
ChatGPT ha detto:
AUDIT AVVERSARIALE ESTERNO — GIRO 1

Progetto: Tutor & Prova
Artefatto: codice.zip
Commit dichiarato: 405ffc7 — ramo sviluppo
Data dell'audit: 30 novembre 2026
Ruolo: revisore avversariale indipendente — software Python/Flask, sicurezza applicativa, verifica del software e normativa scolastica.

1. Verdetto sintetico
Valutazione tecnica indicativa
5,0/10
Idoneità alla distribuzione
NON IDONEO
Necessaria rimediazione e secondo giro
Integrità dell'artefatto verificata: 51 file su 51 corrispondenti.
Esecuzione della suite integrale impedita dalle dipendenze mancanti nell'ambiente di audit.
Prima suite parziale: 64 test superati.
Difetti funzionali riprodotti mediante prove indipendenti dalla suite dell'autore.

Il giudizio negativo non deriva dall'impiego dell'intelligenza artificiale per generare il codice, né dai limiti già dichiarati dall'autore. Deriva dalla presenza di difetti oggettivi riguardanti l'attendibilità delle informazioni normative, la gestione delle scadenze, la contabilizzazione dei giorni di servizio, la validazione dei dati e l'integrità delle informazioni prodotte dall'assistente AI.

Il progetto presenta una struttura modulare e una metodologia di verifica apprezzabili, ma il superamento dei test predisposti dall'autore non è sufficiente a dimostrare il rispetto dei requisiti dichiarati.

1.1 Verifica preliminare dell'integrità

L'archivio è stato estratto effettivamente nell'ambiente di analisi. Sono stati letti PROMPT.md e CONTESTO.md per intero e applicati i criteri di calibrazione e di stop indicati.
CONTESTO.md
PROMPT.md

Parametro

Dichiarato

Riscontrato

Esito

Dimensione ZIP

148.807 byte

148.807 byte

Conforme

Numero di file

51

51

Conforme

Nomi dei file

51

51 coincidenti

Conforme

Impronte individuali

51

51 coincidenti

Conforme

Conteggi delle righe

51

51 coincidenti

Conforme

SHA-256 archivio

Manifest

Identico

Conforme

SHA-256 calcolato direttamente sui byte dell'archivio:

Testo normale
a7a116e5a9a7ca1bd40457de94c2ca5af176767f66c48ae31da71884f90e1d4c
1.2 Verifica della tabella di ancoraggio

Il controllo è stato esteso a tutti i 51 file, anziché ai soli cinque punti minimi richiesti.

N.

File

Righe

SHA-256, primi 16 caratteri

Esito

1

tutorprova/__init__.py

10

5c70b3c4f0582a2b

OK

22

tutorprova/static/stile.css

59

4be124f7300ff0ae

OK

23

tests/conftest.py

41

4202a0df0296e7a2

OK

32

tests/test_ui.py

519

9cf1da0cc30165eb

OK

33

docs/COLLAUDO_LIVELLO_C.md

79

c5983369343592dd

OK

37

docs/STATO.md

55

852c22ee993d76bc

OK

38

packaging/README_BUILD.md

47

9998c4c993929400

OK

51

README.md

9

82953015c6a9891a

OK

Il primo conteggio delle righe presentava uno scostamento unitario per 50 file. Prima di procedere ho ricalcolato il conteggio secondo la convenzione effettivamente utilizzata da strumenti/pacchetto_audit.py:

Python
Esegui
return p.read_text(encoding="utf-8").count("\n") + 1

Applicando la stessa convenzione, anche i conteggi risultano integralmente coincidenti. Non sussiste quindi una divergenza di integrità.

Il commit Git, invece, rimane un'identificazione dichiarata dall'autore: l'archivio non contiene la storia del repository necessaria per autenticarlo indipendentemente.

2. Problemi strutturali
2.1 Validazione locale anziché validazione delle invarianti

Il problema architetturale principale è che una parte delle regole viene verificata nelle singole funzioni di dominio, ma non in tutti i punti attraverso i quali i dati possono entrare nell'archivio.

Esistono almeno quattro canali di ingresso:

Interfaccia / API

Proposte AI

File di scambio

Ripristino JSON

Validazioni distribuite e non equivalenti

Alcune regole possono essere aggirate attraverso un diverso canale di ingresso.

Archivio SQLite

Vincoli SQL insufficienti a garantire tutte le invarianti.

La validazione dovrebbe essere centralizzata per entità e riutilizzata da tutti i canali, distinguendo la validità del dato dall'autorizzazione del soggetto che lo modifica.

2.2 Confusione tra norma, interpretazione e convenzione organizzativa

Il programma contiene tre categorie di informazioni:

prescrizioni normative;

interpretazioni prudenziali della normativa;

convenzioni introdotte per esigenze organizzative del software.

La distinzione è correttamente impostata nella documentazione, ma non sempre rispettata nel codice e nei messaggi all'utente.

Il limite dei tre neoassunti, la lettura del Codice di comportamento, il numero di ore degli incontri e la natura delle date estratte dall'AI costituiscono esempi concreti.

2.3 I test verificano prevalentemente esempi, non proprietà generali

Le prove di discriminazione rappresentano una scelta metodologica valida. Tuttavia, una perturbazione intercettata da un test dimostra soltanto che quel test distingue quella specifica alterazione.

Non dimostra automaticamente che tutte le violazioni dello stesso criterio siano intercettate.

Il caso più significativo è C13: il test API considera esplicitamente corretto un comportamento contrario al requisito che dovrebbe sorvegliare.

2.4 Confusione fra verifica testuale e verifica semantica delle citazioni

La presenza di una frase in un documento non dimostra che la conclusione formulata dall'AI sia corretta.

Occorre distinguere almeno:

Livello

Significato

Presenza testuale

La citazione compare nel documento

Pertinenza

La citazione riguarda il compito proposto

Coerenza

Il compito non contraddice la citazione

Validità della scadenza

La data proposta deriva realmente dal documento

Approvazione

L'utente accetta il dato definitivo

Il programma implementa principalmente il primo e l'ultimo livello, ma attribuisce alla scadenza una provenienza documentale che non ha necessariamente accertato.

3. Tabella delle criticità con gravità

I rilievi seguenti sono numerati da R01 a R20 per consentire la successiva compilazione della tabella di rimediazione.

Distribuzione delle criticità

Critica

3

Alta

9

Media

6

Bassa — oggettiva

2

Totale difetti oggettivi

20

ID

Gravità

Difetto

Criteri interessati

R01

Critica

Giorni di servizio di anni estranei al percorso conteggiati come validi

A1

R02

Critica

Scadenza AI senza citazione classificata come proveniente da documento

A5

R03

Critica

Modifica dell'anno scolastico senza aggiornamento della scadenza normativa

A1

R04

Alta

Limite inderogabile di tre neoassunti non conforme al DM

A1

R05

Alta

Checklist obbligatoria aggirabile mediante «Non pertinente»

C13

R06

Alta

Il test C13 consolida il comportamento errato

A6

R07

Alta

Importazione di stati da un ruolo non autorizzato

I3, C05

R08

Alta

Ripristino JSON senza validazione completa delle entità

C21, I3–I7

R09

Alta

Ollama remoto presentato come servizio locale

A3, contratto §5

R10

Alta

Testo proveniente dall'utente o dall'AI esportato come formula Excel

C19

R11

Alta

Percentuale di orario pari a zero trasformata in 100

C10, A4

R12

Alta

Soglia minima degli incontri confusa con il limite ordinario massimo

A1, C08

R13

Media

Citazione verificata alla creazione, non nuovamente all'approvazione

C23–C24

R14

Media

Copertura DOCX espressa mediante una pagina artificiale

C12

R15

Media

Riferimenti documentali assenti dall'archivio

F4

R16

Media

Blocco di istanza unica non acquisito atomicamente

A3

R17

Media

Eccezione ImportError durante il caricamento delle rotte soppressa

A4, C34

R18

Media

Alcune convenzioni organizzative attribuite direttamente al DM

A1

R19

Bassa — oggettiva

Riferimento a funzione inesistente nei criteri di accettazione

F4

R20

Bassa — oggettiva

Nome del programma duplicato nonostante D-008

D-008

I rilievi R01, R02, R03, R05, R07, R10 e R11 sono stati riprodotti nell'ambiente Python. Gli altri derivano dall'analisi statica, dal confronto documentale o dalla verifica normativa. Le prove di concorrenza e le verifiche grafiche non eseguite non vengono presentate come risultati sperimentali.

4. Esame granulare file per file
4.1 Registro dei 51 file

L'ordine è quello della tabella di ancoraggio del §2-bis.

La dicitura «nessun rilievo» significa che non è stato identificato un difetto autonomo sufficientemente dimostrabile nell'esame effettuato. Non equivale a una certificazione di correttezza assoluta.

Codice applicativo

N.

File in tutorprova/

Esito

1

__init__.py

R20 — dichiarazione di unicità del nome

2

__main__.py

Nessun rilievo

3

ai/__init__.py

Nessun rilievo

4

ai/chiavi.py

Nessun rilievo dimostrato; verifica del portachiavi reale incompleta

5

ai/coordinatore.py

R09 — dipendenza dalla classificazione di rete del servizio

6

ai/ponte.py

Nessun rilievo autonomo

7

ai/proposte.py

R02, R13

8

ai/servizi.py

R09, R15

9

ai/subagenti.py

Nessun rilievo autonomo; esempio con data fittizia da tenere distinto dai dati reali

10

avvio.py

R16

11

config.py

R09 — indirizzo Ollama configurabile

12

db.py

R08 — vincoli SQL incompleti

13

documenti.py

R08, R14

14

dominio.py

R01, R03, R04, R05, R11, R12

15

esporta.py

R08, R10

16

modello_nazionale.py

R04, R12, R18

17

rotte.py

R05, R09

18

scambio.py

R07

19

server.py

R17

20

static/app.js

R05, R09, R12

21

static/index.html

R20

22

static/stile.css

Nessun rilievo statico; resa grafica non collaudata

Test automatici

N.

File in tests/

Esito

23

conftest.py

Nessun rilievo autonomo

24

test_ai.py

R02, R13 — casi avversariali mancanti

25

test_api.py

R06 — test in contrasto con il criterio

26

test_avvio.py

R16, R17 — scenari non sufficientemente sorvegliati

27

test_documenti.py

R14 — test che consolida la paginazione artificiale

28

test_dominio.py

R01, R03, R04, R05, R11, R12

29

test_esporta.py

R08, R10 — round-trip non sufficiente a validare input ostili

30

test_modello.py

R04, R18 — controllo formale delle fonti

31

test_scambio.py

R07 — autorizzazione del ruolo rispetto al proprietario

32

test_ui.py

R05, R06; assenza di verifica geometrica della resa grafica

Documentazione, packaging e CI

N.

File

Esito

33

docs/COLLAUDO_LIVELLO_C.md

Nessun rilievo autonomo; collaudo ancora aperto come dichiarato

34

docs/CONTRATTO_DATI.md

R07, R09 — incoerenze nell'implementazione

35

docs/CRITERI_ACCETTAZIONE.md

R06, R19

36

docs/DECISIONI.md

R15, R20; riferimento normativo D-016 impreciso

37

docs/STATO.md

Nessun rilievo autonomo; evidenza CI non allegata per il commit esaminato

38

packaging/README_BUILD.md

Nessun rilievo autonomo accertato

39

packaging/lancia.py

Nessun rilievo

40

packaging/tutorprova.spec

Nessun rilievo statico accertato; build non riprodotta

41

.github/workflows/build.yml

Nessun rilievo statico accertato

42

.github/workflows/ci.yml

Nessun rilievo statico accertato

Strumenti e file generali

N.

File

Esito

43

strumenti/audit_contesto_modello.md

Nessun rilievo autonomo

44

strumenti/audit_prompt_modello.md

Nessun rilievo autonomo

45

strumenti/pacchetto_audit.py

Nessun rilievo sul pacchetto prodotto

46

strumenti/prova_discriminazione.py

Nessun rilievo autonomo dimostrato in questo giro

47

strumenti/prove_discriminazione.json

R06, indirettamente — le mutazioni previste non esauriscono le violazioni

48

requirements.txt

Nessun rilievo autonomo

49

requirements-dev.txt

Nessun rilievo autonomo

50

LICENSE

Nessun rilievo ulteriore rispetto al limite già dichiarato

51

README.md

R20 — nome duplicato

Copertura dell'inventario: 51/51. La profondità della revisione non è uniforme: i moduli di dominio, scambio, documenti, esportazione e AI sono stati esaminati più approfonditamente dei workflow e di alcune porzioni della suite di test. Non dichiaro una revisione esaustiva riga per riga di ogni funzione.

4.2 Schede analitiche dei rilievi
R01 — I giorni di servizio possono appartenere a un altro anno scolastico
Critica · Riprodotto

File: tutorprova/dominio.py
Funzioni: imposta_giorni_mese, riepilogo_giorni.

Citazione letterale:

Python
Esegui
mesi = a.righe("SELECT mese, giorni_servizio, giorni_didattici FROM giorni_servizio WHERE percorso_id = ? "
"ORDER BY mese", (percorso_id,))

Il programma verifica che i giorni dichiarati non superino quelli del mese, ma non controlla che il mese appartenga all'anno scolastico del percorso.

Prova effettivamente eseguita:

percorso: anno scolastico 2026/27;

registrati sei mesi del 2020, ciascuno con 30 giorni di servizio e 20 di attività didattica;

risultato: raggiunte = True.

Il DM richiede che il servizio sia prestato nell'anno scolastico di riferimento, ai sensi dell'art. 3, comma 1.
ufficioscolasticoregionalelazio.it
+1

Il programma restituisce dunque un'indicazione di raggiungimento dei requisiti sulla base di periodi estranei al percorso.

Correzione: centralizzare il controllo temporale e applicarlo a registrazione, importazione e ripristino.

Python
Esegui
def valida_mese_percorso(mese, anno_scolastico):
anno = int(anno_scolastico[:4])
if not f"{anno}-09" <= mese <= f"{anno + 1}-08":
raise ErroreDominio(
"Il mese non appartiene all'anno "
"scolastico del percorso."
)

La funzione presuppone che il formato del mese sia già stato validato. Anche i dati già presenti devono essere controllati prima della produzione del riepilogo.

R02 — Una data inventata dall'AI diventa una data documentale
Critica · Riprodotto

File: tutorprova/ai/proposte.py
Funzione: approva.

Citazione letterale:

Python
Esegui
if scadenza:
natura = "utente" if scadenza != (p["contenuto"].get("scadenza") or None) else "documento"

La natura documentale viene assegnata sulla base del fatto che l'utente non abbia modificato la data proposta.

Non viene subordinata alla verifica della citazione né alla presenza della data nella citazione stessa.

Ho creato una proposta contenente una scadenza e nessuna citazione, poi l'ho approvata.

Risultato effettivo:

Testo normale
natura_scadenza: documento
fonte: proposta dell'assistente AI, senza citazione
[citazione non verificata]

I due campi sono reciprocamente incoerenti.

Dato prodotto attualmente

Scadenza: 01/01/2027

Letta in un documento

Fonte: AI senza citazione
Dato ammissibile dopo correzione

Scadenza: 01/01/2027

Confermata dall'utente

Provenienza documentale non accertata

Correzione minima conservativa:

Python
Esegui
natura = "nessuna"

if scadenza:
natura = "utente"

Questa soluzione evita qualsiasi falsa attribuzione documentale, anche se la data è stata suggerita dall'AI.

L'attribuzione documento potrà essere reintrodotta dopo aver implementato una verifica specifica della data e del relativo contesto, distinta dalla semplice presenza testuale della citazione.

R03 — La scadenza del 31 agosto non segue la modifica dell'anno scolastico
Critica · Riprodotto

File: tutorprova/dominio.py
Funzione: aggiorna_percorso.

Citazione letterale:

Python
Esegui
if "data_presa_servizio" in condivisi:
_ricalcola_scadenze_stimate(a, ruolo, pid)

Non esiste un analogo ricalcolo della scadenza normativa N24 quando cambia anno_scolastico.

Prova effettiva:

Operazione

Anno scolastico

Scadenza N24

Creazione

2026/27

31/08/2027

Modifica

2027/28

31/08/2027

Valore atteso

2027/28

31/08/2028

Lo scadenzario continua a riportare una data normativa appartenente all'anno precedente.

L'art. 14, comma 6, lega il termine del 31 agosto all'anno scolastico di riferimento.
ufficioscolasticoregionalelazio.it
+1

Correzione proposta:

Python
Esegui
if "anno_scolastico" in condivisi:
a.esegui(
"""UPDATE compito
SET scadenza = ?,
rev_definizione = rev_definizione + 1,
aggiornato_il = ?
WHERE percorso_id = ?
AND codice_modello = 'N24'
AND natura_scadenza = 'norma'
AND creato_da = ?""",
(
scadenza_31_agosto(
condivisi["anno_scolastico"]
),
adesso(),
pid,
ruolo,
),
)

La modifica del percorso e il ricalcolo devono essere inclusi nella stessa transazione.

Se sono già presenti registrazioni orarie o giorni di servizio, il cambio di anno scolastico deve inoltre essere impedito oppure sottoposto a una procedura esplicita di migrazione.

R04 — Il limite di tre neoassunti è reso inderogabile
Alta

File: tutorprova/modello_nazionale.py, tutorprova/dominio.py
Simboli: TUTOR_MAX_NEOASSUNTI, crea_percorso.

Citazione:

Python
Esegui
if n >= mn.TUTOR_MAX_NEOASSUNTI:
raise ErroreDominio(f"Un tutor segue al massimo {mn.TUTOR_MAX_NEOASSUNTI} neoassunti "
f"(DM 226/2022 art. 12 c. 1).", 409)

Il DM prevede il limite ordinario di tre, ma ammette una deroga in presenza di motivata impossibilità di reperire risorse professionali.
ufficioscolasticoregionalelazio.it

Il programma elimina tale eccezione e attribuisce il divieto assoluto alla normativa.

Inoltre il conteggio:

Python
Esegui
SELECT COUNT(*) AS n FROM percorso

comprende tutti i percorsi presenti nell'archivio, senza distinzione di anno scolastico.

Riproduzione: creare tre percorsi, anche relativi ad anni precedenti, poi tentare di crearne un quarto.

Correzione:

Python
Esegui
TUTOR_MAX_ORDINARIO = 3

Contare i percorsi dello stesso anno scolastico e mostrare un avviso al superamento della soglia. Se si vuole mantenere un blocco, prevedere un'eccezione motivata e registrata.

Anche test_tre_neoassunti_al_massimo deve essere modificato: allo stato attuale verifica il comportamento normativamente errato.

R05 — La checklist obbligatoria può essere aggirata
Alta · Riprodotto

File: dominio.py, rotte.py, static/app.js
Funzioni: imposta_checklist, completa_avvio, checklist_json.

Citazione:

Python
Esegui
if esito not in ("caricato", "non_disponibile", "non_pertinente"):
raise ErroreDominio("Esito non valido.")

Il completamento è bloccato solamente se:

Python
Esegui
c["obbligatorio"] and c["esito"] is None

Ho impostato tutte le otto voci obbligatorie su non_pertinente, senza caricare documenti e senza indicare a chi richiederli.

Risultato:

Testo normale
avvio_completato = 1

Il criterio C13 ammette, per i documenti richiesti, il caricamento o la dichiarazione motivata di indisponibilità.

L'interfaccia consente una terza modalità senza motivazione, anche per il PTOF e gli altri documenti obbligatori.

Correzione:

Python
Esegui
if (
mn.TIPI_DOCUMENTO[tipo]["obbligatorio"]
and esito == "non_pertinente"
):
raise ErroreDominio(
"Per questo documento è necessario "
"caricare un file oppure indicare "
"a chi deve essere richiesto."
)

Sostituire anche il controllo di completamento:

Python
Esegui
mancanti = [
c["nome"]
for c in stato_checklist(a, percorso_id)
if c["obbligatorio"]
and c["esito"] not in (
"caricato", "non_disponibile"
)
]

L'interfaccia non deve proporre «Non pertinente» per le voci obbligatorie.

R06 — Il test della checklist approva la violazione del requisito
Alta

File: tests/test_api.py
Funzione: test_checklist_bloccante.

Citazione letterale:

Python
Esegui
# risolvo: la prima con un file, la seconda "non disponibile da richiedere a", le altre non pertinenti

Il test esegue esplicitamente:

Python
Esegui
c.post(f"/api/percorsi/{pid}/checklist", json={"tipo": v["tipo"], "esito": "non_pertinente"}, headers=H)

e verifica successivamente:

Python
Esegui
assert r.status_code == 200 and r.get_json()["avvio_completato"] == 1

Questo non è semplicemente un caso limite non coperto: il test definisce come successo il comportamento contrario a C13.

Correzione: sostituire l'asserzione con un test che imponga il rifiuto.

Python
Esegui
r = c.post(
f"/api/percorsi/{pid}/checklist",
json={
"tipo": obbligatori[0]["tipo"],
"esito": "non_pertinente",
},
headers=H,
)
assert r.status_code == 400

Il test deve poi dimostrare che il completamento rimane bloccato.

R05 e R06 sono due difetti distinti: uno riguarda il prodotto, l'altro il suo sistema di verifica.

R07 — Lo scambio non rispetta integralmente la proprietà degli stati
Alta · Riprodotto

File: tutorprova/scambio.py
Funzione: _applica_stati.

Citazione:

Python
Esegui
campo, campo_rev = f"stato_{remoto}", f"rev_stato_{remoto}"

La funzione seleziona il campo corrispondente al ruolo remoto, ma non controlla che quel ruolo sia autorizzato a modificare lo stato per il proprietario del compito.

La query è:

Python
Esegui
SELECT id, percorso_id, rev_stato_tutor, rev_stato_neoassunto FROM compito WHERE id = ?

Il campo proprietario, indispensabile per la verifica, non viene nemmeno acquisito.

Prova eseguita: applicazione atomica di un dato di scambio che assegna stato_tutor = fatto a N06, compito di proprietà esclusiva del neoassunto.

Risultato:

Testo normale
esito: applicato
aggiornati: 1
stato_tutor: fatto

La prova è stata condotta direttamente sulla funzione di fusione; non costituisce un test end-to-end del caricamento del file attraverso l'API.

Correzione:

Python
Esegui
loc = a.riga(
"""SELECT id, percorso_id, proprietario,
rev_stato_tutor, rev_stato_neoassunto
FROM compito WHERE id = ?""",
(cid,),
)

Prima dell'aggiornamento:

Python
Esegui
ok, motivo = dominio.puo_cambiare_stato(
remoto, loc["proprietario"]
)

if not ok:
raise ErroreDominio(motivo, 403)

I1–I9 devono valere anche per i dati importati, non soltanto per quelli inseriti attraverso l'interfaccia.

R08 — Il ripristino JSON aggira le validazioni di dominio
Alta

File: tutorprova/esporta.py, db.py, documenti.py
Funzione: ripristina_json.

Citazione:

Python
Esegui
if not isinstance(r, dict) or not r or not set(r) <= colonne:

seguita da:

Python
Esegui
a.esegui(f"INSERT INTO {t} ({', '.join(nomi)}) VALUES ({', '.join('?' * len(nomi))})",
tuple(r[n] for n in nomi))

Il ripristino verifica le tabelle e i nomi delle colonne, ma delega sostanzialmente la validazione dei valori allo schema SQLite.

Tuttavia db.py contiene, per esempio:

SQL
stato_tutor TEXT NOT NULL DEFAULT 'da_fare',
stato_neoassunto TEXT NOT NULL DEFAULT 'da_fare',

senza un vincolo sui valori ammessi.

Ne deriva che un backup formalmente corretto può contenere stati sconosciuti o altre informazioni che le normali funzioni di dominio rifiuterebbero.

Particolare attenzione richiede file_interno dei documenti. elimina_documento costruisce il percorso così:

Python
Esegui
origine = base / doc["file_interno"]

e successivamente lo sposta nella quarantena, senza il controllo di confinamento presente invece nella rotta di download.

Il rischio riguarda quindi anche la gestione dei percorsi dei file ripristinati.

Correzione minima:

SQL
stato_tutor TEXT NOT NULL DEFAULT 'da_fare'
CHECK (stato_tutor IN (
'da_fare', 'in_corso',
'fatto', 'non_applicabile'
))

Aggiungere l'analogo vincolo per stato_neoassunto, una validazione completa delle righe prima dell'inserimento e un controllo dei percorsi interni:

Python
Esegui
base = config.cartella_dati().resolve()
radice_documenti = (base / "documenti").resolve()
origine = (base / doc["file_interno"]).resolve()

if not origine.is_relative_to(radice_documenti):
raise ErroreDominio(
"Percorso interno del documento non valido."
)

Una modifica dello schema richiede una migrazione degli archivi esistenti, non soltanto l'aggiornamento delle istruzioni CREATE TABLE.

R09 — Ollama può essere remoto pur essendo dichiarato locale
Alta

File: rotte.py, config.py, ai/servizi.py, static/app.js.

Citazione da rotte.py:

Python
Esegui
{"id": "ollama", "nome": "Ollama (sul tuo computer)", "in_rete": False},

Controllo dell'indirizzo:

Python
Esegui
if "ollama_url" in d and not str(d["ollama_url"]).startswith(("http://", "https://")):

La funzione _base usa l'indirizzo configurato dall'utente, anche se non locale.

L'interfaccia esclude l'avviso privacy quando in_rete è falso:

JavaScript
if (!info || !info.in_rete || (S.stato.impostazioni.ai_privacy_ok || {})[servizio]) return procedi();

Pertanto il programma consente un servizio Ollama remoto, ma lo presenta come locale, senza la corrispondente informativa sull'invio esterno dei documenti.

Non ho trasmesso documenti a un server esterno per dimostrare il difetto: è sufficiente seguire il flusso dell'indirizzo nel codice.

Correzione conservativa per la v1: limitare Ollama al loopback.

Python
Esegui
from urllib.parse import urlsplit

def valida_ollama_url(url):
p = urlsplit(url)

if (
p.scheme not in ("http", "https")
or p.hostname not in (
"127.0.0.1", "localhost", "::1"
)
or p.username is not None
or p.password is not None
):
raise ErroreDominio(
"Ollama deve essere in esecuzione "
"sul computer locale."
)
return url

La verifica deve essere applicata anche immediatamente prima della richiesta HTTP. Occorre inoltre impedire che eventuali reindirizzamenti HTTP trasferiscano il contenuto verso destinazioni non autorizzate.

Se il committente desidera supportare Ollama remoto, va modificata esplicitamente la classificazione del servizio e applicato lo stesso percorso informativo dei provider cloud.

R10 — Esportazione di testo come formula Excel
Alta · Riprodotto

File: tutorprova/esporta.py
Funzione: scadenzario_xlsx.

Citazione:

Python
Esegui
c = ws.cell(r, j, v)

I dati testuali provenienti dai compiti, inclusi quelli generati dall'AI, vengono assegnati direttamente alle celle.

Ho creato un compito con titolo:

Testo normale
=1+1

Ho esportato il file XLSX e l'ho riaperto mediante openpyxl.

Risultato effettivo:

Testo normale
valore: =1+1
data_type: f

La cella contiene una formula, non una stringa.

L'esportazione non preserva fedelmente il contenuto testuale e introduce un rischio evitabile di interpretazione di input non fidato come istruzione del foglio elettronico.

Correzione:

Python
Esegui
def cella_dato(ws, riga, colonna, valore):
c = ws.cell(riga, colonna)

if isinstance(valore, str):
c.value = valore
c.data_type = "s"
else:
c.value = valore

return c

Applicare la stessa regola anche ai fogli «Punti aperti» e alle altre celle che ricevono testo non fidato.

Test di regressione:

Python
Esegui
assert cella.value == "=1+1"
assert cella.data_type == "s"
R11 — Una percentuale non valida viene trasformata in orario intero
Alta · Riprodotto

File: tutorprova/dominio.py
Funzione: crea_percorso.

Citazione:

Python
Esegui
perc = int(dati.get("percentuale_orario") or 100)

Se viene passato il numero intero 0, il programma lo sostituisce con 100 prima della verifica del campo.

Risultato effettivo della creazione:

Testo normale
percentuale_orario richiesta: 0
percentuale_orario registrata: 100

Il rifiuto previsto non avviene.

La gestione è inoltre incoerente con aggiorna_percorso, dove il valore zero viene sottoposto direttamente al controllo dell'intervallo.

Correzione:

Python
Esegui
valore = dati.get("percentuale_orario", 100)

try:
if isinstance(valore, bool):
raise ValueError

perc = int(valore)

if float(valore) != perc:
raise ValueError

except (TypeError, ValueError, OverflowError):
raise ErroreDominio(
"La percentuale deve essere un numero intero."
)

if not 1 <= perc <= 100:
raise ErroreDominio(
"La percentuale deve essere tra 1 e 100."
)

La stessa funzione di validazione deve essere riutilizzata durante modifica e importazione.

R12 — Le sei ore degli incontri diventano una soglia minima
Alta

File: modello_nazionale.py, dominio.py, static/app.js.

Il modello riporta correttamente:

Python
Esegui
"regola": "di norma non superano 6 ore complessive"

Il contatore, invece, applica indistintamente a tutte le categorie:

Python
Esegui
"sotto_soglia": fatte < info["ore"]

L'interfaccia mostra:

JavaScript
`Mancano ${fmt(c.soglia - c.ore)} ore alla soglia.`

L'art. 7, comma 2, stabilisce un monte ore ordinariamente non superiore a sei. Non introduce una soglia minima inderogabile per questa categoria.
ufficioscolasticoregionalelazio.it

Il dato normativo iniziale è corretto, ma la sua applicazione è errata.

Correzione: attribuire alle categorie una tipologia distinta di obiettivo.

Python
Esegui
REGOLE_ORE = {
"incontri": "massimo_ordinario",
"laboratori": "durata_prevista",
"peer_to_peer": "minimo",
"online": "durata_prevista",
}

Per gli incontri, confrontare le ore registrate con il monte ore effettivamente comunicato dall'organizzazione territoriale. In assenza di tale dato mostrare il valore ordinario come informativo, non come requisito minimo certificato.

R13 — La citazione non viene ricontrollata al momento dell'approvazione
Media

File: tutorprova/ai/proposte.py
Funzioni: crea, _fonte, approva.

Citazione:

Python
Esegui
if p["verifica_citazione"] != "trovata":
fonte += " " + MARCATORE_NON_VERIFICATA

Il valore utilizzato è quello memorizzato quando è stata creata la proposta.

Un documento può essere eliminato dopo la generazione della proposta ma prima della sua approvazione.

In quel caso _fonte può produrre il testo:

Python
Esegui
nome = doc["nome_originale"] if doc else "documento non identificato"

senza aggiungere il contrassegno se il precedente esito era trovata.

Riproduzione proposta: generare una proposta verificata, eliminare il documento e approvare la proposta ancora pendente.

Correzione:

Python
Esegui
esito, nota = verifica_citazione(
a, p["percorso_id"], p["citazione"]
)

p["verifica_citazione"] = esito

Ripetere la verifica dentro la transazione di approvazione e aggiornare coerentemente l'esito persistente. Per le risposte con citazioni multiple applicare la verifica a tutte le citazioni.

R14 — Paginazione artificiale dei DOCX
Media

File: tutorprova/documenti.py
Funzioni: _estrai_docx, _copertura_da_righe.

Citazione:

Python
Esegui
return ["\n".join(righe)], None, []

seguita da:

Python
Esegui
elif ext in _SENZA_PAGINE_FISSE:
totali = 1

Tutto il testo di un DOCX viene trattato come un'unica pagina logica.

La scelta è comprensibile dal punto di vista tecnico, ma diventa un difetto quando la pagina logica viene utilizzata come riferimento documentale o come misura equivalente alla paginazione fisica.

Lo stesso test dichiara:

Python
Esegui
assert doc["pagine_totali"] == 1 and doc["pagine_estratte"] == 1

Un DOCX di 30 pagine può quindi risultare rappresentato come una sola pagina logica.

Correzione: distinguere esplicitamente i due concetti.

Python
Esegui
{
"tipo_riferimento": "blocco_testuale",
"blocchi_totali": 1,
"blocchi_estratti": 1,
"pagine_totali": None,
}

Usare per questi documenti riferimenti come «blocco testuale 1» anziché «pagina 1». Se occorre la paginazione fisica, serve una conversione controllata in PDF o un altro meccanismo verificabile.

R15 — I riferimenti alle evidenze di sviluppo non sono risolvibili nel pacchetto
Media

File: tutorprova/ai/servizi.py, docs/DECISIONI.md.

Citazione:

Python
Esegui
Formati verificati sulle pagine ufficiali dei produttori (vedi LAVORI/W1C_ai/ESITO.md).

Il file citato non compare tra i 51 file dell'archivio.

In DECISIONI.md sono citati anche i rispettivi BLOCCHI.md dei subagenti, non identificati completamente né allegati.

Non sto concludendo che questi documenti non esistano nel repository dell'autore. Concludo che non sono verificabili nell'artefatto sottoposto ad audit, in violazione del requisito F4 per il pacchetto consegnato.

Correzione: includere una versione delle evidenze in docs/EVIDENZE_API.md, con URL, data di verifica, parametri utilizzati ed eventuali limiti.

Aggiornare i riferimenti:

Python
Esegui
# Verifiche API: docs/EVIDENZE_API.md
R16 — Il blocco di istanza unica non è atomicamente acquisito
Media · Analisi statica

File: tutorprova/avvio.py
Funzioni: _esegui, scrivi_blocco.

Citazione:

Python
Esegui
esistente = istanza_attiva()

seguita, dopo il controllo, da:

Python
Esegui
istanza = avvia_server(args.porta)
scrivi_blocco(istanza.porta)

Due processi avviati quasi contemporaneamente possono entrambi verificare l'assenza del blocco prima che uno dei due lo scriva.

os.replace rende atomica la sostituzione del file, non l'acquisizione esclusiva del diritto di avviare il programma.

Il controesempio deriva dalla sequenza delle operazioni. Non ho riprodotto il doppio avvio reale, perché Waitress è assente nell'ambiente.

Correzione di principio:

Python
Esegui
fd = os.open(
percorso_blocco(),
os.O_CREAT | os.O_EXCL | os.O_WRONLY,
0o600,
)

L'acquisizione deve precedere l'avvio del server. Occorre gestire separatamente la fase di inizializzazione, il processo proprietario e l'eventuale blocco orfano.

La correzione definitiva richiede un test simultaneo multiprocesso, non soltanto l'avvio sequenziale di una seconda istanza.

R17 — Il server può risultare attivo senza le rotte applicative
Media

File: tutorprova/server.py
Funzione: create_app.

Citazione:

Python
Esegui
try:
from .rotte import registra
except ImportError:
registra = None
if registra:
registra(app)

L'eccezione viene soppressa anche quando è provocata da una dipendenza mancante all'interno di rotte.py.

Il server può continuare a rispondere alla rotta /api/salute senza aver registrato le funzionalità applicative.

Il rischio è particolarmente rilevante perché l'autotest dell'eseguibile utilizza la risposta del server come condizione di successo.

Correzione:

Python
Esegui
from .rotte import registra

registra(app)

Un errore di importazione deve impedire l'avvio e generare il messaggio previsto dal gestore generale di avvio.

L'autotest dovrebbe verificare almeno /api/salute, /api/stato e la disponibilità delle risorse statiche.

R18 — Convenzioni organizzative presentate come prescrizioni normative
Media

File: tutorprova/modello_nazionale.py.

Citazioni:

Python
Esegui
_c("N04", "avvio", "Leggere PTOF, RAV e regolamenti d'istituto", "neoassunto", f"{FONTE_DM} art. 4 c. 3",
Python
Esegui
_c("N05", "avvio", "Leggere il Codice di comportamento dei dipendenti pubblici", "neoassunto",
f"{FONTE_DM} art. 4 c. 1 lett. d", ...)

L'art. 4, comma 3, prescrive la disponibilità di determinati documenti e la predisposizione della programmazione annuale. La lettera d del comma 1 riguarda l'osservanza dei doveri del dipendente pubblico.

I compiti di lettura sono ragionevoli strumenti organizzativi, ma non sono formulati dal decreto come autonomi adempimenti documentali.
ufficioscolasticoregionalelazio.it

Anche N02 introduce un primo incontro di accoglienza e un calendario, che rappresentano una modalità pratica di attuazione delle funzioni del tutor.

Correzione: introdurre un campo di classificazione esplicito, per esempio:

Python
Esegui
"natura_compito": "raccomandazione_organizzativa"

e una fonte formulata come:

Python
Esegui
"Convenzione organizzativa del programma; "
"collegata al DM 226/2022 art. 4 c. 1 lett. d"

Non è necessario eliminare questi compiti. È necessario non confonderli con obblighi direttamente prescritti.

R19 — Riferimento a una funzione inesistente
Bassa · Difetto oggettivo

File: docs/CRITERI_ACCETTAZIONE.md
Criterio: C03.

Citazione:

Testo normale
rimuovere la validazione in dominio.valida_compito

La funzione effettiva si chiama:

Python
Esegui
def valida_definizione(d: dict) -> dict:

Correzione: sostituire dominio.valida_compito con dominio.valida_definizione.

L'impatto operativo è limitato, ma si tratta di un riferimento interno oggettivamente non risolvibile.

R20 — Nome dell'applicazione duplicato
Bassa · Difetto oggettivo

File: tutorprova/__init__.py, static/index.html, README.md.

Citazione:

Python
Esegui
APP_NAME è provvisorio ed è l'unico punto in cui compare il nome del programma (D-008).

Contemporaneamente, index.html contiene:

HTML
<title>Tutor &amp; Prova</title>

e README.md riporta il nome nel titolo.

La decisione D-008 non è integralmente attuata.

Per il titolo runtime:

JavaScript
document.title = S.stato.app;

Il valore deve naturalmente corrispondere al campo effettivamente restituito dall'API.

Per la documentazione statica, è sufficiente chiarire che la centralizzazione riguarda il codice eseguibile e non necessariamente le intestazioni editoriali.

4.3 Preferenze migliorabili, escluse dal voto

Non vengono conteggiate come difetti:

adottare annotazioni di tipo più estese;

utilizzare uno strumento automatico di analisi statica;

preferire un validatore JSON Schema alla validazione manuale;

utilizzare un sistema di migrazioni SQLite dedicato;

suddividere app.js in moduli più piccoli;

adottare un framework JavaScript.

Sono possibili scelte architetturali future, non violazioni dimostrate dei requisiti della v1.

5. Verifica dei criteri di contenuto

Legenda:

C = conformità riscontrata nel perimetro verificato;

NC = non conformità;

P = conformità parziale;

NV = non verificato sperimentalmente.

5.1 Criteri C01–C35

Criterio

Esito

Evidenza

C01 — Ore nazionali

C

Quattro categorie e valori corretti. Test eseguito. Distinguere il difetto applicativo R12.

C02 — Fonte dei compiti

C

Tutti i 24 compiti hanno riferimenti non vuoti. Correttezza normativa distinta in A1.

C03 — Natura della scadenza

C

Validazione in valida_definizione e vincolo SQLite. Test superati.

C04 — Bilancio iniziale

C

Calcolo D-016 e conservazione delle date documentate verificati.

C05 — Proprietà degli stati

P

Controllo presente nel dominio e utilizzato dall'API; fusione difettosa R07.

C06 — Proprietà delle definizioni

C

modifica_compito controlla il creatore. Test di dominio superato.

C07 — Stato complessivo

C

Implementazione coerente con la tabella del contratto.

C08 — Contatore ore

P

Somme e avvisi implementati; interpretazione incontri errata, R12.

C09 — Proprietà delle ore

C

Controlli di categoria e ruolo presenti in dominio e scambio.

C10 — Soglie giorni

P

Formula proporzionale corretta; validazione percentuale difettosa R11.

C11 — Originale intatto

C

Copia e verifica SHA-256; test superati.

C12 — Copertura documenti

P

PDF verificato; pagina artificiale DOCX R14.

C13 — Checklist bloccante

NC

Aggiramento riprodotto, R05–R06.

C14 — Hash alterato

C

Verifica hash e rifiuto prima della fusione; test superato.

C15 — Idempotenza

C

Controlli di revisione e test superato nel caso previsto.

C16 — Commutatività

C

Test delle due sequenze di scambio superato; non prova tutte le sequenze concorrenti possibili.

C17 — Protezione dati propri

C

Controlli di autore, ruolo e revisione. Test superati.

C18 — Scrittura atomica

C

File temporaneo e sostituzione; test superati.

C19 — XLSX

P

Struttura, colonne e colori presenti; testo interpretato come formula R10.

C20 — ICS

C

Eventi con scadenza, esclusione delle date nulle, test superati.

C21 — Backup

P

Round-trip dei dati valido; importazione non completamente validata R08.

C22 — Approvazione individuale

C

Creazione di dati definitiva nella funzione approva.

C23 — Verifica citazione

P

Riscontro testuale implementato; esito non rivalutato all'approvazione R13.

C24 — Contrassegno

P

Contrassegno presente ma non sempre aggiornato; incoerenza della natura R02.

C25 — Subagente inesistente

C

valida_piano precede l'esecuzione dei passi.

C26 — Provider AI

C

Adattatori verificati staticamente e tramite suite parziale con server finti.

C27 — Ponte

C

Istruzioni, schema, copertura e validazione JSON presenti.

C28 — AI spenta

C

Default falso e richiedi_ai_attiva prima delle chiamate.

C29 — Chiavi API

P

Meccanismo portachiavi/memoria presente; verifica completa del backend non conclusa.

C30 — Sicurezza HTTP locale

P

Binding, Host, Origin e intestazione presenti. Server reale non avviato.

C31 — Interazione UI

NV

Controlli e motivazioni presenti nel sorgente; Playwright non eseguibile integralmente.

C32 — Primo avvio

NC

Flusso implementato, ma completamento illegittimo possibile, R05.

C33 — Suite Windows/macOS

NV

Workflow disponibile; manca evidenza indipendente riferita a 405ffc7.

C34 — Eseguibili

NV

Workflow e autotest presenti; build non riprodotta. R17 indebolisce l'autotest.

C35 — Collaudo umano

NV

Limite già dichiarato dall'autore, non nuovo rilievo.

Gli esiti positivi sono limitati alle proprietà effettivamente osservate e non costituiscono una validazione di tutti i possibili input.

5.2 Invarianti I1–I9

Invariante

Esito

Motivazione

I1 — Natura delle date

C formale

Data e natura non possono essere incoerenti quanto alla nullità. R02 viola invece la correttezza semantica della natura.

I2 — Fonte obbligatoria

C

Presente controllo applicativo e SQL.

I3 — Proprietà degli stati

NC

Violazione riprodotta nella fusione, R07.

I4 — Proprietà delle definizioni

C

Controllo del creatore nei flussi ordinari.

I5 — Proprietà delle attività

P

Controlli nei flussi ordinari; ripristino diretto non equivalente, R08.

I6 — Proposte AI

P

Approvazione individuale implementata; verifica persistente da correggere, R13.

I7 — Originali intatti

P

Caricamento verificato positivamente; percorsi dei documenti ripristinati da proteggere, R08.

I8 — Integrità dello scambio

C

Controllo dello schema, percorso, hash e transazione nei casi provati.

I9 — Fusione

C

Test di idempotenza e convergenza superati nei casi inclusi nella suite.

Un'invariante deve essere applicabile anche ai dati provenienti da ripristino, sincronizzazione e importazione, salvo esplicita diversa definizione contrattuale.

5.3 Criteri aggiuntivi A1–A6

Criterio

Esito

Evidenza

A1 — Conformità DM

NC

R01, R03, R04, R12, R18

A2 — Assenza dati specifici annuali

C sostanziale

Nessuna scadenza annuale operativa fissa nel modello nazionale. Presenti esempi di formato e date illustrative, non dati effettivi.

A3 — Sicurezza locale

P

Difese HTTP presenti; R09, R16 e verifica runtime incompleta.

A4 — Rifiuti leggibili

NC

R11 accetta silenziosamente un dato invalido; R17 sopprime un errore di importazione.

A5 — Approvazione e citazioni

P

Approvazione individuale presente; R02 e R13.

A6 — Capacità discriminante dei test

NC

R06 e controesempi non contemplati, illustrati al §8.

6. Verifica dei criteri di forma F1–F5

Criterio

Misura o riscontro

Esito

F1 — Italiano e residui

HTML con lang="it", etichette applicative in italiano; nessun residuo di template visibile accertato staticamente

Parziale, resa runtime non verificata

F2 — Risorse esterne

Nessun riferimento HTTP a script, CSS o font esterni nei tre file statici

Conforme

F3 — Spiegazioni dei controlli disabilitati

Motivazioni presenti per stato, modifica, checklist, sincronizzazione e verifica cartella

Parziale, verifica grafica non eseguita

F4 — Riferimenti interni

Almeno un percorso documentale non disponibile e un simbolo inesistente

Non conforme, R15 e R19

F5 — Codice morto o duplicato

Nome duplicato; gestione provvisoria dell'importazione delle rotte rimasta nel codice

Parziale, R17 e R20

6.1 Risorse esterne

Il file HTML contiene:

HTML
<link rel="stylesheet" href="/static/stile.css">
<script src="/static/app.js"></script>

Entrambi i riferimenti risolvono nell'archivio.

Il CSS utilizza font di sistema. Non sono stati individuati CDN o font remoti.

F2 riguarda le risorse dell'interfaccia: non deve essere confuso con le comunicazioni AI facoltative.

6.2 Resa grafica

Non è stato possibile verificare direttamente:

testi sovrapposti;

elementi tagliati;

overflow effettivo dei componenti;

disposizione a diverse risoluzioni;

comportamento dei dialoghi nel browser.

I test Playwright utilizzano un viewport di 1400 × 1000 pixel. Anche qualora fossero integralmente verdi, questo non dimostrerebbe l'assenza di difetti a tutte le risoluzioni.

Non attribuisco un rilievo grafico oggettivo senza aver osservato il difetto.

7. Verifica delle fonti dal vivo
7.1 DM 226 del 16 agosto 2022

La fonte normativa è stata aperta durante questo audit, consultando il PDF pubblicato dall'Ufficio scolastico regionale per il Lazio, inclusa la resa grafica delle pagine contenenti gli articoli centrali.

Fonte primaria: DM 226/2022 — testo integrale, USR Lazio.
ufficioscolasticoregionalelazio.it

Confronto delle regole generali

Regola nel codice

Riferimento

Esito

Almeno 50 ore

Art. 1, c. 5

Corretto

Quattro fasi formative

Art. 6, c. 1

Corretto

Incontri: 6 ore

Art. 7, c. 2

Corretto nel modello, errato come soglia minima

Laboratori: 12 ore

Art. 8, cc. 2–3

Corretto

Peer to peer: almeno 12 ore

Art. 9, c. 2

Corretto

Online: 20 ore

Art. 10, c. 2

Corretto

180 giorni di servizio

Art. 3, c. 1

Corretto come soglia

120 giorni didattici

Art. 3, c. 1

Corretto come soglia

Riduzione proporzionale

Art. 3, c. 4

Corretta

Arrotondamento per eccesso

D-012

Convenzione prudenziale dichiarata

Massimo tre neoassunti

Art. 12, c. 1

Incompleto: manca la deroga

Bilancio entro il secondo mese

Art. 5, c. 2

Corretto

Termine del 31 agosto

Art. 14, c. 6

Corretto all'istanziamento, non all'aggiornamento

ufficioscolasticoregionalelazio.it
+5
Confronto dei singoli compiti N01–N24

Compito

Fonte dichiarata

Riscontro

N01 — Designazione tutor

Art. 12, c. 1

Conforme

N02 — Incontro di accoglienza

Art. 12, c. 4

Modalità organizzativa, non adempimento autonomo

N03 — Disponibilità documenti

Art. 4, c. 3

Conforme

N04 — Lettura documenti

Art. 4, c. 3

Interpretazione organizzativa

N05 — Lettura Codice comportamento

Art. 4, c. 1, lett. d

Interpretazione organizzativa

N06 — Bilancio iniziale

Art. 5, cc. 1–2

Conforme

N07 — Collaborazione tutor

Art. 5, c. 2

Sostanza corretta; collaborazione esplicitata soprattutto al c. 1

N08 — Programmazione annuale

Art. 4, c. 3

Conforme

N09 — Patto professionale

Art. 5, c. 3

Conforme

N10 — Consultazione tutor

Art. 5, c. 3

Conforme

N11 — Progettazione osservazioni

Art. 9, c. 1

Sostanza corretta; riferimento più preciso al c. 2

N12 — Osservazioni reciproche

Art. 9, c. 2

Conforme

N13 — Relazione peer to peer

Art. 9, cc. 1–2

Conforme

N14 — Visita dirigente

Art. 15, c. 5

Conforme

N15 — Incontri plenari

Art. 7

Conforme nel modello; R12 nel contatore

N16 — Laboratori

Art. 8, cc. 2–3

Conforme

N17 — Formazione INDIRE

Art. 10, c. 2

Sostanza conforme, riferimento estendibile al c. 1

N18 — Portfolio

Art. 11, c. 1

Conforme

N19 — Bilancio finale

Art. 5, c. 4

Conforme

N20 — Istruttoria tutor

Art. 13, c. 3

Conforme; integrare c. 4 per la presentazione

N21 — Consegna portfolio

Art. 13, c. 2

Conforme

N22 — Giorni di servizio

Art. 3

Conforme come soglie; R01 nel conteggio

N23 — Colloquio e test

Art. 13, cc. 1–3

Distinguere colloquio e test contestuale

N24 — Provvedimento

Art. 14, c. 6

Conforme all'atto della creazione; R03

ufficioscolasticoregionalelazio.it
+6

Per N23 suggerisco una denominazione più precisa:

Testo normale
Colloquio e contestuale svolgimento del test finale

La disciplina del DM distingue infatti il colloquio dalla specifica verifica delle competenze.

Le imprecisioni di riferimento dei compiti sono ricomprese nella rimediazione normativa R18, anziché moltiplicare il numero dei rilievi.

7.2 Verifica dei modelli AI

I nomi dei modelli proposti sono stati verificati con fonti dei rispettivi produttori. Non ho utilizzato la conoscenza addestrata per dichiararli inesistenti o superati.

Provider

Modello nel codice

Riscontro

OpenAI

gpt-6-luna

Esistente, confermato

Anthropic

claude-haiku-5-5

Esistente, confermato

Gemini

gemini-3.8-flash

Presente nella documentazione ufficiale indicizzata

Ollama

llama3.1

Presente nel catalogo ufficiale

OpenAI API
+3
7.3 Verifica delle API

Provider

Endpoint

Esito documentale

OpenAI

/v1/chat/completions

Coerente con la documentazione

Anthropic

/v1/messages

Coerente; versione dell'header da riesaminare

Gemini

/v1beta/models/...:generateContent

Coerente con la documentazione recuperata

Ollama

/api/chat

Coerente, inclusi format e stream

OpenAI

Pagine effettivamente aperte:

GPT-6 Luna — scheda del modello

Chat Completions — API Reference

Il modello supporta l'endpoint utilizzato. La struttura della richiesta e il campo di risposta adottati dal codice non presentano incompatibilità documentali accertate.
OpenAI API
+1

Anthropic

Pagine effettivamente aperte:

Claude Haiku 5.5

Messages API

Ho riscontrato che l'esempio corrente della reference utilizza l'intestazione:

Testo normale
anthropic-version: 2026-10-21

Il programma mantiene invece:

Python
Esegui
ANTHROPIC_VERSION = "2023-06-01"
Claude API Reference
+1

Ciò rende opportuno aggiornare la motivazione D-019. Non dimostra, da solo, che la precedente versione non sia più supportata. Non classifico quindi l'header come incompatibilità certa senza una verifica più specifica o una richiesta reale.

Gemini

Pagina effettivamente aperta:

Generate Content — API Reference.

La ricerca ufficiale ha inoltre restituito il modello gemini-3.8-flash e la relativa pagina dei prezzi.
aistudio.google.com
+2

Una pagina secondaria di approfondimento sul modello non è stata recuperabile direttamente dopo il reindirizzamento. L'esistenza del modello è comunque supportata dai risultati ufficiali.

La disponibilità del piano gratuito per uno specifico account non è stata verificata.

Ollama

Pagina effettivamente aperta:

Generate a chat message.

Sono documentati l'endpoint adottato, la modalità JSON, la disabilitazione dello streaming e il contenuto del messaggio restituito.
Ollama
+1

Il problema R09 riguarda la destinazione configurabile della richiesta, non l'API di Ollama.

7.4 Limiti della verifica esterna

Non sono state eseguite richieste reali a servizi AI a pagamento o con credenziali personali. Tale limite era già dichiarato dall'autore.

Non considero verificati integralmente tutti gli ulteriori riferimenti tecnici presenti nei commenti, come quelli alle API delle librerie di packaging, agli aspetti di paginazione dei documenti e al formato RFC 5545. La verifica esterna svolta è stata concentrata sul DM e sulle quattro API AI richieste esplicitamente.

8. Verifica delle parti attive e capacità discriminante
8.1 Tentativo di esecuzione della suite integrale

Comando realmente eseguito dalla radice estratta:

Bash
python -m pytest -q

Risultato finale:


[output truncated at 50000 of 65544 characters. Pass a larger max_chars (default 50000) to see more, or use read_page with a ref_id to focus on a smaller section.]