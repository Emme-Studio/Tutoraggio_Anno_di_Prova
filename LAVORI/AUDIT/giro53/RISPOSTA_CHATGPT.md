Audit avversariale n. 53 — Tutor & Prova

Data: 3 dicembre 2026
Commit dichiarato: 91e77d8 — ramo sviluppo
Contratto dei dati: v27
Oggetto: codice applicativo, sicurezza locale, interfaccia, normativa, test automatici e documentazione.

Verifica preliminare obbligatoria — integrità dell'artefatto

Ho letto il file di contesto, calcolato l'impronta SHA-256 dell'archivio ricevuto ed estratto il pacchetto in un ambiente separato.

Integrità verificata
File presenti e attesi
273/273
Impronte individuali corrispondenti
273/273
Dimensione effettiva

2.156.481 byte

File mancanti o aggiuntivi

0

SHA-256 calcolato sull'archivio originale

0d5f6f13e384c6c0151420ed4da78ded6663e07b5cee06d3b01ad002eae698cf

Coincidenza esatta con l'inventario dichiarato.

Controllo degli ancoraggi del §2-bis

Il confronto è stato effettuato su tutti i 273 file, non soltanto sui cinque punti minimi richiesti. Coincidono anche l'ordine dei file e il numero di righe, applicando la convenzione di conteggio utilizzata dal generatore del pacchetto.

N.

File di ancoraggio

Righe

SHA-256, primi 16 caratteri

Esito

1

LAVORI/AUDIT/ELENCO_CRITICI.md

22

31169612d48d7eb5

OK

168

LAVORI/W2_rotte_interfaccia/prove.json

55

710337dd59f103b5

OK

169

tutorprova/__init__.py

10

5c70b3c4f0582a2b

OK

190

tutorprova/static/stile.css

64

c09e3ddc9ba5f21f

OK

191

tests/conftest.py

63

5e9826b0fb5c5ada

OK

243

tests/test_ui.py

2565

3cba89d9685c4c67

OK

244

docs/COLLAUDO_LIVELLO_C.md

118

6b287ce131df7a0d

OK

259

docs/schermate/18_impostazioni.jpg

Binario

5c3c67a1fcf3d517

OK

273

README.md

11

746e106bcb853236

OK

Nota metodologica: al primo conteggio delle righe ho ottenuto una differenza dovuta al metodo splitlines(). Ho quindi controllato direttamente strumenti/pacchetto_audit.py, che definisce il conteggio come count("\n") + 1. Ripetendo il confronto con questa convenzione, tutte le misure coincidono.

Non sussistono motivi per interrompere l'audit per difformità dell'artefatto. L'identità dei file rispetto all'inventario è verificata; l'appartenenza al commit Git dichiarato non è invece verificabile indipendentemente in assenza della storia del repository.

1. Verdetto sintetico

Voto indicativo: 8,5/10, limitatamente alle verifiche effettivamente svolte.

Giudizio di idoneità: non ancora favorevole alla pubblicazione definitiva. Non ho riscontrato, nelle parti controllate, difetti di gravità critica o alta; ho tuttavia riprodotto cinque difetti oggettivi, tre medi e due bassi.

Bloccanti / Critici
0
Alti
0
Medi
3
Bassi — oggettivi
2

Le criticità riguardano soprattutto l'identificazione dell'istanza locale, il trattamento di configurazioni non valide e la corrispondenza fra i messaggi diagnostici e le operazioni realmente eseguite.

Riserva sull'estensione dell'audit: non attribuisco valore certificativo a questo voto. L'ambiente non ha consentito l'esecuzione integrale della suite e non ho completato tutte le verifiche semantiche e dinamiche necessarie per certificare ogni invariante. Non considero queste limitazioni dell'audit come difetti dell'artefatto.

2. Problemi strutturali

Il pattern prevalente è la validazione parziale al confine fra componenti.

In particolare:

Un indirizzo viene considerato valido dal validatore, ma successivamente rifiutato dalla libreria HTTP.

Una risposta HTTP formalmente positiva viene interpretata come prova dell'identità del programma, senza verificarne l'identità.

Un valore viene accettato dalla scrittura delle impostazioni, ma scartato dalla successiva lettura.

Un messaggio diagnostico viene ricostruito usando la configurazione corrente anziché quella utilizzata dall'operazione fallita.

È significativo che alcuni di questi problemi emergano in funzioni già interessate da precedenti rimediazioni. Non dimostrano che le rimediazioni precedenti siano inutili: dimostrano che le classi di input e le proprietà da verificare devono essere definite in termini più generali.

3. Tabella delle criticità

ID

Gravità

Difetto

File principale

G53-01

Media

Indirizzi Ollama malformati accettati dalla validazione

ai/servizi.py

G53-02

Bassa — oggettiva

Diagnosi di connessione basata su impostazioni diverse da quelle della richiesta

ai/servizi.py

G53-03

Bassa — oggettiva

Modello AI del servizio ponte accettato, salvato e poi scartato

rotte.py, config.py

G53-04

Media

Un servizio HTTP estraneo può essere riconosciuto come istanza di Tutor & Prova

avvio.py, tests/test_avvio.py

G53-05

Media

File di blocco con porta numericamente non rappresentabile provoca un errore di avvio

avvio.py

Tutti e cinque sono difetti oggettivi. Non ho incluso preferenze estetiche o modifiche funzionali discrezionali nel bilancio.

G53-01 — La validazione dell'indirizzo Ollama non garantisce un URI utilizzabile

Gravità: Media.

File: tutorprova/ai/servizi.py, righe 87–103, funzione url_locale.

Codice letterale:

Python
Esegui
if not url or any(ch.isspace() for ch in url) or "?" in url or "#" in url:
return False
try:
parti = urlsplit(url)
porta = parti.port
return (parti.scheme in ("http", "https") and (parti.hostname or "") in HOST_LOCALI
and porta != 0 and not parti.netloc.endswith(":")
and parti.username is None and parti.password is None)
except ValueError:
return False

La funzione controlla correttamente host, porta, credenziali, query e frammento, ma non la validità sintattica del percorso dell'URI.

Riproduzione effettivamente eseguita:

Indirizzo

url_locale()

http://localhost:11434/é

True

http://localhost:11434/%ZZ

True

http://localhost:11434/a\b

True

Per il primo indirizzo ho eseguito anche _post(). Il risultato è stato:

Ollama: la richiesta non si può costruire (intestazioni o indirizzo non validi). Controlla la chiave e le impostazioni dell'assistente.

L'indirizzo passa quindi il controllo preventivo, ma non è utilizzabile dalla funzione che deve effettuare la richiesta.

Non contesto la scelta di consentire un prefisso di percorso, esplicitamente ammessa nella rimediazione del giro 52. Contesto l'accettazione di prefissi sintatticamente non validi. La grammatica degli URI e delle sequenze percent-encoded è disciplinata dalla RFC 3986, consultata dal vivo.
RFC Editor

Correzione concreta: validare anche i caratteri del percorso e le sequenze percent-encoded, conservando il supporto ai prefissi validi. Codice al §11.

G53-02 — La diagnosi di errore può descrivere una richiesta diversa da quella eseguita

Gravità: Bassa — difetto oggettivo, non preferenza.

File: tutorprova/ai/servizi.py, righe 181–203, funzioni _post e _non_raggiungibile.

Codice letterale:

Python
Esegui
except urllib.error.URLError as e:
if isinstance(e.reason, (TimeoutError, socket.timeout)):
raise ErroreDominio(f"{nome}: tempo scaduto ({TIMEOUT} secondi) senza risposta. Riprova.", 504)
_non_raggiungibile(servizio)
Python
Esegui
def _non_raggiungibile(servizio: str):
if servizio == "ollama":
raise ErroreDominio(f"Ollama non risulta avviato su {_base('ollama')}. Avvialo e riprova.", 502)

La funzione _base() legge nuovamente le impostazioni. Se queste sono cambiate nel frattempo, il messaggio può riferirsi a un indirizzo differente o persino dichiarare che nessuna richiesta è stata inviata.

Riproduzione effettivamente eseguita, mediante sostituzione controllata della funzione di trasporto:

Indirizzo iniziale http://127.0.0.1:11434.

_post() costruisce la richiesta verso /api/chat.

Il trasporto simulato modifica la configurazione, impostando un indirizzo vuoto.

Il trasporto genera URLError.

_non_raggiungibile() rilegge l'indirizzo.

Output registrato:

Testo normale
REQUEST http://127.0.0.1:11434/api/chat

Seguito dal messaggio:

Controlla indirizzo e porta nelle impostazioni; nessuna richiesta è stata inviata.

È una diagnosi incoerente con il percorso di esecuzione. Il trasporto era già stato invocato; il programma non può attestare retroattivamente che non sia partita una richiesta.

Inoltre, un errore di connessione non implica necessariamente che il processo Ollama sia spento: può dipendere, per esempio, da problemi TLS.

Correzione: passare alla funzione diagnostica l'URL effettivo della richiesta e usare una descrizione neutra di irraggiungibilità.

G53-03 — Le impostazioni del ponte non rispettano la simmetria scrittura/lettura

Gravità: Bassa — difetto oggettivo, non preferenza.

File: tutorprova/rotte.py, righe 495–509; tutorprova/config.py, funzione _valore_salvato.

Codice letterale della rotta:

Python
Esegui
ids_servizi = {s["id"] for s in SERVIZI_AI}
Python
Esegui
for serv, v in (d.get("ai_modello") or {}).items():
if serv not in ids_servizi:
raise ErroreDominio("Il nome del modello deve essere un testo, per un servizio esistente.")

ids_servizi comprende anche ponte, benché il ponte non abbia alcun modello configurabile.

La lettura adotta invece una regola più restrittiva:

Python
Esegui
modelli = dict(predefinito)
for servizio, nome in valore.items():
if servizio in modelli and isinstance(nome, str):

Prova effettivamente eseguita sul livello di configurazione:

Python
Esegui
config.scrivi_impostazioni({
"ai_modello": {"ponte": "x"}
})

print(config.leggi_impostazioni()["ai_modello"])

La scrittura contiene "ponte": "x". La lettura non lo contiene.

Il comportamento della rotta è stato verificato staticamente; non ho eseguito la richiesta HTTP perché Flask non è disponibile nell'ambiente.

Il difetto viola la simmetria dichiarata dalla rimediazione G50-01: le regole di lettura devono essere le stesse della scrittura.

Correzione: per ai_modello, utilizzare l'insieme dei provider effettivi servizi.SERVIZI, mantenendo invece ids_servizi per il consenso privacy.

G53-04 — Falsa identificazione di un'istanza già attiva

Gravità: Media.

File: tutorprova/avvio.py, righe 100–118 e 329–337.

Codice letterale:

Python
Esegui
def risponde_salute(porta: int, timeout: float = 2.0) -> bool:
"""Vero se su 127.0.0.1:porta c'è un'istanza che risponde ok a /api/salute."""
try:
with urllib.request.urlopen(f"http://{HOST}:{porta}/api/salute", timeout=timeout) as r:
return json.loads(r.read().decode("utf-8")).get("ok") is True
except Exception:
return False

Il server reale mette già a disposizione informazioni identificative, in server.py:

Python
Esegui
@app.get("/api/salute")
def salute():
return jsonify(ok=True, app=APP_NAME, versione=APP_VERSION)

L'avvio, tuttavia, ignora app e versione.

Riproduzione eseguita: ho predisposto un file di blocco temporaneo e simulato una risposta HTTP con:

JSON
{
"ok": true,
"app": "finta",
"versione": "0"
}

Risultato effettivo:

Testo normale
FOREIGN 0
browser call('http://127.0.0.1:12345/')
start False

Il programma restituisce codice di uscita zero, apre l'indirizzo estraneo e non avvia il proprio server.

Il caso può verificarsi se una porta riportata da un blocco orfano viene riutilizzata da un'altra applicazione locale che espone un endpoint di salute compatibile.

Difetto correlato nel test automatico: tests/test_avvio.py, classe _SaluteFinta:

Python
Esegui
corpo = json.dumps({
"ok": True,
"app": "finta",
"versione": "0"
}).encode()

Il test test_blocco_valido_apre_solo_il_browser richiede precisamente che questa applicazione estranea sia riconosciuta come istanza valida.

Non si tratta soltanto di un caso mancante nella suite: il test esistente codifica il comportamento sbagliato come risultato atteso.

La medesima debolezza interessa autotest():

Python
Esegui
riga = f"AUTOTEST OK {dati.get('versione', APP_VERSION)}"

Se manca la versione nella risposta, l'autotest utilizza quella attesa come ripiego, anziché rilevare l'anomalia.

Correzione: controllare l'identità dell'applicazione e la presenza di una versione valida; nell'autotest controllare anche la coincidenza con APP_VERSION.

G53-05 — Il recupero da un file di blocco corrotto non è completo

Gravità: Media.

File: tutorprova/avvio.py, righe 109–113, funzione leggi_blocco.

Codice letterale:

Python
Esegui
def leggi_blocco() -> int | None:
try:
return int(json.loads(percorso_blocco().read_text(encoding="utf-8"))["porta"])
except (OSError, ValueError, KeyError, TypeError):
return None

Riproduzione effettivamente eseguita:

Python
Esegui
avvio.percorso_blocco().write_text(
'{"porta":1e309}',
encoding="utf-8"
)

avvio.leggi_blocco()

Esito:

Testo normale
OverflowError: cannot convert float infinity to integer

L'eccezione non è intercettata.

Il file corrotto non viene quindi trattato come blocco orfano. La procedura principale intercetta l'eccezione a un livello superiore, segnala un errore di avvio e termina. Finché il file rimane in quello stato, i tentativi successivi incontrano lo stesso problema.

La funzione accetta inoltre valori di tipo non conforme, quali booleani e numeri frazionari, convertendoli silenziosamente in interi.

Correzione: esigere un intero JSON effettivo, compreso fra 1 e 65535, senza conversioni coercitive.

4. Esame granulare file per file

L'elenco completo, rispettando esattamente l'ordine dei 273 ancoraggi del §2-bis, è disponibile come registro separato, in modo da renderlo consultabile anche indipendentemente dalla risposta.

Registro individuale dei 273 file — Audit 53⁠

Markdown · numero di ancoraggio, percorso, controllo eseguito, esito e riferimento ai rilievi

Nessun file è stato escluso dal controllo meccanico. Sono stati effettuati i seguenti controlli:

Controllo

File controllati

Errori

Identità SHA-256 e ancoraggi

273

0

Decodifica UTF-8

263

0

Analisi sintattica AST Python, incluso spec

75

0

Decodifica JSON

2

0

Decodifica YAML

2

0

Sintassi JavaScript con Node.js

1

0

Esecuzione schema SQL in SQLite in memoria

1

0

Integrità e apertura immagini JPEG

10

0

I controlli sono in parte sovrapposti: i numeri della tabella non vanno sommati.

Moduli applicativi — ancoraggi 169–190

N.

File

Esito dell'esame effettuato

169

__init__.py

Nessun rilievo nel controllo effettuato

170

__main__.py

Nessun rilievo nel controllo sintattico

171

ai/__init__.py

Nessun rilievo nel controllo sintattico

172

ai/chiavi.py

Nessun rilievo nella gestione esaminata delle chiavi

173

ai/coordinatore.py

Nessun rilievo nella validazione del piano e nella copertura

174

ai/ponte.py

Nessun rilievo nel controllo effettuato

175

ai/proposte.py

Nessun rilievo nei percorsi esaminati di approvazione e marcatura

176

ai/servizi.py

G53-01, G53-02

177

ai/subagenti.py

Nessun rilievo nel controllo effettuato

178

avvio.py

G53-04, G53-05

179

config.py

G53-03

180

db.py

Nessun rilievo nel controllo sintattico

181

documenti.py

Nessun rilievo nei percorsi verificati

182

dominio.py

Nessun rilievo nei percorsi verificati

183

esporta.py

Nessun rilievo nei percorsi verificati

184

modello_nazionale.py

Nessun rilievo normativo individuato rispetto al DM originale

185

rotte.py

G53-03

186

scambio.py

Nessun rilievo nei percorsi verificati

187

server.py

Nessun rilievo nei controlli statici esaminati

188

static/app.js

Nessun rilievo confermato; verifica asincrona incompleta

189

static/index.html

Nessun rilievo

190

static/stile.css

Nessun rilievo confermato; verifica grafica parziale

I file storici dei precedenti audit, gli incarichi dei subagenti e tutte le singole funzioni della suite non sono stati riletti integralmente nel merito. Il registro distingue esplicitamente questa limitazione.

Il requisito di revisione semantica integrale di tutti i file non può pertanto essere considerato completamente soddisfatto. Non sarebbe corretto assimilare la verifica sintattica alla revisione avversariale del contenuto.

5. Verifica dei criteri di contenuto

Legenda:

OK-E: evidenza nel codice e test pertinente eseguito con esito positivo.

OK-S: evidenza nel codice, verifica statica o documentale; nessuna violazione individuata nella parte esaminata.

Parziale: evidenza disponibile ma insufficiente per chiudere il criterio.

KO: difetto oggettivo riscontrato.

NE: non eseguito.

Le indicazioni OK-S non equivalgono a una certificazione dell'intero comportamento del criterio.

5.1 Criteri C01–C35

ID

Esito

Evidenza sul codice

C01

OK-E

modello_nazionale.ORE_NAZIONALI: 6, 12, 12, 20; ORE_TOTALI = 50.

C02

OK-E

Tutti i 24 compiti hanno riferimento normativo. test_fonti superato; confronto con DM al §7.

C03

OK-E

dominio.valida_definizione: controlli nelle due direzioni fra scadenza e natura.

C04

OK-E

scadenza_secondo_mese, aggiorna_percorso: gestione delle scadenze stimate e protezione delle altre nature.

C05

OK-S

cambia_stato, puo_cambiare_stato: rifiuto esplicito 403. Percorso HTTP non eseguito.

C06

OK-S

modifica_compito: controllo c["creato_da"] != ruolo. Percorso HTTP non eseguito.

C07

OK-E

stato_complessivo: per entrambi, stati coincidenti oppure in_corso.

C08

OK-E

_contatore_ore: somme in Decimal, filtro temporale, tetto incontri, minimi e totale.

C09

OK-S

aggiungi_attivita, valida_attivita: validazione della categoria in funzione del ruolo.

C10

OK-E

soglie_giorni: proporzionalità delle soglie 180/120 e arrotondamento per eccesso.

C11

OK-E

documenti.carica_documento, _sha256: copia e verifica d'integrità.

C12

OK-E

_estrai_pdf, _estrai_docx, testo: gestione distinta della copertura, entro i limiti dichiarati.

C13

OK-S

voce_risolta, completa_avvio: obbligatorietà della risoluzione della checklist. API non eseguita.

C14

OK-E

scambio._leggi_documento, hash_dati: verifica dell'integrità prima della fusione.

C15

OK-E

scambio._applica_compiti, _applica_stati: revisioni e applicazione idempotente nei casi provati.

C16

OK-E

Gestione delle revisioni e test di convergenza di test_scambio.py.

C17

OK-E

_applica_dati, _applica_gruppo: protezione dei dati del ruolo locale nei casi provati.

C18

OK-E

scambio._scrivi: scrittura temporanea e sostituzione atomica.

C19

OK-E

esporta.scadenzario_xlsx: struttura, righe e colori; test del contenuto, non rendering Excel.

C20

OK-E

esporta.scadenze_ics: selezione delle scadenze non nulle, escaping e piegatura.

C21

OK-E

backup_json, ripristina_json, confronto_canonico: round-trip nei test eseguiti.

C22

OK-E

proposte.crea separata da proposte.approva, approvazione per ID.

C23

OK-E

_verifica_una, verifica_citazione: ricerca nel testo letto, con distinzione D-058.

C24

OK-E

_fonte: contrassegno esplicito per citazione non riscontrata.

C25

OK-E

coordinatore.valida_piano: controllo del nome del subagente.

C26

OK-E

Quattro adattatori esaminati; 23 test dei provider passati contro server finti. Restano G53-01 e G53-02 nei percorsi diagnostici.

C27

OK-E

ponte.prepara, ponte.importa; istruzioni, copertura e validazione della risposta.

C28

OK-E

ai_attiva=False; richiedi_ai_attiva precede le chiamate dei provider.

C29

Parziale

ai/chiavi.py: portachiavi e memoria di sessione. Test specifico bloccato dall'assenza di keyring.

C30

OK-S

HOST, _controlla_host, _protezione_locale: loopback, Host, Origin e intestazione. Verifica HTTP incompleta.

C31

Parziale

rigaCompito, puo_modificare, controlli disabled; test browser non eseguiti.

C32

Parziale

vistaWizard e relativi passi presenti. Flusso completo non eseguito.

C33

Parziale

Workflow presente, risultati Windows/macOS allegati. Log originali non acquisiti dal repository privato.

C34

Parziale

Packaging e autotest presenti; G53-04 indebolisce la verifica dell'identità del server.

C35

NE

Collaudo umano su Windows/macOS dichiaratamente ancora da svolgere.

Esito della matrice: 23 OK-E, 5 OK-S, 6 parziali, 1 NE. Nessun KO autonomo attribuito ai criteri C; le anomalie confermate sono riportate nei criteri aggiuntivi e nei rilievi specifici.
5.2 Invarianti I1–I13 del contratto v27

ID

Esito

Evidenza

I1

OK-E

valida_definizione: natura coerente con presenza o assenza della data.

I2

OK-E

valida_testo applicata obbligatoriamente a fonte.

I3

Parziale

cambia_stato, rifdef_stato_R, storia_proprietario, _applica_stati. Verifiche di dominio e scambio positive; API non provata integralmente.

I4

OK-S

modifica_compito riservata al creatore; _applica_compiti gestisce la provenienza delle definizioni.

I5

OK-E

Proprietà delle categorie orarie e registrazione dei giorni riservata al neoassunto, nei casi eseguiti.

I6

OK-E

approva, _riverifica_alla_decisione, documento_citato, _fonte: approvazione singola e marcatura D-058.

I7

OK-E

Copia dei documenti e confronto SHA-256, test pertinenti superati.

I8

OK-E

Controllo dello scambio prima dell'applicazione e transazione di fusione.

I9

OK-E

Idempotenza e convergenza nei casi della suite eseguita.

I10

Parziale

valida_integrita, ripristina_json, validazioni condivise. Non verificata integralmente l'equivalenza di tutti i canali e di tutte le clausole.

I11

OK-E

In approva viene assegnata natura = "utente" alle date proposte dall'AI; conferma documentale ignorata per compatibilità.

I12

OK-S

documenti._elimina_documento, completa_avvio, voce_risolta: protezione dell'ultimo documento obbligatorio.

I13

Parziale

bloccaDurante, contestoScrittura, segnaBozza, aggiornaDopoScrittura, ricarica. Mancano le prove dinamiche sistematiche delle interleaving asincrone.

Non considero la mancata verifica completa di I13 un rilievo oggettivo sul programma: è una limitazione dell'audit.

5.3 Criteri aggiuntivi A1–A6

ID

Esito

Evidenza

A1

OK-S

Confronto di modello_nazionale.py con il decreto effettivamente aperto.

A2

OK-S

Nessuna data annuale vincolante o scuola specifica individuata nel modello. Le date negli esempi hanno funzione illustrativa.

A3

Parziale

Protezione locale presente; portachiavi e server non verificati integralmente in esecuzione.

A4

KO

G53-01, G53-02 e G53-03: diagnostica insufficiente, contraddittoria o perdita silenziosa di un'impostazione accettata.

A5

OK-E

Proposte separate dai dati definitivi e approvazione individuale; marcatura cautelativa delle citazioni.

A6

KO

G53-04: il test di avvio accetta deliberatamente una risposta identificata come applicazione estranea. Ulteriori limiti di discriminazione al §8.

6. Verifica dei criteri di forma F1–F5

ID

Misura ottenuta

Esito

F1

3 file dell'interfaccia; lingua HTML it; nessun segnaposto di template confermato

OK-S

F2

0 occorrenze di URL HTTP/HTTPS nei tre file statici

OK-S

F3

6 punti di dichiarazione disabled nei controlli, oltre al meccanismo centralizzato di blocco dinamico

Parziale

F4

161 riferimenti espliciti a percorsi di file, individuati nei documenti principali con ricerca mirata; 0 mancanti

OK-S, non esaustivo

F5

Nessun codice morto o duplicato sostanziale confermato nelle funzioni esaminate

Parziale

F3 — Controlli disabilitati

Ho individuato i sei punti statici in app.js, alle righe 758, 793, 945, 971, 1039 e 1183.

Il programma dispone inoltre di un'infrastruttura specifica per i blocchi temporanei:

JavaScript
e.disabled = true;

associata a bloccaDurante() e alla produzione del motivo del blocco.

L'effettiva presenza e visibilità della spiegazione durante ogni transizione non è stata verificata dal browser in questo ambiente.

Controllo delle schermate allegate
Schermate JPEG aperte
10/10
Larghezza delle schermate
1000 px
Altezza minima
714 px
Altezza massima
2864 px

Le dieci immagini sono integre e sono state osservate in mosaico. Non ho individuato sovrapposizioni manifeste o elementi macroscopicamente fuori dai bordi.

Tuttavia, la visualizzazione ridotta delle schermate più alte non consente di escludere troncamenti locali di piccoli testi. Non ho eseguito una misura delle bounding box DOM, né verificato finestre di larghezza differente.

Pertanto T5 non può essere chiuso definitivamente.

Rettifica del riepilogo numerico del §5.1: la matrice contiene 24 OK-E, 5 OK-S, 5 parziali e 1 NE, per un totale di 35 criteri. Gli esiti delle singole righe restano invariati.

7. Verifica delle fonti dal vivo
7.1 DM 226 del 16 agosto 2022

Ho effettivamente aperto il testo del decreto pubblicato dall'Ufficio scolastico regionale per il Lazio, consultando anche le immagini delle pagine contenenti gli articoli pertinenti.

Fonte primaria consultata: DM 226/2022 — testo integrale, USR Lazio.
ufficioscolasticoregionalelazio.it

Il confronto riguarda il testo originale del decreto, non una ricostruzione a memoria.

Compito

Riferimento nel codice

Esito

N01

Art. 12, c. 1

Corrispondente

N02

Art. 12, c. 4

Organizzazione suggerita, correttamente distinta dall'obbligo normativo

N03

Art. 4, c. 3

Corrispondente

N04

Art. 4, c. 3

Organizzazione suggerita

N05

Art. 4, c. 1, lett. d

Organizzazione suggerita

N06

Art. 5, cc. 1–2

Corrispondente

N07

Art. 5, cc. 1–2

Corrispondente

N08

Art. 4, c. 3

Corrispondente

N09

Art. 5, c. 3

Corrispondente

N10

Art. 5, c. 3

Corrispondente

N11

Art. 9, cc. 1–2

Corrispondente

N12

Art. 9, c. 2

Corrispondente

N13

Art. 9, cc. 1–2

Corrispondente

N14

Art. 15, c. 5

Corrispondente

N15

Art. 7

Corrispondente

N16

Art. 8, cc. 2–3

Corrispondente

N17

Art. 10, c. 2

Corrispondente

N18

Art. 11, c. 1

Corrispondente

N19

Art. 5, c. 4

Corrispondente

N20

Art. 13, c. 3

Corrispondente

N21

Art. 13, c. 2

Corrispondente

N22

Art. 3

Organizzazione suggerita

N23

Art. 13, cc. 1–3

Corrispondente

N24

Art. 14, c. 6

Corrispondente

7.2 Monte ore e altre soglie

Regola

Codice

Decreto

Esito

Formazione complessiva

50 ore

Art. 1, c. 5: almeno 50

OK

Incontri

6 ore

Art. 7, c. 2: tetto ordinario

OK

Laboratori

12 ore

Art. 8

OK

Peer to peer

12 ore

Art. 9, c. 2: minimo

OK

Formazione online

20 ore

Art. 10, c. 2

OK

Giorni di servizio

180

Art. 3

OK

Giorni di attività didattica

120

Art. 3

OK

Neoassunti per tutor

3

Art. 12, c. 1: con eccezione motivata

OK

Provvedimento finale

31 agosto

Art. 14, c. 6

OK

Il decreto stabilisce la riduzione proporzionale delle soglie per il personale con orario ridotto. La specifica modalità di arrotondamento per eccesso è una convenzione applicativa del progetto.

Analogamente, il calcolo della scadenza del bilancio iniziale mediante due mesi meno un giorno è una traduzione operativa della prescrizione normativa, non una formula aritmetica riportata testualmente nel decreto. Il programma la qualifica come stimata.

Non ho individuato, nei punti confrontati, convenzioni interne spacciate per disposizioni testuali del DM.

Ho verificato anche l'identità del DPR 62/2013, richiamato per il Codice di comportamento dei dipendenti pubblici, attraverso la Gazzetta Ufficiale.
Gazzetta Ufficiale

Non ho svolto una ricognizione giuridica completa di tutte le disposizioni successive al DM 226/2022. Il giudizio riguarda la corrispondenza delle regole programmate con il decreto citato.

7.3 API dei servizi AI

Le seguenti pagine sono state effettivamente consultate durante questo audit.

Servizio

Documentazione ufficiale aperta

Controllo

OpenAI

Chat Completions API

Endpoint, messaggi, formato JSON, choices, finish_reason

Anthropic

Messages API

Endpoint, intestazioni, system, messages, content, stop_reason

Gemini

Generate Content

Endpoint, systemInstruction, contents, candidates, finishReason

Ollama

Chat API

Endpoint, format, stream, message.content, done, done_reason

Fonti consultate:
OpenAI API Reference
+3

I quattro adattatori sono coerenti, nei campi principali controllati, con le strutture documentate.

Ho verificato specificamente le pagine dei modelli configurati come valori predefiniti:

Provider

Modello nel codice

Riscontro documentale

OpenAI

gpt-6-luna

Presente nella documentazione consultata.
OpenAI API

Anthropic

claude-haiku-5-5

Presente nella documentazione consultata.
Claude Platform Docs

Gemini

gemini-3.8-flash

Presente nella documentazione consultata.
aistudio.google.com

Ollama

llama3.1

Presente nel catalogo ufficiale.
ollama.com

La presenza nel catalogo non certifica l'accessibilità con una determinata chiave, il piano commerciale dell'utente o il funzionamento effettivo con ogni combinazione di parametri.

Per Gemini ho consultato anche i termini del servizio. Non attribuisco un nuovo rilievo alla questione commerciale e di trattamento dei dati già rimessa alla decisione del committente.
aistudio.google.com

7.4 Ulteriori fonti tecniche effettivamente aperte

Fonte

Verifica

RFC 3986

Sintassi URI e percent-encoding, G53-01.
RFC Editor

RFC 5545

Formato iCalendar.
RFC Editor

SQLite — ALTER TABLE

Documentazione delle operazioni sullo schema.
sqlite.org

Python — urllib.parse

Separazione delle componenti URL, distinta dalla validazione.
Python 3.15.2 documentation

Python — urllib.request

Apertura di URL validi, gestione proxy ed errori HTTP.
Python 3.15.2 documentation

Flask — Security Considerations

Controlli di sicurezza HTTP.
Flask Documentation (3.1.x)

Keyring — documentazione

Interfaccia e backend del portachiavi.
keyring.readthedocs.io

Non ho validato il servizio OpenAI sulla base dell'identità del modello che esegue questo audit.

8. Verifica delle parti attive
8.1 Esecuzione della suite integrale

Comando realmente eseguito dalla radice:

Bash
python -m pytest -q

Riga finale effettivamente ottenuta:

Testo normale
10 errors in 1.71s

Le dieci anomalie sono errori di raccolta dovuti all'assenza di Flask.

Ho tentato anche:

Bash
python -m pip install -r requirements-dev.txt

L'installazione non è riuscita perché l'ambiente non raggiungeva l'indice delle dipendenze.

Non interpreto questo risultato come dieci test falliti del progetto. La suite non ha raggiunto la fase di esecuzione integrale.

8.2 Esecuzioni parziali

Prima selezione:

Bash
python -m pytest -q \
tests/test_modello.py \
tests/test_dominio.py \
tests/test_documenti.py \
tests/test_esporta.py \
tests/test_scambio.py \
tests/test_giro52.py \
-k 'not rotta'
Esito effettivo
114 passed

1 deselected · 7.72s

Seconda selezione: test AI relativi alle citazioni, approvazione, ponte, coordinatore, assistente spento e gestione delle chiavi.

Testo normale
19 passed, 53 deselected, 1 error in 3.45s

L'errore è l'assenza della dipendenza keyring nel setup di test_chiave_non_su_disco.

Terza selezione:

Bash
python -m pytest -q tests/test_ai.py -k 'provider'
Testo normale
23 passed, 50 deselected in 11.96s

Le tre selezioni non sono necessariamente disgiunte. Non sommo quindi gli esiti per dichiarare un numero artificiale di test distinti.

8.3 Prove di discriminazione nuove

Ho eseguito due perturbazioni del codice in una copia temporanea, preservando il pacchetto congelato.

Perturbazione P53-01 — fonte normativa sintatticamente plausibile ma inesistente.

File: modello_nazionale.py.

Sostituzione:

Python
Esegui
f"{FONTE_DM} art. 12 c. 1"

con:

Python
Esegui
f"{FONTE_DM} art. 99 c. 1"

Test:

Bash
python -m pytest -q \
tests/test_modello.py::test_fonti

Risultato:

Testo normale
1 passed in 0.07s

Il test controlla la forma del riferimento, non la correttezza dell'articolo.

Non è un errore normativo presente nel modello originale e non costituisce un sesto rilievo autonomo. Dimostra però che il test non potrebbe sostituire il confronto con la fonte primaria.

Perturbazione P53-02 — trasformare il tetto degli incontri in minimo.

Sostituzione:

Python
Esegui
"tipo_soglia": "massimo"

con:

Python
Esegui
"tipo_soglia": "minimo"

Test:

Bash
python -m pytest -q \
tests/test_modello.py::test_ore_nazionali \
tests/test_dominio.py::test_contatore_ore

Risultato:

Testo normale
2 passed in 0.14s

Esiste tuttavia anche il test più specifico:

Testo normale
test_dominio.py::test_r12_incontri_sono_un_tetto

Di conseguenza non concludo che l'intera suite sia insensibile alla perturbazione. Ho dimostrato soltanto l'insensibilità dei due test selezionati.

8.4 Punti ciechi dei test esistenti

Area

Caso non intercettato dal test esaminato

C02 — fonti

Numero di articolo formalmente valido ma normativamente errato

C26 — provider

Prefisso URI non rappresentabile correttamente nella richiesta

C26 — diagnostica

Configurazione modificata mentre la richiesta è in corso

Impostazioni

Modello associato al ponte accettato e scartato alla rilettura

Avvio

Risposta positiva proveniente da un'applicazione diversa

Recupero avvio

File JSON del blocco con porta 1e309

Per G53-04 il problema è particolarmente netto: la fixture dichiara "app": "finta" e il test richiede che il programma apra comunque quell'istanza.

Non ho eseguito una nuova campagna di mutazione su tutti i 35 criteri.

9. Verifica dei conteggi autodichiarati

Grandezza

Dichiarata

Ricostruita

Esito

File

273

273

OK

Byte dell'archivio

2.156.481

2.156.481

OK

Ancoraggi individuali

273

273

OK

Compiti nazionali

24

24

OK

Categorie orarie

4

4

OK

Monte ore

50

50

OK

Tipi di documento

12

12

OK

Documenti obbligatori nella checklist applicativa

8

8

OK

Criteri C

35

35

OK

Invarianti I

13

13

OK

Criteri A

6

6

OK

Criteri F

5

5

OK

Prove di discriminazione

567

567

OK

ID distinti delle prove

567

567

OK

Risultati delle prove allegati

567

567

OK

Schermate JPEG

10

10

OK

Test complessivi

1453

Non integralmente ricostruiti

NE

Verifica approfondita delle 567 prove di discriminazione

Ho confrontato programmaticamente:

strumenti/prove_discriminazione.json;

le registrazioni JSON presenti in LAVORI/DISCRIMINAZIONE.md;

lo SHA-256 attuale del file di produzione indicato da ciascuna prova.

Risultato:

Testo normale
Definizioni delle prove: 567
ID distinti: 567
Registrazioni di esito: 567
Esiti dichiarati DISCRIMINA: 567
Differenze negli insiemi di ID: 0
Differenze negli SHA-256: 0

Questo è un controllo positivo di coerenza delle evidenze allegate. Non costituisce una riesecuzione delle 567 prove.

Raccolta dei test

Ho tentato anche la raccolta con prosecuzione dopo gli errori:

Bash
python -m pytest --collect-only -q \
--continue-on-collection-errors

Risultato:

Testo normale
1163 tests collected, 10 errors in 1.08s

La differenza rispetto ai 1453 dichiarati non viene classificata come difetto del progetto, perché dieci moduli non sono stati raccolti a causa delle dipendenze mancanti.

Risultati CI allegati

LAVORI/CI_EVIDENZE.md riporta:

Sistema

Esito dichiarato nei log allegati

Ubuntu

1453 passed in 202.97s

macOS

1453 passed in 264.80s

Windows

1453 passed in 455.53s

Windows — eseguibile

AUTOTEST OK 0.1.0

macOS — eseguibile

AUTOTEST OK 0.1.0

Il commit verificato dalla CI è dichiarato come 5982d6b; il pacchetto ricevuto è 91e77d8.

La documentazione dichiara che le differenze riguardano esclusivamente i due file documentali aggiornati dopo la CI. Non dispongo della storia Git per confermarlo indipendentemente.

10. Coerenza interna

Confronto

Esito

D-058 contro ai/proposte.py

Coerente nei percorsi esaminati

D-054 contro assegnazione della natura delle date AI

Coerente

D-078 contro registrazione delle attività orarie

Coerente

G52-01 contro dichiarazione di copertura del coordinatore

Nessuna regressione individuata

G52-02 contro limite di caratteri

Test pertinenti superati

G52-03 contro validazione completa dell'indirizzo

Incoerenza residua G53-01

G52-04 contro istruzione relativa al limite dei caratteri

Nessuna regressione individuata

G50-01 contro lettura e scrittura delle impostazioni

Incoerenza G53-03

Finalità dell'istanza unica contro risponde_salute

Incoerenza G53-04

Recupero dei blocchi corrotti contro leggi_blocco

Incoerenza G53-05

10.1 Ollama locale e rischio di invio in rete

La guida utente spiega che Ollama può utilizzare modelli cloud e raccomanda di disattivare tale modalità se si vuole mantenere tutto sul computer.

Questa avvertenza è compatibile con la limitazione del programma agli indirizzi loopback. Il fatto che Tutor & Prova contatti un processo locale non garantisce, da solo, che tale processo non comunichi successivamente con un servizio remoto.

Non riapro questa decisione funzionale del committente.

10.2 Copertura documentale e riscontro delle citazioni

La distinzione tra testo estratto e documento originale appare coerente nei percorsi esaminati:

Python
Esegui
if p["verifica_citazione"] != "trovata":
fonte += " " + MARCATORE_NON_VERIFICATA
else:
fonte += " " + MARCATORE_RIFERIMENTO

La presenza di trovata nei dati interni non è, da sola, un difetto: D-058 ne ridefinisce esplicitamente il significato.

Non ripresento come rilievi autonomi le limitazioni dell'estrazione Word e PDF già dichiarate.

11. Piano di correzione ordinato per gravità

Le seguenti patch sono proposte di sostituzione concreta. Non sono state applicate all'archivio congelato né sottoposte alla suite completa.

Priorità 1 — G53-04: identificazione dell'istanza

In avvio.py, introdurre una funzione comune che legga e identifichi la risposta.

Python
Esegui
class _RifiutaRedirectSalute(
urllib.request.HTTPRedirectHandler
):
def redirect_request(
self, req, fp, code, msg,
headers, newurl
):
return None

def _leggi_salute(
porta: int,
timeout: float = 2.0
) -> dict | None:
try:
opener = urllib.request.build_opener(
urllib.request.ProxyHandler({}),
_RifiutaRedirectSalute(),
)

url = f"http://{HOST}:{porta}/api/salute"

with opener.open(url, timeout=timeout) as r:
dati = json.loads(
r.read().decode("utf-8")
)

if not isinstance(dati, dict):
return None

versione = dati.get("versione")

if (
dati.get("ok") is not True
or dati.get("app") != APP_NAME
or not isinstance(versione, str)

La disattivazione dei proxy e dei redirect è una misura complementare proposta per mantenere realmente locale il controllo HTTP. È coerente con la protezione già implementata per Ollama.

In autotest(), sostituire la seconda lettura e il ripiego sulla versione predefinita con:

Python
Esegui
dati = _leggi_salute(
istanza.porta,
timeout=5
)

if dati is None:
raise RuntimeError(
f"Risposta inattesa da {url}"
)

if dati["versione"] != APP_VERSION:
raise RuntimeError(
"Versione inattesa del programma: "
f"{dati['versione']}; "
f"attesa {APP_VERSION}."
)

riga = f"AUTOTEST OK {dati['versione']}"

Test di regressione proposto:

Python
Esegui
def test_g53_04_servizio_estraneo(
server_finto,
cartella_dati
):
avvio.scrivi_blocco(server_finto)

assert avvio.istanza_attiva() is None

La fixture del test deve continuare a restituire "app": "finta" per questa prova negativa.

Per i test positivi già esistenti, utilizzare invece una fixture distinta, che restituisca APP_NAME e APP_VERSION.

Verificare inoltre i casi:

campo app mancante;

campo versione mancante;

identità differente;

versione differente nell'autotest;

identità e versione corrette.

La correzione controlla l'identità dichiarata nella risposta, non costituisce un'autenticazione crittografica contro un processo locale deliberatamente ostile.

Priorità 2 — G53-05: validazione del file di blocco

Sostituire integralmente leggi_blocco():

Python
Esegui
def leggi_blocco() -> int | None:
try:
dati = json.loads(
percorso_blocco().read_text(
encoding="utf-8"
)
)

if not isinstance(dati, dict):
return None

porta = dati.get("porta")

if type(porta) is not int:
return None

if not 1 <= porta <= 65535:
return None

return porta

except (
OSError,
ValueError,
RecursionError
):
return None

Eliminando la conversione int(...), non è più possibile trasformare un booleano o un numero frazionario in una porta apparentemente valida.

Test di regressione proposto:

Python
Esegui
@pytest.mark.parametrize(
"contenuto",
[
'{"porta":1e309}',
'{"porta":true}',
'{"porta":12.5}',
'{"porta":0}',
'{"porta":-1}',
'{"porta":65536}',
'{"porta":"12345"}',
'{"porta":null}',
'[]',
],
)
def test_g53_05_blocco_non_valido(
cartella_dati,
contenuto
):
avvio.percorso_blocco().write_text(
contenuto,
encoding="utf-8"
)

assert avvio.leggi_blocco() is None

Aggiungere un controllo positivo per una porta valida, così da impedire una falsa correzione che restituisca sempre None.

Priorità 3 — G53-01: validazione completa dell'URI

In ai/servizi.py, utilizzare una grammatica chiusa per il percorso e per l'autorità locale.

Python
Esegui
_PERCORSO_URI = re.compile(
r"(?:[A-Za-z0-9._~!$&'()*+,;=:@/-]"
r"|%[0-9A-Fa-f]{2})*"
)

_AUTORITA_LOCALE = re.compile(
r"(?:127\.0\.0\.1|localhost|\[::1\])"
r"(?::[0-9]+)?",
re.IGNORECASE | re.ASCII
)

def url_locale(url: str) -> bool:
if not isinstance(url, str):
return False

if (
not url
or not url.isascii()
or dominio.RE_CONTROLLO.search(url)
or any(ch.isspace() for ch in url)
or "?" in url
or "#" in url
):
return False

try:
parti = urlsplit(url)
porta = parti.port

return (
parti.scheme in ("http", "https")
and parti.hostname in HOST_LOCALI
and porta != 0
and parti.username is None
and parti.password is None

Test di regressione proposto:

Python
Esegui
@pytest.mark.parametrize(
"url",
[
"http://localhost:11434/é",
"http://localhost:11434/%ZZ",
"http://localhost:11434/%",
"http://localhost:11434/a\\b",
"http://localhost:11434/a\u200b",
],
)
def test_g53_01_uri_non_validi(url):
assert not servizi.url_locale(url)

Controlli positivi:

Python
Esegui
@pytest.mark.parametrize(
"url",
[
"http://localhost:11434",
"http://127.0.0.1:11434",
"http://[::1]:11434",
"https://127.0.0.1:8443/ollama",
"http://localhost:11434/caf%C3%A9",
],
)
def test_g53_01_uri_validi(url):
assert servizi.url_locale(url)

La proposta mantiene la scelta del committente di consentire prefissi di percorso validi. Non rende automaticamente valido un indirizzo che richieda trasformazioni implicite.

Priorità 4 — G53-02: diagnostica riferita all'operazione effettiva

Sostituire entrambe le chiamate:

Python
Esegui
_non_raggiungibile(servizio)

con:

Python
Esegui
_non_raggiungibile(servizio, url)

Sostituire la funzione con:

Python
Esegui
def _non_raggiungibile(
servizio: str,
url: str
):
if servizio == "ollama":
raise ErroreDominio(
f"Ollama non è raggiungibile "
f"all'indirizzo {url}. "
"Controlla che il servizio sia "
"avviato e che indirizzo, porta "
"e connessione siano corretti.",
502
)

raise ErroreDominio(
f"{ETICHETTE[servizio]}: "
"servizio non raggiungibile. "
"Controlla la connessione a internet.",
502
)

Test di regressione proposto:

Python
Esegui
def test_g53_02_config_cambiata(
cartella_dati,
monkeypatch
):
iniziale = "http://127.0.0.1:11434"

config.scrivi_impostazioni({
"ollama_url": iniziale
})

richieste = []

def fallisce(req, timeout):
richieste.append(req.full_url)

config.scrivi_impostazioni({
"ollama_url": ""
})

raise urllib.error.URLError(
"errore simulato"
)

monkeypatch.setattr(
servizi, "_apri", fallisce
)

url = servizi._base("ollama") + "/api/chat"

with pytest.raises(ErroreDominio) as e:
servizi._post(
"ollama", url, {}, {}, None
)

assert richieste == [
iniziale + "/api/chat"

Aggiornare anche il test test_provider_non_raggiungibile, che oggi richiede la formulazione assertiva «Ollama non risulta avviato».

Priorità 5 — G53-03: impostazioni del ponte

In rotte.py, sostituire il controllo nel ciclo relativo ai modelli:

Python
Esegui
for serv, v in (d.get("ai_modello") or {}).items():
if serv not in servizi.SERVIZI:
raise ErroreDominio(
"Il modello è configurabile solo "
"per OpenAI, Anthropic, Gemini "
"e Ollama."
)

d["ai_modello"][serv] = (
dominio.valida_testo(
v,
"nome del modello",
"Il nome del modello deve "
"essere un testo non vuoto."
)
)

La regola del consenso privacy non va modificata: il ponte necessita del relativo avviso, pur non avendo un modello configurabile.

Prova di regressione API da aggiungere:

Python
Esegui
risposta = client.post(
"/api/impostazioni",
json={
"ai_modello": {
"ponte": "modello-inesistente"
}
},
headers={"X-TutorProva": "1"}
)

assert risposta.status_code == 400
assert risposta.get_json()["errore"]

Adattare client alla fixture Flask utilizzata nel progetto.

Aggiungere una prova positiva per il salvataggio del modello di un provider effettivo e una verifica che il consenso privacy del ponte resti accettato.

Sequenza di integrazione raccomandata

Ordine

Operazione

1

Scrivere i test rossi sul commit congelato 91e77d8

2

Correggere G53-04 e G53-05

3

Correggere G53-01 e G53-02

4

Correggere G53-03

5

Ripetere tutti i test di regressione e di controllo positivo

6

Registrare le nuove prove di discriminazione

7

Eseguire la suite integrale sui tre sistemi operativi

8

Eseguire il collaudo umano già previsto

12. Giudizio su un ulteriore giro ed elementi mancanti
Applicazione del criterio di stop
Zero rilievi critici rilevati

Sì

Zero rilievi alti rilevati

Sì


[output truncated at 50000 of 53550 characters. Pass a larger max_chars (default 50000) to see more, or use read_page with a ref_id to focus on a smaller section.]
[Coda del §12 e test T1–T8, estratti a parte dalla pagina perché l'estrazione completa si interrompeva qui.
Nel testo i caratteri ? = & sono stati sostituiti da spazi e i link da [link], per aggirare un filtro dello strumento di estrazione.]

Rilievi medi chiusi o motivatamente rinviati: No. Rilievi bassi oggettivi chiusi o motivatamente rinviati: No.
Criterio di stop del §7: non raggiunto (cinque rilievi oggettivi da chiudere o rinviare). Raccomanda un giro 54.
Dopo 53 iterazioni non ritiene l'audit statico ripetuto un sostituto del collaudo operativo. Verifiche ancora necessarie:
suite completa eseguita in modo indipendente; I10 su tutti i canali; I13 dinamica (risposte fuori ordine); collaudo
dell'interfaccia con misure di layout; collaudo di livello C; corrispondenza fra commit della CI e commit distribuito.
T1 SÌ — dimensione, SHA-256, 273/273 ancoraggi.
T2 SÌ — G53-02 (il messaggio afferma che nessuna richiesta è stata inviata senza averne l'evidenza).
T3 NO nei conteggi completati — compiti, ore, criteri, ancoraggi e 567 prove coincidono; totale dei test non verificato integralmente.
T4 NO, non verificato — la suite si ferma in raccolta per dieci errori di dipendenze (Flask, waitress, keyring assenti).
T5 NO, non rilevato — dieci schermate osservate in mosaico.
T6 NO nei riferimenti controllati — 161 riferimenti espliciti verificati.
T7 NO nei punti verificati.
T8 NO per le conclusioni esplicitamente validate — DM, API dei quattro servizi e fonti tecniche del §7 consultati dal vivo.
Bilancio: Critici 0, Alti 0, Medi 3, Bassi oggettivi 2, preferenze 0. Totale difetti oggettivi 5 (G53-01…05).
