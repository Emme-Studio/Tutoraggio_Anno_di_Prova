"""Condivisione dello stato fra due installazioni tramite file di scambio (contratto §4, D-004, D-017).

Ogni installazione scrive SOLO il proprio file `<percorso_id>__<ruolo>.tpx.json` e legge quello
dell'altro ruolo. Nel file ci sono soltanto i dati di cui il ruolo è autorevole. La fusione è
idempotente e commutativa perché per ogni gruppo di dati vince la revisione più alta del solo
ruolo autorevole, e i dati del proprio ruolo non vengono mai toccati (I8, I9, C14-C18).
"""

from __future__ import annotations

import hashlib
import json
import os
import sqlite3
import time
import uuid
from pathlib import Path

from . import APP_VERSION
from . import dominio
from .db import Archivio, ErroreArchivio
from .dominio import ErroreDominio

SCHEMA_SCAMBIO = "tutorprova.scambio/1"
TENTATIVI_SOSTITUZIONE = 5
ATTESA_SOSTITUZIONE = 0.2  # secondi, moltiplicata per il numero del tentativo

CAMPI_COMPITO = ("codice_modello", "fase", "titolo", "descrizione", "proprietario", "scadenza", "natura_scadenza",
                 "fonte", "origine", "creato_da", "consegna_a", "note", "documento_tipo", "ore", "ordine",
                 "eliminato", "rev_definizione")
CAMPI_ATTIVITA = ("categoria", "data", "ore", "descrizione", "registrata_da", "rev", "eliminata")
CAMPI_GIORNI = ("mese", "giorni_servizio", "giorni_didattici", "rev")
CAMPI_PUNTO = ("domanda", "cosa_dicono_documenti", "a_chi_chiedere", "risposta", "stato", "creato_da", "rev")
GRUPPI = ("percorso", "compiti_definiti", "stati", "attivita", "giorni", "punti_aperti")


# ---------------------------------------------------------------- utilita'

def altro_ruolo(ruolo: str) -> str:
    return "neoassunto" if ruolo == "tutor" else "tutor"


def nome_file(percorso_id: str, ruolo: str) -> str:
    # G3-05 (audit giro 3): l'id entra nel nome del file, quindi deve essere un UUID4 canonico
    if ruolo not in dominio.RUOLI:
        raise ErroreDominio("Ruolo del file di scambio non valido.")
    return f"{dominio.valida_uuid4(percorso_id)}__{ruolo}.tpx.json"


def _dentro(cart: Path, nome: str) -> Path:
    """Percorso del file nella cartella di scambio, mai fuori (G3-05: seconda difesa dopo il controllo dell'id)."""
    base = cart.resolve()
    finale = (base / nome).resolve()
    if finale.parent != base:
        raise ErroreDominio("Destinazione fuori dalla cartella di scambio: operazione rifiutata.")
    return finale


def _destinazione(cart: Path, nome: str) -> Path:
    """G15-02 (audit giro 15): il percorso su cui il programma SCRIVE nella cartella di scambio. Diverso da
    `_dentro`, che per la lettura risolve anche un collegamento simbolico interno: qui l'ultimo componente resta
    quello nominale, perché il confinamento nella cartella non basta, serve l'identità del file (il proprio, mai
    quello del collega). Un collegamento simbolico con il proprio nome si rifiuta (409), invece di seguirlo o di
    sostituirlo in silenzio. os.replace sostituisce la voce della cartella e non segue un collegamento creato dopo
    questo controllo."""
    if not isinstance(nome, str) or not nome or nome in (".", "..") or Path(nome).name != nome:
        raise ErroreDominio("Nome del file di scambio non valido: operazione rifiutata.")
    finale = cart.resolve() / nome
    if finale.is_symlink():
        raise ErroreDominio(f"Il file di scambio '{nome}' nella cartella condivisa è un collegamento simbolico: il "
                            "programma non scrive attraverso un collegamento (potrebbe essere il file del collega). "
                            "Sostituiscilo con un file normale o eliminalo, poi riprova.", 409)
    if finale.exists() and not finale.is_file():
        raise ErroreDominio(f"Nella cartella di scambio '{nome}' non è un file: operazione rifiutata.", 409)
    return finale


def hash_dati(dati) -> str:
    canonico = json.dumps(dati, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    # G9-06 (audit giro 9): un file alterato può contenere surrogati isolati («\\ud800»): l'impronta si calcola lo
    # stesso (identica per ogni testo valido) e poi il testo si rifiuta con la regola dei testi, non con un errore
    # imprevisto di codifica
    return hashlib.sha256(canonico.encode("utf-8", "surrogatepass")).hexdigest()


def _cartella(a: Archivio, percorso_id: str, cartella) -> Path:
    if cartella is None:
        p = dominio.leggi_percorso(a, percorso_id)
        if not p["cartella_scambio"]:
            raise ErroreDominio("La cartella di scambio di questo percorso non è impostata: la condivisione è "
                                "spenta. Scegli la cartella condivisa nelle impostazioni del percorso.", 409)
        cartella = p["cartella_scambio"]
    cartella = Path(cartella)
    if not cartella.is_dir():
        raise ErroreDominio(f"La cartella di scambio '{cartella}' non esiste o non è raggiungibile "
                            "(la cartella condivisa è sincronizzata e disponibile sul computer?).", 409)
    return cartella


# ---------------------------------------------------------------- esportazione

@dominio.atomica
def esporta(a: Archivio, percorso_id: str) -> dict:
    """Documento di scambio con i soli dati di cui il ruolo di questa installazione è autorevole.
    G5-01 (audit giro 5): tutte le letture in una transazione, così il documento è un'istantanea coerente (un cambio
    d'anno non può inserirsi fra la lettura del percorso e quella dei compiti)."""
    p = dominio.leggi_percorso(a, percorso_id)
    profilo = dominio.leggi_profilo(a)
    if not profilo:
        raise ErroreDominio("Profilo non ancora impostato: completare il primo avvio.", 409)
    ruolo = profilo["ruolo"]

    if p["creato_da"] == ruolo:
        perc = {k: p[k] for k in dominio.CAMPI_PERCORSO_CONDIVISI}
        perc.update({"id": p["id"], "creato_da": p["creato_da"], "rev": p["rev"]})  # cartella_scambio: mai (locale)
    else:
        perc = {}

    compiti = a.righe("SELECT * FROM compito WHERE percorso_id = ? ORDER BY ordine, id", (percorso_id,))
    definiti = []
    stati = []
    for c in compiti:
        if c["creato_da"] == ruolo:
            r = {k: c[k] for k in CAMPI_COMPITO}
            r["id"] = c["id"]
            r["eliminato"] = int(c["eliminato"])
            # D-035: storia dei proprietari (solo il creatore la scrive; serve all'altro per valutare gli stati)
            r["storia_proprietario"] = [[x["rev_definizione"], x["proprietario"]] for x in a.righe(
                "SELECT rev_definizione, proprietario FROM storia_proprietario WHERE compito_id = ? "
                "ORDER BY rev_definizione", (c["id"],))]
            definiti.append(r)
        stati.append({"id": c["id"], f"stato_{ruolo}": c[f"stato_{ruolo}"],
                      f"rev_stato_{ruolo}": c[f"rev_stato_{ruolo}"],
                      f"rifdef_stato_{ruolo}": c[f"rifdef_stato_{ruolo}"]})

    attivita = []
    for r in a.righe("SELECT * FROM attivita_oraria WHERE percorso_id = ? AND registrata_da = ? ORDER BY id",
                     (percorso_id, ruolo)):
        o = {k: r[k] for k in CAMPI_ATTIVITA}
        o["id"] = r["id"]
        attivita.append(o)

    giorni = []
    if ruolo == "neoassunto":
        for r in a.righe("SELECT * FROM giorni_servizio WHERE percorso_id = ? ORDER BY mese", (percorso_id,)):
            g = {k: r[k] for k in CAMPI_GIORNI}
            g["eliminato"] = r["eliminato"]  # D-030: anche l'eliminazione di un mese si propaga
            g["id"] = r["id"]
            giorni.append(g)

    punti = []
    for r in a.righe("SELECT * FROM punto_aperto WHERE percorso_id = ? AND creato_da = ? ORDER BY id",
                     (percorso_id, ruolo)):
        o = {k: r[k] for k in CAMPI_PUNTO}
        o["id"] = r["id"]
        punti.append(o)

    dati = {"percorso": perc, "compiti_definiti": definiti, "stati": stati, "attivita": attivita,
            "giorni": giorni, "punti_aperti": punti}
    return {"schema": SCHEMA_SCAMBIO, "app_versione": APP_VERSION, "percorso_id": percorso_id, "ruolo": ruolo,
            "id_installazione": profilo["id_installazione"], "scritto_il": dominio.adesso(),
            "sha256": hash_dati(dati), "dati": dati}


# ---------------------------------------------------------------- scrittura atomica (C18)

def scrivi(a: Archivio, percorso_id: str, cartella: Path | None = None) -> Path:
    """Scrive il proprio file di scambio: file temporaneo nella stessa cartella e poi os.replace.
    G6-01 (audit giro 6): istantanea e scrittura sotto il blocco di pubblicazione dell'archivio, così una scrittura
    più vecchia non può sostituire una più recente."""
    with a.pubblicazione():
        return _scrivi(a, percorso_id, cartella)


def _scrivi(a: Archivio, percorso_id: str, cartella: Path | None) -> Path:
    cart = _cartella(a, percorso_id, cartella)
    doc = esporta(a, percorso_id)
    finale = _destinazione(cart, nome_file(percorso_id, doc["ruolo"]))
    contenuto = json.dumps(doc, ensure_ascii=False, indent=1).encode("utf-8")
    temporaneo = _destinazione(cart, f".{finale.name}.{uuid.uuid4().hex}.tmp")
    creato = False  # si elimina solo il temporaneo creato qui, mai un elemento trovato con lo stesso nome
    try:
        # G15-02 (§4.2): il temporaneo si crea nuovo (O_EXCL: mai aprendo un file o un collegamento già presente)
        try:
            fd = os.open(temporaneo, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_BINARY", 0)
                         | getattr(os, "O_NOFOLLOW", 0), 0o644)
        except FileExistsError:
            raise ErroreDominio(f"Nella cartella di scambio c'è già un elemento con il nome del file temporaneo "
                                f"'{temporaneo.name}': operazione rifiutata, nessun file modificato.", 409) from None
        creato = True
        with os.fdopen(fd, "wb") as f:
            f.write(contenuto)
            f.flush()
            os.fsync(f.fileno())
        ultimo = None
        for tentativo in range(1, TENTATIVI_SOSTITUZIONE + 1):
            try:
                os.replace(temporaneo, finale)
                ultimo = None
                break
            except OSError as e:  # su Windows: file aperto dal sincronizzatore
                ultimo = e
                if tentativo < TENTATIVI_SOSTITUZIONE:
                    time.sleep(ATTESA_SOSTITUZIONE * tentativo)
        if ultimo is not None:
            raise ErroreDominio(
                f"Non riesco a scrivere il file di scambio '{finale.name}': il file è usato da un altro "
                f"programma (forse il sincronizzatore della cartella). Riprova fra qualche istante. "
                f"Dettaglio: {ultimo}", 503)
    except ErroreDominio:
        raise
    except OSError as e:
        raise ErroreDominio(f"Non riesco a scrivere nella cartella di scambio '{cart}': {e}", 500)
    finally:
        if creato:
            try:
                temporaneo.unlink()
            except FileNotFoundError:
                pass
            except OSError:
                pass
    return finale


# ---------------------------------------------------------------- lettura e verifiche (I8, C14)

def _leggi_documento(file: Path, percorso_id: str | None, ruolo_atteso: str) -> dict:
    """Legge e verifica il file. Qualunque violazione -> ErroreDominio che dice quale controllo è fallito."""
    nome = file.name
    try:
        testo = file.read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError) as e:
        raise ErroreDominio(f"File di scambio '{nome}' rifiutato (controllo: lettura): non si legge come testo "
                            f"UTF-8 ({e}). Nessuna modifica applicata.")
    try:
        doc = dominio.carica_json(testo)  # G48-02, G48-03, stessa forma
    except ValueError as e:
        raise ErroreDominio(f"File di scambio '{nome}' rifiutato (controllo: JSON valido): il contenuto è "
                            f"danneggiato o incompleto ({e}). Nessuna modifica applicata.")
    if not isinstance(doc, dict):
        raise ErroreDominio(f"File di scambio '{nome}' rifiutato (controllo: JSON valido): non è un documento "
                            "di scambio. Nessuna modifica applicata.")
    if doc.get("schema") != SCHEMA_SCAMBIO:
        raise ErroreDominio(f"File di scambio '{nome}' rifiutato (controllo: schema): schema "
                            f"{doc.get('schema')!r} sconosciuto, atteso {SCHEMA_SCAMBIO!r}. Forse è stato scritto "
                            "da una versione diversa del programma. Nessuna modifica applicata.")
    try:
        dominio.valida_uuid4(doc.get("percorso_id"))
    except ErroreDominio:
        raise ErroreDominio(f"File di scambio '{nome}' rifiutato (controllo: percorso): l'identificativo del "
                            "percorso non è valido. Nessuna modifica applicata.")
    try:
        dominio.valida_uuid4(doc.get("id_installazione"), "installazione")  # G5-02: ogni identificativo ricevuto
    except ErroreDominio:
        raise ErroreDominio(f"File di scambio '{nome}' rifiutato (controllo: installazione): l'identificativo "
                            "dell'installazione che l'ha scritto non è valido. Nessuna modifica applicata.")
    if percorso_id is not None and doc.get("percorso_id") != percorso_id:
        raise ErroreDominio(f"File di scambio '{nome}' rifiutato (controllo: percorso): appartiene a un altro "
                            f"percorso ({doc.get('percorso_id')!r}). Nessuna modifica applicata.")
    if doc.get("ruolo") != ruolo_atteso:
        raise ErroreDominio(f"File di scambio '{nome}' rifiutato (controllo: ruolo): contiene dati del ruolo "
                            f"{doc.get('ruolo')!r}, ma qui si attende il file del {ruolo_atteso}. "
                            "Nessuna modifica applicata.")
    if "dati" not in doc or not isinstance(doc.get("sha256"), str):
        raise ErroreDominio(f"File di scambio '{nome}' rifiutato (controllo: sha256): mancano i dati o l'impronta. "
                            "Nessuna modifica applicata.")
    if hash_dati(doc["dati"]) != doc["sha256"]:
        raise ErroreDominio(f"File di scambio '{nome}' rifiutato (controllo: sha256): l'impronta non corrisponde, "
                            "il file è stato alterato o copiato a metà. Nessuna modifica applicata.")
    dati = doc["dati"]
    if not isinstance(dati, dict) or any(not isinstance(dati.get(g, [] if g != "percorso" else {}),
                                                         dict if g == "percorso" else list) for g in GRUPPI):
        raise ErroreDominio(f"File di scambio '{nome}' rifiutato (controllo: struttura): i gruppi di dati non hanno "
                            "la forma prevista. Nessuna modifica applicata.")
    return doc


# ---------------------------------------------------------------- fusione (C15, C16, C17)

class _Conteggi:
    def __init__(self):
        self.inseriti = 0
        self.aggiornati = 0
        self.ignorati = 0
        self.sospesi = 0  # G4-03: aggiornamenti che restano in sospeso (esito "parziale")
        self.avvisi: list[str] = []


def _req(r, k):
    if not isinstance(r, dict) or k not in r:
        raise ErroreDominio(f"Un record del file di scambio non ha il campo obbligatorio '{k}'.")
    return r[k]


def _id(r, cosa: str) -> str:
    """G5-02 (audit giro 5): ogni identificativo ricevuto è un UUID4 canonico, come quelli che il programma crea."""
    v = _req(r, "id")
    if not isinstance(v, str) or not dominio._RE_UUID4.fullmatch(v):
        raise ErroreDominio(f"Il file di scambio contiene un identificativo non valido ({cosa}: {str(v)[:40]!r}). "
                            "Nessuna modifica applicata.")
    return v


def _rev(r, k, minimo: int = 1) -> int:
    """G13-02 (audit giro 13): la regola unica delle revisioni (la stessa del ripristino): intero vero, non testo né
    decimale, fra il minimo e il massimo ammesso. Revisioni di definizione e dei record da 1; di stato e riferimenti 0."""
    try:
        return dominio.valida_revisione(_req(r, k), minimo)
    except ErroreDominio as e:
        raise ErroreDominio(f"Il file di scambio contiene una revisione '{k}' non valida: {e.messaggio}.")


def _applica_percorso(a, pid, locale, remoto, doc_perc, cnt: _Conteggi):
    if not doc_perc:
        return
    loc = dominio.leggi_percorso(a, pid)
    if doc_perc.get("creato_da") != remoto or loc["creato_da"] != remoto:
        cnt.ignorati += 1
        cnt.avvisi.append("Dati del percorso ignorati: il file non è del creatore del percorso, "
                          "oppure il percorso è stato creato da questa installazione.")
        return
    rev = _rev(doc_perc, "rev")
    if rev <= loc["rev"]:
        cnt.ignorati += 1
        return
    # G3-02/G3-03 (audit giro 3): stesse regole del dominio (valori, cambio d'anno, limite dei percorsi).
    nuovi = dominio.normalizza_percorso({k: doc_perc[k] for k in dominio.CAMPI_PERCORSO_CONDIVISI if k in doc_perc})
    if nuovi.get("anno_scolastico", loc["anno_scolastico"]) != loc["anno_scolastico"]:
        try:
            dominio.controlla_cambio_anno(a, pid, nuovi["anno_scolastico"])
            dominio.controlla_limite_percorsi(a, locale, nuovi["anno_scolastico"], pid, loc["motivazione_deroga"])
        except ErroreDominio as e:
            # un conflitto con i dati di questa installazione non è un file guasto: l'aggiornamento resta in
            # sospeso (la revisione locale non cambia) e si riapplica alla prossima lettura, dopo la correzione
            cnt.ignorati += 1
            cnt.sospesi += 1
            cnt.avvisi.append(f"Il {remoto} ha cambiato l'anno scolastico in {nuovi['anno_scolastico']}, ma qui non "
                              f"posso applicarlo: {e.messaggio}")
            return
    sets = ", ".join(f"{k} = ?" for k in nuovi)
    a.esegui(f"UPDATE percorso SET {sets}{', ' if sets else ''}rev = ?, aggiornato_il = ? WHERE id = ?",
             (*nuovi.values(), rev, dominio.adesso(), pid))
    cnt.aggiornati += 1


def _storia(r: dict, rev: int, proprietario: str) -> list[tuple[int, str]]:
    """D-035: storia dei proprietari trasmessa con la definizione; deve essere coerente con la definizione stessa."""
    grezza = r.get("storia_proprietario")
    if not isinstance(grezza, list) or not grezza:
        raise ErroreDominio("Un compito del file non ha la storia dei proprietari.")
    storia = []
    for voce in grezza:
        if not isinstance(voce, list) or len(voce) != 2:
            raise ErroreDominio("Un compito del file ha una storia dei proprietari non valida.")
        try:  # G13-02: la regola unica delle revisioni anche nella storia
            storia.append((dominio.valida_revisione(voce[0], 1), voce[1]))
        except ErroreDominio:
            raise ErroreDominio("Revisione non valida nella storia dei proprietari.")
    storia.sort(key=lambda v: v[0])
    try:
        dominio.valida_storia_proprietario(storia, rev, proprietario)  # G5-06: la stessa regola del ripristino
    except ErroreDominio:
        raise ErroreDominio("Un compito del file ha una storia dei proprietari incoerente con la definizione.")
    return storia


def _scrivi_storia(a, cid: str, storia: list[tuple[int, str]]) -> None:
    """La storia del creatore sostituisce quella locale (è sua: solo lui definisce il compito)."""
    a.esegui("DELETE FROM storia_proprietario WHERE compito_id = ?", (cid,))
    for x, prop in storia:
        a.esegui("INSERT INTO storia_proprietario (compito_id, rev_definizione, proprietario) VALUES (?,?,?)",
                 (cid, x, prop))


def _applica_compiti(a, pid, locale, remoto, lista, cnt: _Conteggi):
    for r in lista:
        cid = _id(r, "compito")
        if _req(r, "creato_da") != remoto:
            cnt.ignorati += 1
            cnt.avvisi.append(f"Compito {cid} ignorato: nel file del {remoto} ma definito dal {r['creato_da']}.")
            continue
        rev = _rev(r, "rev_definizione")
        loc = a.riga("SELECT * FROM compito WHERE id = ?", (cid,))
        if loc is not None and (loc["percorso_id"] != pid or loc["creato_da"] != remoto):
            cnt.ignorati += 1
            cnt.avvisi.append(f"Compito {cid} ignorato: esiste già in questo archivio con un altro autore o "
                              "un altro percorso.")
            continue
        if loc is not None and rev <= loc["rev_definizione"]:
            cnt.ignorati += 1
            continue
        d = dominio.valida_definizione(r)
        if _req(r, "origine") not in dominio.ORIGINI:
            raise ErroreDominio("Un compito del file ha un'origine non valida.")
        storia = _storia(r, rev, d["proprietario"])
        eliminato = dominio.valida_flag(r.get("eliminato", 0), "eliminato")  # G9-01: "false" non elimina
        codice, ordine = dominio.valida_codice_modello(r.get("codice_modello")), dominio.valida_ordine(r.get("ordine"))
        perc = dominio.leggi_percorso(a, pid)
        if not eliminato and not dominio.scadenza_derivata_coerente({**d, "codice_modello": codice},
                                                                     perc):
            # G4-03 (audit giro 4): una scadenza calcolata dal percorso che qui non corrisponde (per esempio perché il
            # cambio d'anno è in sospeso) non si applica: resta in sospeso, la revisione locale non avanza
            cnt.ignorati += 1
            cnt.sospesi += 1
            cnt.avvisi.append(f"Compito «{d['titolo']}» in sospeso: la sua scadenza dipende dai dati del percorso, "
                              "che qui non sono ancora aggiornati.")
            continue
        if loc is None:
            a.esegui(
                """INSERT INTO compito (id, percorso_id, codice_modello, fase, titolo, descrizione, proprietario,
                   scadenza, natura_scadenza, fonte, origine, creato_da, consegna_a, note, documento_tipo, ore,
                   ordine, eliminato, rev_definizione, aggiornato_il)
                   VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (cid, pid, codice, d["fase"], d["titolo"], d["descrizione"], d["proprietario"],
                 d["scadenza"], d["natura_scadenza"], d["fonte"], r["origine"], remoto, d["consegna_a"], d["note"],
                 d["documento_tipo"], d["ore"], ordine, eliminato, rev, dominio.adesso()))
            cnt.inseriti += 1
            _scrivi_storia(a, cid, storia)
        else:
            a.esegui(
                """UPDATE compito SET codice_modello=?, fase=?, titolo=?, descrizione=?, proprietario=?, scadenza=?,
                   natura_scadenza=?, fonte=?, origine=?, consegna_a=?, note=?, documento_tipo=?, ore=?, ordine=?,
                   eliminato=?, rev_definizione=?, aggiornato_il=? WHERE id=?""",
                (codice, d["fase"], d["titolo"], d["descrizione"], d["proprietario"], d["scadenza"],
                 d["natura_scadenza"], d["fonte"], r["origine"], d["consegna_a"], d["note"], d["documento_tipo"],
                 d["ore"], ordine, eliminato, rev, dominio.adesso(), cid))
            cnt.aggiornati += 1
            _scrivi_storia(a, cid, storia)


def _applica_stati(a, pid, locale, remoto, lista, cnt: _Conteggi):
    campo, campo_rev = f"stato_{remoto}", f"rev_stato_{remoto}"
    for r in lista:
        cid = _id(r, "stato di un compito")
        stato = _req(r, campo)  # solo lo stato del ruolo remoto: quello del ruolo locale non si legge mai (C17)
        rev = _rev(r, campo_rev, 0)
        rifdef = _rev(r, f"rifdef_stato_{remoto}", 0)
        if stato not in dominio.STATI:
            raise ErroreDominio(f"Il file contiene uno stato non valido ({stato!r}) per il compito {cid}.")
        loc = a.riga("SELECT id, percorso_id, proprietario, rev_definizione, rev_stato_tutor, rev_stato_neoassunto "
                     "FROM compito WHERE id = ?", (cid,))
        if loc is None:
            # G5-07 (audit giro 5): non è un dato scartato ma un aggiornamento che resta da applicare
            cnt.ignorati += 1
            cnt.sospesi += 1
            cnt.avvisi.append(f"Stato del compito {cid} in sospeso: il compito non esiste ancora in questo archivio "
                              "(sarà applicato quando arriverà la sua definizione).")
            continue
        if loc["percorso_id"] != pid:
            cnt.ignorati += 1
            cnt.avvisi.append(f"Stato del compito {cid} ignorato: il compito appartiene a un altro percorso.")
            continue
        if rev <= loc[campo_rev]:
            cnt.ignorati += 1
            continue
        if rev > 0 and not 1 <= rifdef <= loc["rev_definizione"]:
            # lo stato fa riferimento a una definizione che qui non è ancora arrivata: resta in sospeso
            cnt.ignorati += 1
            cnt.sospesi += 1
            cnt.avvisi.append(f"Stato del compito {cid} in sospeso: si riferisce a una versione del compito che qui "
                              "non è ancora arrivata.")
            continue
        proprietario = dominio.proprietario_a(a, cid, rifdef) if rev > 0 else loc["proprietario"]
        if proprietario is None or not dominio.puo_cambiare_stato(remoto, proprietario)[0]:
            # R07 (audit giro 1) con D-035 (audit giro 4): la regola di proprietà si valuta con il proprietario valido
            # quando lo stato è stato impostato, così le due copie convergono in qualunque ordine
            cnt.ignorati += 1
            cnt.avvisi.append(f"Stato del compito {cid} ignorato: quando è stato impostato il compito spettava al "
                              f"{dominio.ETICHETTE_RUOLO.get(proprietario, '?')}, non al {remoto}.")
            continue
        a.esegui(f"UPDATE compito SET {campo} = ?, {campo_rev} = ?, rifdef_stato_{remoto} = ?, aggiornato_il = ? "
                 "WHERE id = ?", (stato, rev, rifdef if rev > 0 else 0, dominio.adesso(), cid))
        cnt.aggiornati += 1


def _applica_gruppo(a, pid, remoto, lista, cnt: _Conteggi, tabella, campi, campo_autore, nome):
    """Attività, giorni, punti aperti: stessa regola con `rev`, solo record del ruolo remoto."""
    for r in lista:
        rid = _id(r, nome.lower())
        autore = remoto if campo_autore is None else _req(r, campo_autore)
        if autore != remoto:
            cnt.ignorati += 1
            cnt.avvisi.append(f"{nome} {rid} ignorato: nel file del {remoto} ma di un altro autore.")
            continue
        rev = _rev(r, "rev")
        loc = a.riga(f"SELECT * FROM {tabella} WHERE id = ?", (rid,))
        if loc is not None:
            sbagliato = loc["percorso_id"] != pid or (campo_autore is not None and loc[campo_autore] != remoto)
            if sbagliato:
                cnt.ignorati += 1
                cnt.avvisi.append(f"{nome} {rid} ignorato: esiste già in questo archivio con un altro autore "
                                  "o un altro percorso.")
                continue
            if rev <= loc["rev"]:
                cnt.ignorati += 1
                continue
        valori = {k: _req(r, k) for k in campi}
        if tabella == "attivita_oraria":
            if valori["categoria"] not in dominio.CATEGORIE_DEL_RUOLO[remoto]:
                cnt.ignorati += 1
                cnt.avvisi.append(f"Attività {rid} ignorata: la categoria '{valori['categoria']}' non è "
                                  f"registrabile dal {remoto}.")
                continue
            # G3-03: stessa validazione dell'inserimento (data, ore finite fra 0 e 12, niente booleani)
            valori["data"], valori["ore"] = dominio.valida_attivita(valori["categoria"], remoto, valori["data"],
                                                                    valori["ore"])
            valori["eliminata"] = dominio.valida_flag(valori["eliminata"], f"eliminata (attività {rid})")  # G9-01
            valori["descrizione"] = dominio.valida_testo(valori["descrizione"], "descrizione")  # G9-03
        if tabella == "punto_aperto":
            # G7-05 (audit giro 7): stessa regola dell'inserimento (testi, domanda non vuota, stato)
            valori.update(dominio.valida_punto(valori))
        if tabella == "giorni_servizio":
            if remoto != "neoassunto":
                cnt.ignorati += 1
                cnt.avvisi.append(f"Giorni di servizio {rid} ignorati: li registra solo il neoassunto.")
                continue
            # G3-03: mese, interi e durata del mese con la stessa regola dell'inserimento
            valori["giorni_servizio"], valori["giorni_didattici"] = dominio.valida_giorni(
                valori["mese"], valori["giorni_servizio"], valori["giorni_didattici"])
            valori["eliminato"] = dominio.valida_flag(r.get("eliminato", 0), f"eliminato (giorni {rid})")  # G9-01
            anno = a.riga("SELECT anno_scolastico FROM percorso WHERE id = ?", (pid,))["anno_scolastico"]
            if not valori["eliminato"] and not dominio.mese_nell_anno(valori["mese"], anno):
                # G2-01 (audit giro 2): stessa regola dell'inserimento anche per i dati che arrivano dal collega.
                # G5-07 (audit giro 5): il record non si scarta, resta in sospeso (la revisione locale non avanza e si
                # riprova alla prossima lettura, per esempio dopo che il neoassunto ha eliminato il mese)
                cnt.ignorati += 1
                cnt.sospesi += 1
                cnt.avvisi.append(f"Giorni di servizio di {valori['mese']} in sospeso: il mese non appartiene "
                                  f"all'anno scolastico {anno} di questo archivio.")
                continue
            doppio = a.riga("SELECT id FROM giorni_servizio WHERE percorso_id = ? AND mese = ? AND id <> ?",
                            (pid, valori["mese"], rid))
            if doppio:
                cnt.ignorati += 1
                cnt.avvisi.append(f"Giorni di servizio {rid} ignorati: il mese {valori['mese']} è già presente.")
                continue
        valori["rev"] = rev
        if loc is None:
            cols = ["id", "percorso_id", *valori, "aggiornato_il"]
            a.esegui(f"INSERT INTO {tabella} ({', '.join(cols)}) VALUES ({', '.join('?' * len(cols))})",
                     (rid, pid, *valori.values(), dominio.adesso()))
            cnt.inseriti += 1
        else:
            sets = ", ".join(f"{k} = ?" for k in valori)
            a.esegui(f"UPDATE {tabella} SET {sets}, aggiornato_il = ? WHERE id = ?",
                     (*valori.values(), dominio.adesso(), rid))
            cnt.aggiornati += 1


def _applica_dati(a: Archivio, pid: str, locale: str, remoto: str, doc: dict) -> dict:
    """Applica il documento già verificato. Va chiamata dentro una transazione."""
    dati = doc["dati"]
    cnt = _Conteggi()
    _applica_percorso(a, pid, locale, remoto, dati.get("percorso") or {}, cnt)
    _applica_compiti(a, pid, locale, remoto, dati.get("compiti_definiti", []), cnt)
    _applica_stati(a, pid, locale, remoto, dati.get("stati", []), cnt)
    _applica_gruppo(a, pid, remoto, dati.get("attivita", []), cnt, "attivita_oraria", CAMPI_ATTIVITA,
                    "registrata_da", "Attività")
    _applica_gruppo(a, pid, remoto, dati.get("giorni", []), cnt, "giorni_servizio", CAMPI_GIORNI, None,
                    "Giorni")
    _applica_gruppo(a, pid, remoto, dati.get("punti_aperti", []), cnt, "punto_aperto", CAMPI_PUNTO, "creato_da",
                    "Punto aperto")
    return {"esito": "parziale" if cnt.sospesi else "applicato", "sospesi": cnt.sospesi,
            "inseriti": cnt.inseriti, "aggiornati": cnt.aggiornati,
            "ignorati": cnt.ignorati, "avvisi": cnt.avvisi, "scritto_il": doc.get("scritto_il")}


def _applica_atomico(a: Archivio, pid: str, locale: str, remoto: str, doc: dict, prima=None) -> dict:
    """Una sola transazione: o tutto o niente (I8). Errori imprevisti diventano messaggi leggibili."""
    try:
        # G5-01 (audit giro 5): barriera di consolidamento: se il file (per esempio incoerente) lasciasse l'archivio
        # in uno stato non valido, non si applica nulla
        with dominio.transazione_verificata(a, "Sincronizzazione"):
            if prima is not None:
                prima()
            return _applica_dati(a, pid, locale, remoto, doc)
    except (ErroreDominio, ErroreArchivio):
        raise  # G57-02 (audit giro 57): un errore dell'archivio non è attribuito al file di scambio
    except (sqlite3.IntegrityError, sqlite3.DataError, KeyError, TypeError, ValueError, AttributeError) as e:
        # dati del file che violano i vincoli o i tipi dell'archivio
        raise ErroreDominio(f"Il file di scambio contiene dati non applicabili ({type(e).__name__}: {e}). "
                            "Nessuna modifica applicata.")
    except sqlite3.Error as e:
        # G58-01 (audit giro 58): un errore del database stesso (pieno, non scrivibile, bloccato, errore di I/O) non
        # dipende dal file ricevuto: lo si dice come errore dell'archivio, senza il testo interno
        raise ErroreArchivio(f"Il programma non è riuscito a scrivere nell'archivio ({type(e).__name__}): nessuna "
                             "modifica applicata. Controlla lo spazio su disco e riprova.") from None


# ---------------------------------------------------------------- operazioni pubbliche

def leggi_e_applica(a: Archivio, percorso_id: str, cartella: Path | None = None) -> dict:
    locale = dominio.ruolo_corrente(a)
    remoto = altro_ruolo(locale)
    if a.riga("SELECT 1 FROM percorso WHERE id = ?", (percorso_id,)) is None:
        raise ErroreDominio("Questo percorso non è presente in questo archivio: per riceverlo dal file "
                            "dell'altro ruolo usa l'importazione del percorso.", 404)
    cart = _cartella(a, percorso_id, cartella)
    file = _dentro(cart, nome_file(percorso_id, remoto))
    if not file.exists():
        return {"esito": "assente", "inseriti": 0, "aggiornati": 0, "ignorati": 0, "avvisi": [],
                "scritto_il": None,
                "messaggio": f"Il file del {remoto} non c'è ancora nella cartella di scambio: nulla da applicare."}
    doc = _leggi_documento(file, percorso_id, remoto)
    return _applica_atomico(a, percorso_id, locale, remoto, doc)


@dominio.atomica
def importa_percorso(a: Archivio, cartella: Path, file, motivazione_deroga: str = "") -> dict:
    """Crea il percorso locale dal file dell'altro ruolo (stesso id, creato_da dell'altro, senza modello
    nazionale) e poi applica il file. G5-05 (audit giro 5): tutto in una sola transazione: nessun'altra richiesta
    vede il percorso a metà, e un errore annulla anche la sua creazione (niente cancellazione compensativa)."""
    locale = dominio.ruolo_corrente(a)
    remoto = altro_ruolo(locale)
    cartella = Path(cartella)
    if not cartella.is_dir():
        raise ErroreDominio(f"La cartella di scambio '{cartella}' non esiste o non è raggiungibile.", 404)
    nome = Path(file).name
    if Path(file).is_absolute() and Path(file).resolve().parent != cartella.resolve():
        raise ErroreDominio("Il file di scambio deve stare nella cartella di scambio indicata.")
    # G4-06 (audit giro 4): stessa difesa della sincronizzazione: il file letto (anche tramite collegamento
    # simbolico) deve trovarsi dentro la cartella di scambio
    file = _dentro(cartella, nome)
    if not file.exists():
        raise ErroreDominio(f"Il file di scambio '{nome}' non c'è nella cartella '{cartella}'.", 404)
    doc = _leggi_documento(file, None, remoto)
    if nome != nome_file(doc["percorso_id"], remoto):
        raise ErroreDominio(f"Il file di scambio '{nome}' rifiutato (controllo: nome): il nome non corrisponde al "
                            "percorso e al ruolo che contiene. Nessuna modifica applicata.")
    pid = doc.get("percorso_id")
    if not isinstance(pid, str) or not pid:
        raise ErroreDominio(f"File di scambio '{file.name}' rifiutato (controllo: percorso): manca l'id.")
    if a.riga("SELECT 1 FROM percorso WHERE id = ?", (pid,)):
        raise ErroreDominio("Questo percorso è già presente in questo archivio: usa la sincronizzazione.", 409)
    perc = doc["dati"].get("percorso") or {}
    if not perc or perc.get("creato_da") != remoto:
        raise ErroreDominio(f"Il file di scambio '{file.name}' non contiene i dati del percorso (li scrive solo "
                            "chi l'ha creato): impossibile importarlo.")
    dati_perc = {k: perc.get(k) for k in dominio.CAMPI_PERCORSO_CONDIVISI}
    for k in ("scuola", "nome_tutor", "nome_neoassunto", "classe_concorso"):
        dati_perc[k] = dati_perc[k] or ""
    dati_perc["cartella_scambio"] = str(cartella)
    dati_perc["motivazione_deroga"] = motivazione_deroga  # G2-05: anche l'importazione rispetta il limite annuale
    dominio.crea_percorso(a, locale, dati_perc, id_percorso=pid, con_modello=False)

    def imposta_autore():
        # crea_percorso mette creato_da = ruolo locale: lo correggo; rev = 0 cosi' il file viene applicato
        a.esegui("UPDATE percorso SET creato_da = ?, rev = 0 WHERE id = ?", (remoto, pid))

    riepilogo = _applica_atomico(a, pid, locale, remoto, doc, prima=imposta_autore)
    riepilogo["percorso_id"] = pid
    riepilogo["importato"] = True
    return riepilogo


def sincronizza(a: Archivio, percorso_id: str) -> dict:
    """leggi_e_applica e poi scrivi."""
    # G26-04 (audit giro 26): una sola cartella per tutta l'operazione: si legge e si scrive nella cartella valida
    # all'inizio, anche se nel frattempo il percorso ne indica un'altra (varrà dalla sincronizzazione successiva)
    cartella = _cartella(a, percorso_id, None)
    riepilogo = leggi_e_applica(a, percorso_id, cartella)
    riepilogo["file_scritto"] = str(scrivi(a, percorso_id, cartella))
    return riepilogo
