"""Proposte dell'AI: creazione con verifica della citazione, approvazione una per volta (I6, C22-C24)."""

from __future__ import annotations

import functools
import json
import re
import unicodedata
from datetime import date

from .. import documenti, dominio
from ..db import Archivio
from ..dominio import ErroreDominio, adesso, nuovo_id

TIPI = ("nuovo_compito", "punto_aperto", "risposta")
# G11-01 (audit giro 11): campi che l'utente può correggere prima di approvare (quelli dell'editor dell'interfaccia)
MODIFICABILI = {"nuovo_compito": {"titolo", "descrizione", "proprietario", "fase", "scadenza", "consegna_a"},
                "punto_aperto": {"domanda", "cosa_dicono_documenti", "a_chi_chiedere"},
                "risposta": set()}
MARCATORE_NON_VERIFICATA = "[citazione non verificata]"
# D-058 (decisione del committente, 01/12/2026): il programma non dichiara mai che una citazione è nel documento. Quando
# il brano compare nel testo letto, la fonte lo presenta come riferimento dell'assistente da controllare sull'originale;
# quando non compare, avvisa. Un errore dell'estrazione produce così al più un avviso in più o in meno, mai una
# rassicurazione falsa.
MARCATORE_RIFERIMENTO = "[riferimento indicato dall'assistente, da controllare sull'originale]"
MIN_CARATTERI_CITAZIONE = 10  # una citazione più corta non prova nulla

_VIRGOLETTE = str.maketrans({"“": '"', "”": '"', "„": '"', "«": '"', "»": '"', "‘": "'", "’": "'", "‚": "'",
                             "‐": "-", "‑": "-", "‒": "-", "–": "-", "—": "-", "­": ""})


# G14-01 (audit giro 14): delle scomposizioni di compatibilità si tengono solo quelle tipografiche (legature, spazi non
# separabili, larghezza piena, varianti di forma); quelle che cambiano il valore no: «²0» non è «20», «½» non è «1⁄2».
_COMPATIBILITA_ESCLUSE = ("<super>", "<sub>", "<fraction>", "<circle>", "<square>")


@functools.lru_cache(maxsize=4096)
def _compatibile(ch: str) -> str:
    scomposizione = unicodedata.decomposition(ch)
    if scomposizione.startswith("<") and not scomposizione.startswith(_COMPATIBILITA_ESCLUSE):
        return unicodedata.normalize("NFKC", ch)
    return ch


def _normalizza(testo: str) -> str:
    """Normalizzazione tipografica: forma Unicode NFC con le sole equivalenze di compatibilità tipografiche (G14-01),
    virgolette e trattini tipografici, maiuscole, spazi, sillabazione di PAROLE a fine riga. G13-01 (audit giro 13):
    nessun trattino si toglie altrove («1-2 dicembre» non è «12 dicembre», «-12» non è «12»), e la sillabazione
    unisce solo lettere, mai cifre («1-\n2» resta «1- 2»)."""
    t = unicodedata.normalize("NFC", testo or "")
    t = unicodedata.normalize("NFC", "".join(map(_compatibile, t))).translate(_VIRGOLETTE).lower()
    t = re.sub(r"([^\W\d_])-[ \t]*\r?\n[ \t]*(?=[^\W\d_])", r"\1", t)  # sillabazione di parole a fine riga
    return " ".join(t.split())


def _probante(c: str) -> bool:
    """G7-01 (audit giro 7): una citazione prova qualcosa solo se, dopo ogni normalizzazione, resta abbastanza lunga
    e contiene lettere o cifre (una stringa vuota è contenuta in qualunque testo)."""
    return len(c) >= MIN_CARATTERI_CITAZIONE and sum(ch.isalnum() for ch in c) >= MIN_CARATTERI_CITAZIONE // 2


# G15-01 (audit giro 15): i confini della citazione come regola, non come elenco. Dopo la normalizzazione, un carattere
# è «neutro» se separa senza legare: spazio, parentesi, virgolette, apostrofo, punteggiatura di frase. Ogni altro
# carattere non alfanumerico (trattini, barre di ogni tipo, segni matematici, «~», «|», «*», «^», …) è un connettore:
# lega ciò che ha accanto. La punteggiatura di frase lega due cifre solo se non ci sono spazi («1.2», «1,5», «10:30»).
_NEUTRI = frozenset("()[]{}<>\"'.,;:!?…")
_PUNTEGGIATURA = frozenset(".,;:…")


def _attaccato(ch: str) -> bool:
    """Vero se ch, accanto a un estremo alfanumerico della citazione, lo lega a qualcos'altro (lettera, cifra,
    «_» o connettore)."""
    return not (ch.isspace() or ch in _NEUTRI)


def _numero_legato(lato: str, verso_sinistra: bool) -> bool:
    """Vero se `lato` (il testo da un lato di un estremo numerico della citazione) porta, attraverso una sequenza di
    spazi, connettori e punteggiatura, a un'altra cifra legata: «1 / 2», «1⁄2», «1 × 2», «1 -- 2», «1 / / 2», «1.-2»,
    «1.2», «1...2», «2026-2027». G16-02 (audit giro 16): la sequenza ha qualunque lunghezza. Lega se contiene almeno
    un connettore, oppure solo punteggiatura senza spazi; parentesi, virgolette e «! ?» la interrompono."""
    s = lato[::-1] if verso_sinistra else lato
    connettori = punteggiatura = spazi = 0
    i = 0
    while i < len(s):
        ch = s[i]
        if ch.isspace():
            spazi += 1
        elif ch.isalnum() or ch == "_":
            break
        elif ch in _PUNTEGGIATURA:
            punteggiatura += 1
        elif ch in _NEUTRI:
            return False  # parentesi, virgolette, apostrofo, «! ?»: separano
        else:
            connettori += 1
        i += 1
    if i >= len(s) or not s[i].isdigit():
        return False
    return connettori > 0 or (punteggiatura > 0 and spazi == 0)


def _occorrenza_intera(p: str, c: str, i: int) -> bool:
    """G14-01/G15-01: la citazione trovata in posizione i è un'unità intera del testo, non un pezzo di una parola o
    di un numero più grande: «2 dicembre» non è dentro «12 dicembre», «1-2 dicembre», «1 / 2 dicembre», «1⁄2
    dicembre», «1.2 dicembre»; «12» non è dentro «-12», «12,5», «12²», «12 × 3»."""
    prima, dopo = p[:i], p[i + len(c):]
    if c[0].isalnum():
        if prima and _attaccato(prima[-1]):
            return False
        if c[0].isdigit() and _numero_legato(prima, True):
            return False
    if c[-1].isalnum():
        if dopo and _attaccato(dopo[0]):
            return False
        if c[-1].isdigit() and _numero_legato(dopo, False):
            return False
    return True


_SEGMENTO_ALTERATO = re.compile(f"{documenti.INIZIO_ALTERATO}[^{documenti.FINE_ALTERATO}]*"
                                f"(?:{documenti.FINE_ALTERATO}|$)|{documenti.FINE_ALTERATO}")


def _senza_segmenti_alterati(p: str) -> str:
    """G20-01 (audit giro 20): ogni segmento fra un segno di inizio e il primo segno di fine (o la fine del testo, se
    il segno di fine manca; un segno di fine isolato vale da solo) diventa un segnaposto: il suo testo resta leggibile
    nel documento ma non è mai una citazione verificata, né in tutto né in parte."""
    return _SEGMENTO_ALTERATO.sub(documenti.SEGNAPOSTO, p)


def _contiene_intera(p: str, c: str) -> bool:
    """Vero se c (già normalizzato) compare in p (già normalizzato) almeno una volta come unità intera."""
    i = p.find(c)
    while i >= 0:
        if _occorrenza_intera(p, c, i):
            return True
        i = p.find(c, i + 1)
    return False


def _contiene(pagina: str, citato: str) -> bool:
    """G13-01/G14-01: una sola normalizzazione, che non cambia il senso, e la citazione deve comparire come unità
    intera (confini di parola e di numero); nel dubbio la citazione non è trovata (un falso «trovata» attribuirebbe al
    documento una frase che non contiene)."""
    c = _normalizza(citato)
    if not _probante(c) or any(segno in c for segno in documenti.SEGNI):  # G17-02/G20-01: parte ignota o alterata
        return False
    return _contiene_intera(_senza_segmenti_alterati(_normalizza(pagina)), c)


def _verifica_una(a: Archivio, percorso_id: str, citazione: dict | None) -> tuple[str, str]:
    """(esito, nota). Esito: trovata | non_trovata | assente."""
    if not isinstance(citazione, dict) or not str(citazione.get("testo") or "").strip():
        return "assente", ""
    did, pagina = citazione.get("documento_id"), citazione.get("pagina")
    doc = a.riga("SELECT id, pagine, nome_originale FROM documento WHERE id = ? AND percorso_id = ?",
                 (did, percorso_id)) if isinstance(did, str) else None
    if not doc or isinstance(pagina, bool) or not isinstance(pagina, int):
        return "non_trovata", ""
    # G6-03 (audit giro 6): solo pagine che il documento ha davvero (seconda difesa oltre al ripristino)
    limite = dominio.limite_pagine_testo(doc["pagine"], doc["nome_originale"])
    esiste = 1 <= pagina <= limite
    riga = a.riga("SELECT testo FROM testo_pagina WHERE documento_id = ? AND pagina = ?", (did, pagina)) \
        if esiste else None
    if riga and _contiene(riga["testo"], citazione["testo"]):
        return "trovata", ""
    # G13-03 (audit giro 13): il numero di pagina della citazione non entra nell'interrogazione (può non essere
    # rappresentabile come intero SQLite); si confronta in Python
    for r in a.righe("SELECT pagina, testo FROM testo_pagina WHERE documento_id = ? AND pagina BETWEEN 1 AND ? "
                     "ORDER BY pagina", (did, limite)):
        if r["pagina"] == pagina:
            continue
        if _contiene(r["testo"], citazione["testo"]):
            # residuo G2-07 (audit giro 3): un documento senza pagine non ha una "pagina 1" da mostrare
            # D-058: detto del testo letto dal programma, non del documento
            dove = ("nel testo unico" if dominio.senza_pagine_fisse(doc["pagine"], doc["nome_originale"])  # G51-04
                    else f"a pagina {r['pagina']} del testo")
            return "non_trovata", f"lo stesso brano compare {dove} letto dal programma: controlla sull'originale"
    if esiste:
        return "non_trovata", ""
    if limite == 0:  # G51-04: pagine non determinabili (PDF illeggibile): non si sa se la pagina esiste
        return "non_trovata", "il programma non ha potuto leggere le pagine del documento"
    return "non_trovata", "il documento non ha la pagina indicata"


def verifica_citazione(a: Archivio, percorso_id: str, citazione: dict | None) -> tuple[str, str]:
    return _verifica_una(a, percorso_id, citazione)


def verifica_complessiva(a: Archivio, percorso_id: str, tipo: str, contenuto: dict,
                         citazione: dict | None) -> tuple[str, str]:
    """G2-03 (audit giro 2): un'unica funzione per creazione e approvazione. Una risposta con più citazioni è
    "trovata" solo se lo sono tutte; altrimenti conta la citazione singola."""
    if tipo == "risposta" and isinstance(contenuto.get("citazioni"), list) and contenuto["citazioni"]:
        esiti = [_verifica_una(a, percorso_id, c) for c in contenuto["citazioni"]]
        if all(e == "trovata" for e, _ in esiti):
            esito = "trovata"
        elif all(e == "assente" for e, _ in esiti):
            esito = "assente"
        else:
            esito = "non_trovata"
        return esito, "; ".join(n for _, n in esiti if n)
    return _verifica_una(a, percorso_id, citazione)


def _riga_proposta(r: dict, a: Archivio | None = None, corrente: bool = True) -> dict:
    r = dict(r)
    r["contenuto"] = json.loads(r["contenuto"])
    r["citazione"] = json.loads(r["citazione"]) if r["citazione"] else None
    if a is not None and corrente and r["stato"] == "in_attesa":
        # G12-01 (audit giro 12): una proposta ancora da decidere si presenta con la verifica di ADESSO (il documento
        # citato può essere stato eliminato o sostituito). L'esito salvato resta quello della creazione, aggiornato
        # solo alla decisione (approva riverifica): la lettura non scrive.
        esito, nota = verifica_complessiva(a, r["percorso_id"], r["tipo"], r["contenuto"], r["citazione"])
        r["verifica_citazione"] = esito
        if nota:
            r["contenuto"]["nota_verifica"] = nota
        else:
            r["contenuto"].pop("nota_verifica", None)
    if a is not None and isinstance(r["citazione"], dict):
        # G2-07 (audit giro 2): per Word/testo l'interfaccia dice "nel testo unico", non "a pagina 1"
        doc = documento_citato(a, r["percorso_id"], r["citazione"])  # G25-04
        r["citazione"]["senza_pagine"] = bool(doc) and dominio.senza_pagine_fisse(doc["pagine"], doc["nome_originale"])
        r["citazione"]["nome_documento"] = doc["nome_originale"] if doc else None
    return r


def crea(a: Archivio, percorso_id: str, subagente: str, tipo: str, contenuto: dict, citazione: dict | None) -> dict:
    dominio.leggi_percorso(a, percorso_id)
    if tipo not in TIPI:
        raise ErroreDominio(f"Tipo di proposta non valido: '{tipo}'.")
    # G10-02 / G11-02: la regola unica, anche del ripristino, con il tipo; PRIMA della verifica della citazione (un id
    # di tipo lista non deve arrivare alla query). La nota della verifica aggiunta dopo è un testo ammesso dal tipo.
    dominio.valida_struttura_proposta(contenuto, citazione, tipo)
    contenuto = json.loads(json.dumps(contenuto))  # copia: non si modifica l'oggetto del chiamante
    if tipo == "risposta" and isinstance(contenuto.get("citazioni"), list) and contenuto["citazioni"] \
            and citazione is None:
        citazione = contenuto["citazioni"][0]
    esito, nota = verifica_complessiva(a, percorso_id, tipo, contenuto, citazione)
    if nota:
        contenuto["nota_verifica"] = nota
    pid = nuovo_id()
    a.esegui("INSERT INTO proposta_ai (id, percorso_id, subagente, tipo, contenuto, citazione, verifica_citazione, "
             "stato, creata_il) VALUES (?,?,?,?,?,?,?,'in_attesa',?)",
             (pid, percorso_id, subagente, tipo, json.dumps(contenuto, ensure_ascii=False),
              json.dumps(citazione, ensure_ascii=False) if citazione else None, esito, adesso()))
    return leggi(a, pid)


def leggi(a: Archivio, proposta_id: str) -> dict:
    r = a.riga("SELECT * FROM proposta_ai WHERE id = ?", (proposta_id,))
    if not r:
        raise ErroreDominio("Proposta non trovata.", 404)
    return _riga_proposta(r, a)


def elenco(a: Archivio, percorso_id: str, stato: str | None = None) -> list[dict]:
    if stato is not None and stato not in ("in_attesa", "approvata", "rifiutata"):
        raise ErroreDominio("Stato di proposta non valido.")
    sql, par = "SELECT * FROM proposta_ai WHERE percorso_id = ?", [percorso_id]
    if stato:
        sql += " AND stato = ?"
        par.append(stato)
    return [_riga_proposta(r, a) for r in a.righe(sql + " ORDER BY creata_il, rowid", tuple(par))]


def _in_attesa(a: Archivio, proposta_id: str) -> dict:
    # la decisione parte dall'esito SALVATO: approva lo riverifica e, se è cambiato, lo aggiorna nell'archivio
    r = a.riga("SELECT * FROM proposta_ai WHERE id = ?", (proposta_id,))
    if not r:
        raise ErroreDominio("Proposta non trovata.", 404)
    p = _riga_proposta(r, a, corrente=False)
    if p["stato"] != "in_attesa":
        raise ErroreDominio(f"Questa proposta è già stata {'approvata' if p['stato'] == 'approvata' else 'rifiutata'}: "
                            "una proposta si decide una volta sola.", 409)
    return p


def documento_citato(a: Archivio, percorso_id: str, citazione) -> dict | None:
    """G25-04 (audit giro 25): regola unica per risalire al documento di una citazione: solo un documento dello stesso
    percorso; uno di un altro percorso è «non identificato» e il suo nome non compare."""
    if not isinstance(citazione, dict) or not isinstance(citazione.get("documento_id"), str):
        return None
    return a.riga("SELECT id, nome_originale, pagine FROM documento WHERE id = ? AND percorso_id = ?",
                  (citazione["documento_id"], percorso_id))


def _fonte(a: Archivio, p: dict) -> str:
    cit = p["citazione"]
    if not isinstance(cit, dict) or not str(cit.get("testo") or "").strip():
        fonte = "proposta dell'assistente AI, senza citazione"
    else:
        doc = documento_citato(a, p["percorso_id"], cit)  # G25-04
        nome = doc["nome_originale"] if doc else "documento non identificato"
        # R14 (audit giro 1): un documento senza pagine fisse (Word, testo) non ha "pagina 1"
        # G51-04: «testo unico» solo per i formati senza pagine fisse (regola unica)
        dove = "testo unico" if (doc and dominio.senza_pagine_fisse(doc["pagine"], doc["nome_originale"])) \
            else f"p. {cit.get('pagina')}"
        fonte = f"{nome} {dove}: «{str(cit['testo']).strip()}»"
    if p["verifica_citazione"] != "trovata":
        fonte += " " + MARCATORE_NON_VERIFICATA
    else:
        fonte += " " + MARCATORE_RIFERIMENTO  # D-058: mai una citazione presentata come verificata
    return fonte


MESI = ("gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre",
        "ottobre", "novembre", "dicembre")
MARCATORE_DATA_NON_CITATA = "[data non presente nella citazione]"


def data_nella_citazione(scadenza: str, testo: str) -> bool:
    """R02 (audit giro 1): la data compare nel brano citato? Da D-054 serve solo al contrassegno «[data non presente
    nella citazione]» nella fonte, non più alla natura della scadenza.
    Forme riconosciute: 31/10/2026, 31-10-2026, 31.10.2026 (anche senza zeri), 2026-10-31, 31 ottobre 2026,
    1° ottobre 2026. G21-04 (audit giro 21): non l'anno a due cifre («31/10/26»), che non determina il secolo."""
    # G8-03 (audit giro 8): una data non valida non è «nella citazione» e non solleva eccezioni
    if not isinstance(scadenza, str):
        return False
    try:
        data = date.fromisoformat(scadenza)
    except ValueError:
        return False
    y, m, d = data.year, data.month, data.day
    t = _normalizza(testo)  # G14-01 (§4.2): la stessa normalizzazione e gli stessi confini della citazione
    forme = {f"{y:04d}-{m:02d}-{d:02d}"}
    for gg in {str(d), f"{d:02d}"}:
        for mm in {str(m), f"{m:02d}"}:
            for sep in "/-.":
                forme.add(f"{gg}{sep}{mm}{sep}{y}")
        forme.add(f"{gg} {MESI[m - 1]} {y}")
    if d == 1:
        forme.add(f"1° {MESI[m - 1]} {y}")
        forme.add(f"1º {MESI[m - 1]} {y}")
    return any(_contiene_intera(t, f) for f in forme)


def approva(a: Archivio, ruolo: str, proposta_id: str, modifiche: dict | None = None) -> dict:
    """Approva UNA proposta. Le modifiche dell'utente si applicano al contenuto prima della creazione."""
    if ruolo not in dominio.RUOLI:
        raise ErroreDominio("Ruolo non valido.")
    if modifiche is not None and not isinstance(modifiche, dict):
        raise ErroreDominio("Le modifiche devono essere un insieme di campi.")
    with a.transazione():
        p = _in_attesa(a, proposta_id)
        # R13 (audit giro 1): la citazione si riverifica al momento della decisione (il documento può essere
        # stato eliminato o sostituito dopo la creazione della proposta).
        _riverifica_alla_decisione(a, p)
        contenuto = dict(p["contenuto"])
        modifiche = dict(modifiche or {})
        # D-054: la conferma della data documentale non ha più effetto (la natura è sempre «utente»); si accetta e
        # si ignora per compatibilità con le versioni precedenti dell'interfaccia
        modifiche.pop("conferma_data_documentale", None)
        for k in ("citazione", "citazioni", "nota_verifica"):
            modifiche.pop(k, None)  # la citazione è quella verificata: non si cambia in approvazione
        # G11-01 (audit giro 11): si modificano solo i campi che l'utente vede nell'editor della proposta; il contenuto
        # che si salverà si valida con la regola unica PRIMA di creare il compito o il punto (stessa transazione)
        estranei = set(modifiche) - MODIFICABILI[p["tipo"]]
        if estranei:
            raise ErroreDominio("Questi campi non si possono modificare nell'approvazione: "
                                + ", ".join(sorted(map(str, estranei))) + ".")
        contenuto.update(modifiche)
        dominio.valida_struttura_proposta(contenuto, p["citazione"], p["tipo"], p["verifica_citazione"])
        creato = None
        if p["tipo"] == "nuovo_compito":
            # G8-03 (audit giro 8): la data si valida prima di ogni altro uso, con la regola del dominio; solo null e
            # testo vuoto vogliono dire «nessuna scadenza» (non False, 0, [] o {})
            grezza = contenuto.get("scadenza")
            if grezza is not None and not isinstance(grezza, str):
                raise ErroreDominio("La scadenza deve essere una data (AAAA-MM-GG) oppure vuota.")
            scadenza = dominio._data(grezza, "scadenza")
            natura, fonte = "nessuna", _fonte(a, p)
            if scadenza:
                # D-054 (decisione del committente D-050, dopo i giri 18-21 senza convergenza): una data proposta
                # dall'assistente si registra sempre come inserita dall'utente che approva. La citazione e l'esito
                # della verifica restano nella fonte come riferimento; il testo estratto da solo non fa mai di una
                # data una data «letta nel documento». (Prima: R02, G2-06 con la conferma esplicita.)
                cit = p["citazione"] if isinstance(p["citazione"], dict) else {}
                invariata = scadenza == (p["contenuto"].get("scadenza") or None)
                citata = data_nella_citazione(scadenza, str(cit.get("testo") or ""))
                natura = "utente"
                if p["verifica_citazione"] == "trovata" and invariata and not citata:
                    fonte += " " + MARCATORE_DATA_NON_CITATA
            dati = {k: contenuto.get(k) for k in ("fase", "titolo", "descrizione", "proprietario", "consegna_a")}
            dati.update(scadenza=scadenza, natura_scadenza=natura, fonte=fonte)
            creato = dominio.crea_compito(a, ruolo, p["percorso_id"], dati, origine="ai_approvato")
        elif p["tipo"] == "punto_aperto":
            creato = dominio.crea_punto(a, ruolo, p["percorso_id"], {
                k: contenuto.get(k) for k in ("domanda", "cosa_dicono_documenti", "a_chi_chiedere")})
        a.esegui("UPDATE proposta_ai SET stato = 'approvata', decisa_il = ?, contenuto = ? WHERE id = ?",
                 (adesso(), json.dumps(contenuto, ensure_ascii=False), proposta_id))
    return {"proposta": leggi(a, proposta_id), "creato": creato}


def _riverifica_alla_decisione(a: Archivio, p: dict) -> None:
    """R13 / G3-09 / G13-04: a OGNI decisione (approvazione o rifiuto) la citazione si riverifica e, se l'esito o la
    nota sono cambiati, si salvano insieme. Aggiorna anche `p`."""
    esito_ora, nota_ora = verifica_complessiva(a, p["percorso_id"], p["tipo"], p["contenuto"], p["citazione"])
    rivisto = dict(p["contenuto"])
    if nota_ora:
        rivisto["nota_verifica"] = nota_ora
    else:
        rivisto.pop("nota_verifica", None)
    if esito_ora != p["verifica_citazione"] or rivisto != p["contenuto"]:
        a.esegui("UPDATE proposta_ai SET verifica_citazione = ?, contenuto = ? WHERE id = ?",
                 (esito_ora, json.dumps(rivisto, ensure_ascii=False), p["id"]))
        p["verifica_citazione"], p["contenuto"] = esito_ora, rivisto


def rifiuta(a: Archivio, proposta_id: str) -> dict:
    with a.transazione():
        p = _in_attesa(a, proposta_id)
        _riverifica_alla_decisione(a, p)  # G13-04 (audit giro 13): anche il rifiuto è una decisione
        a.esegui("UPDATE proposta_ai SET stato = 'rifiutata', decisa_il = ? WHERE id = ?", (adesso(), proposta_id))
    return leggi(a, proposta_id)


def _solo_citazione(c):
    """Dei campi di una citazione inviata dal modello si tengono solo quelli dello schema (G10-03)."""
    return {k: c.get(k) for k in ("documento_id", "pagina", "testo")} if isinstance(c, dict) else c


@dominio.atomica
def proposte_da_uscita(a: Archivio, percorso_id: str, subagente: str, dati: dict) -> list[dict]:
    """Trasforma l'uscita VALIDA di un subagente in proposte (mai in dati definitivi).
    G10-03 (audit giro 10): tutte le proposte di una risposta o nessuna (una transazione), e di ogni elemento si tengono
    solo i campi dello schema: un campo estraneo inviato dal modello non entra nell'archivio."""
    out = []
    if subagente == "estrattore_scadenze":
        for c in dati["compiti"]:
            contenuto = {k: c[k] for k in ("titolo", "descrizione", "proprietario", "fase", "scadenza", "consegna_a")}
            out.append(crea(a, percorso_id, subagente, "nuovo_compito", contenuto, _solo_citazione(c.get("citazione"))))
    elif subagente == "lettore_documenti":
        contenuto = {"risposta": dati["risposta"], "citazioni": [_solo_citazione(c) for c in dati["citazioni"]],
                     "non_riscontrato": dati["non_riscontrato"]}
        out.append(crea(a, percorso_id, subagente, "risposta", contenuto, None))
    elif subagente == "pianificatore":
        for pa in dati["punti_aperti"]:
            contenuto = {k: pa[k] for k in ("domanda", "cosa_dicono_documenti", "a_chi_chiedere") if k in pa}
            out.append(crea(a, percorso_id, subagente, "punto_aperto", contenuto, None))
        if dati["piano"]:
            # G11-04 (audit giro 11): anche gli elementi del piano solo con i campi dello schema
            piano = [{"compito_id": x["compito_id"], "nota": x["nota"]} for x in dati["piano"]]
            out.append(crea(a, percorso_id, subagente, "risposta", {"piano": piano}, None))
    else:
        raise ErroreDominio(f"Subagente sconosciuto: '{subagente}'.")
    return out
