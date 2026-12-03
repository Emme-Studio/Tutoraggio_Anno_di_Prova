"""Regole di dominio: validazione, proprietà per ruolo, scadenze, contatori.

Ogni rifiuto solleva ErroreDominio con un messaggio leggibile (disciplina §4.5).
"""

from __future__ import annotations

import calendar
import contextlib
import functools
import json as _json
import math
import re
import uuid
from datetime import date, datetime, timedelta, timezone
from decimal import Context, Decimal, localcontext

from . import modello_nazionale as mn
from .db import Archivio

RUOLI = ("tutor", "neoassunto")
PROPRIETARI = ("tutor", "neoassunto", "entrambi", "scuola")
STATI = ("da_fare", "in_corso", "fatto", "non_applicabile")
NATURE = ("documento", "norma", "stimata", "utente", "nessuna")
# G22-02 (audit giro 22), D-054: nature che solo il programma assegna (modello nazionale, scadenze calcolate, archivi
# precedenti alla v21); creando o modificando un compito non si assegnano, si conservano soltanto
NATURE_RISERVATE = ("documento", "norma", "stimata")
ORIGINI = ("modello_nazionale", "utente", "ai_approvato")
CATEGORIE_ORE = tuple(mn.ORE_NAZIONALI)
CATEGORIE_DEL_RUOLO = {"tutor": {"peer_to_peer"}, "neoassunto": {"incontri", "laboratori", "online"}}
CAMPI_DEFINIZIONE = ("fase", "titolo", "descrizione", "proprietario", "scadenza", "natura_scadenza", "fonte",
                     "consegna_a", "note", "documento_tipo", "ore", "eliminato")
ETICHETTE_RUOLO = {"tutor": "tutor", "neoassunto": "neoassunto", "entrambi": "tutor e neoassunto",
                   "scuola": "scuola (segreteria o dirigente)"}


class ErroreDominio(Exception):
    def __init__(self, messaggio: str, codice: int = 400):
        super().__init__(messaggio)
        self.messaggio = messaggio
        self.codice = codice


class JSONNonAmmesso(ValueError):
    """G48-02, G48-03 (audit giro 48): testo che il decodificatore standard di Python accetterebbe ma che non è JSON
    univoco: una chiave ripetuta nello stesso oggetto, una costante fuori dalla grammatica (NaN, Infinity,
    -Infinity) o un annidamento troppo profondo per essere decodificato. È un ValueError, così chi già intercetta il
    JSON non valido rifiuta anche questi casi con il proprio messaggio."""


def _oggetto_senza_ripetizioni(coppie):
    oggetto = {}
    for chiave, valore in coppie:
        if chiave in oggetto:
            raise JSONNonAmmesso(f"la chiave {chiave[:40]!r} compare due volte nello stesso oggetto")
        oggetto[chiave] = valore
    return oggetto


def _costante_non_json(nome):
    raise JSONNonAmmesso(f"«{nome}» non è un valore ammesso dal formato JSON")


def _numero_json(testo: str) -> float:
    valore = float(testo)
    if not math.isfinite(valore):  # «1e400» è JSON valido ma diventerebbe infinito: stessa forma di NaN e Infinity
        raise JSONNonAmmesso(f"il numero {testo[:40]} è fuori dall'intervallo rappresentabile")
    return valore


def _intero_json(testo: str) -> int:
    try:
        return int(testo)
    except ValueError:  # G49-01 (audit giro 49): oltre il limite di cifre dell'interprete (4300 per impostazione)
        raise JSONNonAmmesso("un numero intero ha più cifre di quante il programma ne possa leggere") from None


def carica_json(testo: str):
    """G48-02, G48-03: decodifica rigorosa, per ogni JSON che arriva da fuori (risposte dei servizi e del ponte, file
    di scambio, backup, impostazioni). Solleva JSONNonAmmesso, che è un ValueError, oltre agli errori di sintassi."""
    try:
        return _json.loads(testo, object_pairs_hook=_oggetto_senza_ripetizioni, parse_constant=_costante_non_json,
                           parse_float=_numero_json, parse_int=_intero_json)
    except RecursionError:
        raise JSONNonAmmesso("strutture annidate troppo in profondità") from None


def atomica(funzione):
    """G4-01/G4-02 (audit giro 4): un'operazione che legge le sue precondizioni e poi scrive si esegue tutta in una
    transazione (BEGIN IMMEDIATE + blocco dell'archivio): nessun'altra richiesta del server, che ha più thread, può
    inserirsi fra il controllo e la scrittura. Le transazioni sono rientranti (D-034)."""
    @functools.wraps(funzione)
    def esegui(a, *args, **kwargs):
        with a.transazione():
            return funzione(a, *args, **kwargs)
    return esegui


@contextlib.contextmanager
def transazione_verificata(a, cosa: str = "Operazione"):
    """G5-01/G5-05 (audit giro 5): barriera di consolidamento per le operazioni composte (scambio, importazione).
    Tutto avviene in una transazione; prima del commit si riapplica valida_integrita e, se l'operazione ha introdotto
    violazioni nuove, si annulla tutto. Le violazioni già presenti prima (introdotte da altro) non bloccano
    l'operazione: si confrontano gli elenchi prima e dopo."""
    with a.transazione():
        prima = set(valida_integrita(a))
        yield
        nuove = [e for e in valida_integrita(a) if e not in prima]
        if nuove:
            raise ErroreDominio(f"{cosa} annullata: porterebbe l'archivio in uno stato non valido "
                                f"({'; '.join(nuove[:3])}{' …' if len(nuove) > 3 else ''}). Nessuna modifica applicata.")


def adesso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def nuovo_id() -> str:
    return str(uuid.uuid4())


def _intero(valore, messaggio: str) -> int:
    """Audit giro 2 (nota su R11): un intero si accetta solo se lo è davvero. Niente troncamenti silenziosi
    (50.7 → 50) e niente booleani (True → 1)."""
    if isinstance(valore, bool):
        raise ErroreDominio(messaggio)
    if isinstance(valore, int):
        return valore
    if isinstance(valore, float) and math.isfinite(valore) and valore.is_integer():
        return int(valore)
    if isinstance(valore, str) and re.fullmatch(r"\s*-?\d+\s*", valore):
        try:  # G43-03 (audit giro 43): un testo di migliaia di cifre supera il limite di conversione di Python
            return int(valore)
        except (ValueError, OverflowError):
            raise ErroreDominio(messaggio) from None
    raise ErroreDominio(messaggio)


def _numero(valore, messaggio: str) -> float:
    """Numero finito (niente NaN, infinito o booleani)."""
    if isinstance(valore, bool):
        raise ErroreDominio(messaggio)
    try:
        x = float(valore)
    except (TypeError, ValueError, OverflowError):  # G12-02 (audit giro 12): anche un intero troppo grande
        raise ErroreDominio(messaggio) from None
    if not math.isfinite(x):
        raise ErroreDominio(messaggio)
    return x


def _percentuale(valore) -> int:
    """R11 (audit giro 1): solo un valore assente vale 100; 0 è un valore non valido, non "tempo pieno"."""
    if valore in (None, ""):
        return 100
    return _intero(valore, "La percentuale di orario deve essere un numero intero tra 1 e 100.")


# G8-05 / G9-06 (audit giri 8 e 9): caratteri di controllo (a capo e tabulazione esclusi), surrogati isolati (non
# sono caratteri: SQLite non li sa scrivere in UTF-8) e i non-caratteri U+FFFE e U+FFFF (Excel non li accetta).
RE_CONTROLLO = re.compile("[\x00-\x08\x0b\x0c\x0e-\x1f\x7f\ud800-\udfff\ufffe\uffff]")


def controlla_testo(valore: str, etichetta: str) -> str:
    """G8-05 (audit giro 8): regola unica dei testi dell'utente: niente caratteri invisibili non ammessi (a capo e
    tabulazioni sì). Excel e il calendario non li accettano, e nessuno li scrive a mano: vengono da copie o file
    alterati."""
    if RE_CONTROLLO.search(valore):
        raise ErroreDominio(f"Il campo «{etichetta}» contiene caratteri non ammessi (invisibili o di controllo): "
                            "riscrivilo o incollalo di nuovo come testo semplice.")
    return valore


def valida_testo(valore, etichetta: str, obbligatorio: str | None = None) -> str:
    """G9-02 (audit giro 9): regola unica di ogni campo di testo ricevuto, su ogni canale (API, scambio, ripristino,
    proposte): assente → testo vuoto; un tipo diverso dal testo (lista, numero, booleano) → messaggio, mai un errore
    imprevisto; caratteri non ammessi → messaggio; spazi ai bordi tolti. Con `obbligatorio` (il messaggio da mostrare)
    il testo non può restare vuoto."""
    if valore is None:
        valore = ""
    if not isinstance(valore, str):
        raise ErroreDominio(f"Il campo «{etichetta}» deve essere un testo.")
    out = controlla_testo(valore, etichetta).strip()
    if obbligatorio and not out:
        raise ErroreDominio(obbligatorio)
    return out


def valida_flag(valore, etichetta: str) -> int:
    """G9-01 (audit giro 9): regola unica dei contrassegni sì/no (eliminato, eliminata): solo 0, 1 o un booleano JSON.
    Una stringa come "false", un 2 o un 1.0 non si interpretano: si rifiutano."""
    if isinstance(valore, bool):
        return int(valore)
    if type(valore) is int and valore in (0, 1):
        return valore
    raise ErroreDominio(f"Il campo «{etichetta}» deve valere 0 oppure 1 (ricevuto: {valore!r}).")


_RE_DATA = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


def _data(valore, campo: str) -> str | None:
    """Data nel solo formato AAAA-MM-GG. G9-05 (audit giro 9): date.fromisoformat da Python 3.11 accetta anche
    «20261031» e «2026-W44-6»: il formato si controlla prima, con un'espressione esatta."""
    if valore is None or valore == "":
        return None
    errore = f"Il campo '{campo}' deve essere una data nel formato AAAA-MM-GG (ricevuto: {valore!r})."
    if not isinstance(valore, str) or not _RE_DATA.fullmatch(valore):  # G8-03: 20261031 o True non sono date
        raise ErroreDominio(errore)
    try:
        return date.fromisoformat(valore).isoformat()
    except ValueError:
        raise ErroreDominio(errore)


# ---------------------------------------------------------------- profilo

def leggi_profilo(a: Archivio) -> dict | None:
    return a.riga("SELECT ruolo, nome, id_installazione FROM profilo WHERE id = 1")


@atomica
def imposta_profilo(a: Archivio, ruolo: str, nome: str) -> dict:
    if not isinstance(ruolo, str) or ruolo not in RUOLI:
        raise ErroreDominio("Il ruolo deve essere 'tutor' oppure 'neoassunto'.")
    nome = valida_testo(nome, "nome", "Il nome non può essere vuoto.")
    esistente = leggi_profilo(a)
    if esistente and esistente["ruolo"] != ruolo:
        raise ErroreDominio("Il ruolo di questa installazione è già impostato e non si può cambiare: "
                            "per l'altro ruolo serve un'altra installazione.", 409)
    if esistente:
        a.esegui("UPDATE profilo SET nome = ? WHERE id = 1", (nome,))
    else:
        a.esegui("INSERT INTO profilo (id, ruolo, nome, id_installazione) VALUES (1, ?, ?, ?)",
                 (ruolo, nome, nuovo_id()))
    return leggi_profilo(a)


def ruolo_corrente(a: Archivio) -> str:
    p = leggi_profilo(a)
    if not p:
        raise ErroreDominio("Profilo non ancora impostato: completare il primo avvio.", 409)
    return p["ruolo"]


# ---------------------------------------------------------------- scadenze calcolate

def scadenza_secondo_mese(presa_servizio: str) -> str:
    """Lettura prudente di 'entro il secondo mese dalla presa di servizio' (D-016):
    data di presa di servizio + 2 mesi - 1 giorno. 01/09 -> 31/10; 15/09 -> 14/11."""
    d = date.fromisoformat(presa_servizio)
    mese = d.month + 2
    anno = d.year + (mese - 1) // 12
    mese = (mese - 1) % 12 + 1
    giorno = min(d.day, calendar.monthrange(anno, mese)[1])
    return (date(anno, mese, giorno) - timedelta(days=1)).isoformat()


def finestra_anno(anno_scolastico: str) -> tuple[str, str]:
    """Primo e ultimo mese (AAAA-MM) dell'anno scolastico: settembre AAAA – agosto AAAA+1."""
    inizio = int(anno_scolastico[:4])
    return f"{inizio:04d}-09", f"{inizio + 1:04d}-08"


def data_nell_anno(data_iso: str, anno_scolastico: str) -> bool:
    """G41-01 (audit giro 41): una data (AAAA-MM-GG) appartiene all'anno scolastico, dal 1° settembre al 31 agosto."""
    da, a = finestra_anno(anno_scolastico)
    return f"{da}-01" <= str(data_iso or "") <= f"{a}-31"


def mese_nell_anno(mese: str, anno_scolastico: str) -> bool:
    """G2-01 (audit giro 2): un'unica regola per inserimento, riepilogo, scambio e ripristino."""
    if not re.fullmatch(r"[0-9]{4}-(0[1-9]|1[0-2])", str(mese or "")):  # G23-03: solo cifre 0-9
        return False
    da, a = finestra_anno(anno_scolastico)
    return da <= mese <= a


def scadenza_31_agosto(anno_scolastico: str) -> str:
    return date(int(anno_scolastico[:4]) + 1, 8, 31).isoformat()


_REGOLE_MODELLO = {m["codice_modello"]: m["scadenza_regola"] for m in mn.COMPITI}


def scadenza_derivata_attesa(compito: dict, percorso: dict) -> tuple[bool, str | None]:
    """G4-03 (audit giro 4): una scadenza che il programma calcola dal percorso deve corrispondere al percorso:
    31 agosto dell'anno (termine previsto dall'art. 14, comma 6, del DM 226/2022; natura «norma») e secondo mese dalla
    presa di servizio (natura «stimata»). Restituisce (si_applica, attesa)."""
    regola = _REGOLE_MODELLO.get(compito.get("codice_modello"))
    natura = compito.get("natura_scadenza")
    if regola == "31_agosto" and natura == "norma":
        return True, scadenza_31_agosto(percorso["anno_scolastico"])
    if regola == "secondo_mese" and natura == "stimata":
        presa = percorso.get("data_presa_servizio")
        return True, scadenza_secondo_mese(presa) if presa else None
    return False, None


def valida_codice_modello(valore) -> str | None:
    """G9-01, stessa forma (§4.2): il codice del modello nazionale è assente oppure uno dei codici del modello; un
    altro tipo (lista, numero) non si interpreta."""
    if valore is None:
        return None
    if not isinstance(valore, str) or valore not in _REGOLE_MODELLO:
        raise ErroreDominio(f"Codice del modello nazionale non valido: {valore!r}.")
    return valore


def valida_ordine(valore) -> int:
    """G9-01, stessa forma (§4.2): l'ordine di un compito è un intero non negativo, scritto come intero (niente
    1.5 → 1, niente "3" o "x", niente booleani). Assente vale 0."""
    if valore is None:
        return 0
    if type(valore) is not int or not 0 <= valore <= MAX_INTERO_SQLITE:  # G13-02, §4.2: anche il massimo SQLite
        raise ErroreDominio(f"L'ordine di un compito deve essere un intero non negativo (ricevuto: {valore!r}).")
    return valore


def scadenza_derivata_coerente(compito: dict, percorso: dict) -> bool:
    si, attesa = scadenza_derivata_attesa(compito, percorso)
    return (not si) or (attesa is not None and compito.get("scadenza") == attesa)


# ---------------------------------------------------------------- percorso

_RE_ANNO = re.compile(r"([0-9]{4})/([0-9]{2})")  # G23-03 (audit giro 23): le cifre del vincolo SQLite, non \d


def _cartella_testo(v) -> str | None:
    """Percorso della cartella di scambio: un testo o niente (G7-05)."""
    if v is None or v == "":
        return None
    if not isinstance(v, str):
        raise ErroreDominio("La cartella di scambio deve essere un percorso scritto come testo.")
    return controlla_testo(v, "cartella di scambio")


def _valida_anno(anno: str) -> str:
    if not isinstance(anno, str):  # G7-05 (audit giro 7): tipi JSON inattesi → messaggio, non errore imprevisto
        anno = ""
    m = _RE_ANNO.fullmatch(anno.strip())
    # G10-05 (audit giro 10): l'anno di inizio deve permettere i calcoli derivati (31 agosto dell'anno dopo)
    if not m or not 1 <= int(m.group(1)) <= 9998 or (int(m.group(1)) + 1) % 100 != int(m.group(2)):
        raise ErroreDominio("L'anno scolastico va scritto come AAAA/AA con le cifre da 0 a 9, per esempio 2026/27.")
    return anno.strip()


# ---------------------------------------------------------------- regole uniche (audit giro 3, I10)
# Ogni regola sui dati persistenti esiste UNA volta, qui, ed è chiamata da tutti i canali: interfaccia/API,
# file di scambio, ripristino di un backup (valida_integrita) e approvazione delle proposte AI.

_RE_UUID4 = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$")
_RE_MESE = re.compile(r"[0-9]{4}-(0[1-9]|1[0-2])")  # G23-03: solo cifre 0-9 (con fullmatch)
TIPI_POSTO = ("comune", "sostegno")
_TESTI_PERCORSO = ("scuola", "nome_tutor", "nome_neoassunto", "classe_concorso")


def valida_uuid4(valore, cosa: str = "percorso") -> str:
    """G3-05 (audit giro 3): l'identificativo del percorso entra nel nome dei file di scambio, quindi deve essere
    un UUID4 canonico (minuscolo, con trattini): niente '/', '..' o altri caratteri."""
    if not isinstance(valore, str) or not _RE_UUID4.fullmatch(valore):  # G4-06: fullmatch, niente "a capo" finale
        raise ErroreDominio(f"Identificativo del {cosa} non valido.")
    return valore


def normalizza_percorso(dati: dict, completo: bool = False) -> dict:
    """Campi condivisi del percorso, validati e in forma canonica. Con completo=True li esige tutti."""
    out = {}
    if completo or "anno_scolastico" in dati:
        out["anno_scolastico"] = _valida_anno(dati.get("anno_scolastico"))
    if completo or "tipo_posto" in dati:
        if dati.get("tipo_posto") not in TIPI_POSTO:
            raise ErroreDominio("Indicare il tipo di posto: 'comune' oppure 'sostegno'.")
        out["tipo_posto"] = dati["tipo_posto"]
    if completo or "percentuale_orario" in dati:
        perc = _percentuale(dati.get("percentuale_orario"))
        if not 1 <= perc <= 100:
            raise ErroreDominio("La percentuale di orario deve essere tra 1 e 100.")
        out["percentuale_orario"] = perc
    if completo or "data_presa_servizio" in dati:
        out["data_presa_servizio"] = _data(dati.get("data_presa_servizio"), "data_presa_servizio")
        if out["data_presa_servizio"]:
            try:  # G10-05 (audit giro 10): la data deve permettere il calcolo della scadenza del secondo mese
                scadenza_secondo_mese(out["data_presa_servizio"])
            except ValueError:
                raise ErroreDominio("La data di presa di servizio non permette di calcolare le scadenze "
                                    "(fuori dall'intervallo di date gestibile).")
    for k in _TESTI_PERCORSO:
        if completo or k in dati:
            out[k] = valida_testo(dati.get(k), k)
    return out


def controlla_limite_percorsi(a: Archivio, ruolo: str, anno: str, escluso: str | None = None,
                              motivazione: str = "") -> None:
    """Limite unico per creazione, cambio d'anno (locale o dallo scambio), importazione e ripristino.
    Tutor: al massimo tre neoassunti per anno scolastico salvo motivazione (DM 226/2022 art. 12 c. 1; R04, G2-05,
    G3-02). Neoassunto: un solo percorso per installazione."""
    if ruolo == "neoassunto":
        n = a.riga("SELECT COUNT(*) AS n FROM percorso WHERE id IS NOT ?", (escluso,))["n"]
        if n >= 1:
            raise ErroreDominio("L'installazione del neoassunto contiene un solo percorso.", 409)
        return
    n = a.riga("SELECT COUNT(*) AS n FROM percorso WHERE anno_scolastico = ? AND id IS NOT ?", (anno, escluso))["n"]
    if n >= mn.TUTOR_MAX_NEOASSUNTI and not valida_testo(motivazione, "motivazione della deroga"):
        raise ErroreDominio(f"Il DM 226/2022 (art. 12 c. 1) prevede al massimo {mn.TUTOR_MAX_NEOASSUNTI} "
                            f"neoassunti per tutor, salvo motivata impossibilità: per il {anno} ne segui già "
                            f"{n}. Se la scuola ti ha assegnato un altro neoassunto, scrivi la motivazione nel "
                            "campo «Motivazione della deroga».", 409)


def mesi_estranei(a: Archivio, pid: str, anno: str) -> list[str]:
    """Mesi con giorni registrati (non eliminati) che non appartengono all'anno scolastico indicato."""
    return [r["mese"] for r in a.righe("SELECT mese FROM giorni_servizio WHERE percorso_id = ? AND eliminato = 0 "
                                       "ORDER BY mese", (pid,)) if not mese_nell_anno(r["mese"], anno)]


def controlla_cambio_anno(a: Archivio, pid: str, nuovo_anno: str) -> None:
    """D-030 (sostituisce D-029; G3-01): l'anno scolastico non cambia finché ci sono giorni di mesi che non
    appartengono al nuovo anno. Così ogni archivio raggiungibile resta valido e ripristinabile."""
    estranei = mesi_estranei(a, pid, nuovo_anno)
    if estranei:
        raise ErroreDominio(f"Non posso portare il percorso al {nuovo_anno}: ci sono giorni di servizio registrati "
                            f"per mesi che non appartengono a quell'anno ({', '.join(estranei)}). Il neoassunto "
                            "deve prima correggerli o eliminarli nella sezione Giorni di servizio; poi si può "
                            "cambiare l'anno.", 409)


def valida_giorni(mese, servizio, didattici) -> tuple[int, int]:
    """Un mese di giorni di servizio: formato AAAA-MM, interi, servizio entro la durata del mese, didattici entro
    il servizio (G3-03: la stessa regola per inserimento, scambio e ripristino)."""
    if not isinstance(mese, str) or not _RE_MESE.fullmatch(mese):
        raise ErroreDominio("Il mese va scritto come AAAA-MM.")
    s = _intero(servizio, "I giorni devono essere numeri interi.")
    d = _intero(didattici, "I giorni devono essere numeri interi.")
    giorni_mese = calendar.monthrange(int(mese[:4]), int(mese[5:]))[1]
    if not 0 <= s <= giorni_mese:
        raise ErroreDominio(f"I giorni di servizio di {mese} devono essere tra 0 e {giorni_mese}.")
    if not 0 <= d <= s:
        raise ErroreDominio("I giorni di attività didattica non possono superare i giorni di servizio.")
    return s, d


def valida_attivita(categoria, registrata_da, data_att, ore) -> tuple[str, float]:
    """Una registrazione di ore di formazione, da qualunque canale arrivi."""
    if categoria not in CATEGORIE_ORE:
        raise ErroreDominio("Categoria oraria non valida.")
    if registrata_da not in RUOLI or categoria not in CATEGORIE_DEL_RUOLO[registrata_da]:
        chi = "il tutor (nel registro peer to peer)" if categoria == "peer_to_peer" else "il neoassunto"
        raise ErroreDominio(f"Le ore di '{categoria}' le registra {chi}.", 403)
    ore = _numero(ore, "Le ore devono essere un numero.")
    if not 0 < ore <= 12:  # limite interno del programma per una singola registrazione, non una soglia del DM
        raise ErroreDominio("Le ore di una singola attività devono essere maggiori di 0 e al massimo 12.")
    d = _data(data_att, "data")
    if d is None:
        raise ErroreDominio("Indicare la data dell'attività.")
    return d, ore


CAMPO_NOME_DEL_RUOLO = {"tutor": "nome_tutor", "neoassunto": "nome_neoassunto"}


def _nome_del_creatore(a: Archivio, campi: dict, ruolo: str) -> None:
    """G23-06 (audit giro 23): il percorso porta almeno il nome di chi lo crea (contratto §1.2). Se non è indicato si
    prende dal profilo dell'installazione (stesso ruolo); senza profilo, la creazione si rifiuta."""
    chiave = CAMPO_NOME_DEL_RUOLO[ruolo]
    if campi.get(chiave, "").strip():
        return
    profilo = leggi_profilo(a)
    if profilo and profilo["ruolo"] == ruolo and profilo["nome"].strip():
        campi[chiave] = profilo["nome"]
        return
    raise ErroreDominio(f"Indica il nome del {ETICHETTE_RUOLO[ruolo].lower()}: il percorso porta almeno il nome di chi "
                        "lo crea.")


def crea_percorso(a: Archivio, ruolo: str, dati: dict, id_percorso: str | None = None,
                  con_modello: bool = True) -> dict:
    campi = normalizza_percorso(dati, completo=True)
    if con_modello:
        _nome_del_creatore(a, campi, ruolo)
    anno, presa = campi["anno_scolastico"], campi["data_presa_servizio"]
    motivazione = valida_testo(dati.get("motivazione_deroga"), "motivazione della deroga")
    pid = valida_uuid4(id_percorso) if id_percorso is not None else nuovo_id()
    with a.transazione():
        controlla_limite_percorsi(a, ruolo, anno, None, motivazione)
        a.esegui(
            """INSERT INTO percorso (id, anno_scolastico, scuola, nome_tutor, nome_neoassunto, tipo_posto,
               classe_concorso, data_presa_servizio, percentuale_orario, cartella_scambio, creato_da, aggiornato_il,
               motivazione_deroga)
               VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (pid, anno, campi["scuola"], campi["nome_tutor"], campi["nome_neoassunto"], campi["tipo_posto"],
             campi["classe_concorso"], presa, campi["percentuale_orario"], _cartella_testo(dati.get("cartella_scambio")),
             ruolo, adesso(), motivazione),
        )
        if con_modello:
            _istanzia_modello(a, pid, ruolo, anno, presa)
    return leggi_percorso(a, pid)


def _istanzia_modello(a: Archivio, pid: str, ruolo: str, anno: str, presa: str | None) -> None:
    for i, m in enumerate(mn.COMPITI):
        cid = nuovo_id()
        scadenza, natura, fonte = None, "nessuna", m["fonte"]
        if m["scadenza_regola"] == "secondo_mese" and presa:
            scadenza, natura = scadenza_secondo_mese(presa), "stimata"
            fonte += " (scadenza stimata dal programma: presa di servizio + 2 mesi - 1 giorno)"
        elif m["scadenza_regola"] == "31_agosto":
            scadenza, natura = scadenza_31_agosto(anno), "norma"
        a.esegui(
            """INSERT INTO compito (id, percorso_id, codice_modello, fase, titolo, descrizione, proprietario,
               scadenza, natura_scadenza, fonte, origine, creato_da, documento_tipo, ore, ordine, aggiornato_il)
               VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (cid, pid, m["codice_modello"], m["fase"], m["titolo"], m["descrizione"], m["proprietario"],
             scadenza, natura, fonte, "modello_nazionale", ruolo, m["documento_tipo"], m["ore"], i, adesso()),
        )
        registra_proprietario(a, cid, 1, m["proprietario"])


def leggi_percorso(a: Archivio, pid: str) -> dict:
    p = a.riga("SELECT * FROM percorso WHERE id = ?", (pid,))
    if not p:
        raise ErroreDominio("Percorso non trovato.", 404)
    return p


def elenco_percorsi(a: Archivio) -> list[dict]:
    return a.righe("SELECT * FROM percorso ORDER BY aggiornato_il")


CAMPI_PERCORSO_CONDIVISI = ("anno_scolastico", "scuola", "nome_tutor", "nome_neoassunto", "tipo_posto",
                            "classe_concorso", "data_presa_servizio", "percentuale_orario")


@atomica
def aggiorna_percorso(a: Archivio, ruolo: str, pid: str, dati: dict) -> dict:
    p = leggi_percorso(a, pid)
    nuovi = {}
    if "cartella_scambio" in dati:  # locale, mai scambiata
        nuovi["cartella_scambio"] = _cartella_testo(dati["cartella_scambio"])
    grezzi = {k: v for k, v in dati.items() if k in CAMPI_PERCORSO_CONDIVISI}
    if grezzi and p["creato_da"] != ruolo:
        raise ErroreDominio(f"I dati del percorso li modifica chi lo ha creato ({p['creato_da']}). "
                            "Chiedi a lui la modifica: arriverà con la condivisione.", 403)
    condivisi = normalizza_percorso(grezzi)
    chiave_nome = CAMPO_NOME_DEL_RUOLO[p["creato_da"]]
    if chiave_nome in condivisi and not condivisi[chiave_nome].strip():
        # G23-06 (audit giro 23): il nome di chi ha creato il percorso non si svuota
        raise ErroreDominio(f"Il nome del {ETICHETTE_RUOLO[p['creato_da']].lower()} non può restare vuoto: il percorso "
                            "porta almeno il nome di chi lo ha creato.")
    nuovi.update(condivisi)
    if not nuovi:
        return p
    with a.transazione():
        cambia_anno = "anno_scolastico" in condivisi and condivisi["anno_scolastico"] != p["anno_scolastico"]
        if cambia_anno:
            controlla_cambio_anno(a, pid, condivisi["anno_scolastico"])
            # G24-03 (audit giro 24): cambiando anno si può dare la motivazione della deroga che il limite chiede
            # (dato locale, non condiviso); senza cambio d'anno la motivazione inviata non si usa
            motivazione = p["motivazione_deroga"]
            if "motivazione_deroga" in dati:
                motivazione = valida_testo(dati["motivazione_deroga"], "motivazione della deroga")
            controlla_limite_percorsi(a, ruolo, condivisi["anno_scolastico"], pid, motivazione)
            if motivazione != p["motivazione_deroga"]:
                nuovi["motivazione_deroga"] = motivazione
        sets = ", ".join(f"{k} = ?" for k in nuovi)
        rev = prossima_revisione(p["rev"], "il percorso") if condivisi else p["rev"]  # G14-02
        a.esegui(f"UPDATE percorso SET {sets}, rev = ?, aggiornato_il = ? WHERE id = ?",
                 (*nuovi.values(), rev, adesso(), pid))
        if "data_presa_servizio" in condivisi:
            _ricalcola_scadenze_stimate(a, ruolo, pid)
        if cambia_anno:
            _ricalcola_scadenze_norma(a, ruolo, pid)
    return leggi_percorso(a, pid)


def _ricalcola_scadenze_norma(a: Archivio, ruolo: str, pid: str) -> None:
    """R03 (audit giro 1): le scadenze di norma che dipendono dall'anno scolastico seguono l'anno."""
    p = leggi_percorso(a, pid)
    codici = [m["codice_modello"] for m in mn.COMPITI if m["scadenza_regola"] == "31_agosto"]
    for c in a.righe(f"SELECT * FROM compito WHERE percorso_id = ? AND codice_modello IN ({','.join('?'*len(codici))})",
                     (pid, *codici)):
        if c["natura_scadenza"] != "norma" or c["creato_da"] != ruolo:
            continue
        a.esegui("UPDATE compito SET scadenza=?, rev_definizione=?, aggiornato_il=? WHERE id=?",
                 (scadenza_31_agosto(p["anno_scolastico"]), prossima_revisione(c["rev_definizione"], "un compito"),
                  adesso(), c["id"]))


def _ricalcola_scadenze_stimate(a: Archivio, ruolo: str, pid: str) -> None:
    p = leggi_percorso(a, pid)
    codici = [m["codice_modello"] for m in mn.COMPITI if m["scadenza_regola"] == "secondo_mese"]
    for c in a.righe(f"SELECT * FROM compito WHERE percorso_id = ? AND codice_modello IN ({','.join('?'*len(codici))})",
                     (pid, *codici)):
        if c["natura_scadenza"] not in ("stimata", "nessuna") or c["creato_da"] != ruolo:
            continue  # una scadenza letta in un documento o inserita a mano non si tocca
        base = next(m for m in mn.COMPITI if m["codice_modello"] == c["codice_modello"])["fonte"]
        if p["data_presa_servizio"]:
            sc, nat = scadenza_secondo_mese(p["data_presa_servizio"]), "stimata"
            fonte = base + " (scadenza stimata dal programma: presa di servizio + 2 mesi - 1 giorno)"
        else:
            sc, nat, fonte = None, "nessuna", base
        a.esegui("UPDATE compito SET scadenza=?, natura_scadenza=?, fonte=?, rev_definizione=?, "
                 "aggiornato_il=? WHERE id=?",
                 (sc, nat, fonte, prossima_revisione(c["rev_definizione"], "un compito"), adesso(), c["id"]))


# ---------------------------------------------------------------- compiti

def valida_definizione(d: dict) -> dict:
    out = dict(d)
    # G7-05 (audit giro 7): i campi di testo devono essere testo (un booleano o una lista dall'API o da un file non
    # devono diventare un errore imprevisto)
    out["titolo"] = valida_testo(out.get("titolo"), "titolo", "Il titolo del compito non può essere vuoto.")
    for k in ("descrizione", "consegna_a", "note"):
        out[k] = valida_testo(out.get(k), k)
    if not isinstance(out.get("fase"), str) or out["fase"] not in mn.FASI:
        raise ErroreDominio(f"Fase non valida. Valori ammessi: {', '.join(mn.FASI)}.")
    if not isinstance(out.get("proprietario"), str) or out["proprietario"] not in PROPRIETARI:
        raise ErroreDominio("Indicare chi deve fare il compito: tutor, neoassunto, entrambi o scuola.")
    out["fonte"] = valida_testo(out.get("fonte"), "fonte", "Ogni compito deve indicare la fonte (norma, documento e "
                                                           "pagina, o 'inserito a mano').")
    out["scadenza"] = _data(out.get("scadenza"), "scadenza")
    # G12-03 (audit giro 12): il tipo si controlla PRIMA del valore predefinito (False, 0, [] non valgono «assente»)
    natura = out.get("natura_scadenza")
    if natura is not None and not isinstance(natura, str):
        raise ErroreDominio("Natura della scadenza non valida.")
    if natura is None or natura == "":
        natura = "utente" if out["scadenza"] else "nessuna"
    if natura not in NATURE:
        raise ErroreDominio("Natura della scadenza non valida.")
    if out["scadenza"] is None and natura != "nessuna":
        raise ErroreDominio("Una scadenza vuota deve avere natura 'nessuna': non si dichiara una data che non c'è.")
    if out["scadenza"] is not None and natura == "nessuna":
        raise ErroreDominio("Una scadenza indicata deve dire da dove viene (documento, norma, stimata, utente).")
    out["natura_scadenza"] = natura
    if out.get("documento_tipo") not in (None, "") and (not isinstance(out["documento_tipo"], str)
                                                        or out["documento_tipo"] not in mn.TIPI_DOCUMENTO):
        raise ErroreDominio("Tipo di documento non valido.")
    out["documento_tipo"] = out.get("documento_tipo") or None
    if out.get("ore") not in (None, ""):
        out["ore"] = _numero(out["ore"], "Le ore devono essere un numero.")
        if out["ore"] < 0:
            raise ErroreDominio("Le ore non possono essere negative.")
    else:
        out["ore"] = None
    return out


@atomica
def crea_compito(a: Archivio, ruolo: str, percorso_id: str, dati: dict, origine: str = "utente") -> dict:
    leggi_percorso(a, percorso_id)
    if origine not in ORIGINI:
        raise ErroreDominio("Origine non valida.")
    d = dict(dati)
    if origine == "utente" and (d.get("fonte") is None or (isinstance(d["fonte"], str) and not d["fonte"].strip())):
        d["fonte"] = f"inserito a mano dal {ruolo}"
    d = valida_definizione(d)
    if d["natura_scadenza"] in NATURE_RISERVATE:  # G22-02 (audit giro 22): D-054 vale per ogni canale
        raise ErroreDominio(f"Un nuovo compito non può avere una scadenza di natura «{d['natura_scadenza']}»: quella "
                            "natura la assegna solo il programma. Inserisci la data come tua (natura «utente»).")
    cid = nuovo_id()
    # G14-03 (audit giro 14): l'ordine nuovo si calcola e si valida in Python, prima dell'inserimento
    ultimo = valida_ordine(a.riga("SELECT COALESCE(MAX(ordine), 0) AS o FROM compito WHERE percorso_id = ?",
                                  (percorso_id,))["o"])
    if ultimo >= MAX_INTERO_SQLITE:
        raise ErroreDominio("Non è possibile aggiungere altri compiti a questo percorso: l'ordine dei compiti ha "
                            "raggiunto il massimo rappresentabile. Esporta i dati e segnala il caso.", 409)
    ordine = valida_ordine(ultimo + 1)
    a.esegui(
        """INSERT INTO compito (id, percorso_id, fase, titolo, descrizione, proprietario, scadenza, natura_scadenza,
           fonte, origine, creato_da, consegna_a, note, documento_tipo, ore, ordine, aggiornato_il)
           VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
        (cid, percorso_id, d["fase"], d["titolo"], d["descrizione"], d["proprietario"], d["scadenza"],
         d["natura_scadenza"], d["fonte"], origine, ruolo, d["consegna_a"], d["note"], d["documento_tipo"],
         d["ore"], ordine, adesso()),
    )
    registra_proprietario(a, cid, 1, d["proprietario"])
    return leggi_compito(a, cid)


def registra_proprietario(a: Archivio, cid: str, rev: int, proprietario: str) -> None:
    """D-035: annota il proprietario valido da questa revisione della definizione (solo se cambia)."""
    attuale = proprietario_a(a, cid, rev)
    if attuale != proprietario:
        a.esegui("INSERT OR REPLACE INTO storia_proprietario (compito_id, rev_definizione, proprietario) "
                 "VALUES (?,?,?)", (cid, rev, proprietario))


SENZA_PAGINE_FISSE = (".docx", ".txt", ".md")  # testo estratto come testo unico (pagina 1)


def senza_pagine_fisse(pagine, nome_originale: str) -> bool:
    """G51-04 (audit giro 51): regola unica del «testo unico». Un documento è un testo unico solo se è un formato
    senza pagine fisse (Word, testo, Markdown); un PDF di cui non si conoscono le pagine (illeggibile) non lo è."""
    return pagine is None and estensione_originale(nome_originale) in SENZA_PAGINE_FISSE


def estensione_originale(nome_originale: str) -> str:
    """G22-01 (audit giro 22): estensione del nome originale di un documento, in minuscolo («» se manca). È la regola
    unica: la usano il caricamento (che rifiuta un file il cui formato non coincide) e il controllo d'integrità."""
    nome = str(nome_originale or "")
    return "." + nome.rsplit(".", 1)[-1].lower() if "." in nome else ""


def limite_pagine_testo(pagine, nome_originale: str) -> int:
    """G6-03 (audit giro 6): numero massimo di righe di testo estratto di un documento (relazione documento-testo).
    PDF: le sue pagine; Word, testo e Markdown: un testo unico; altri formati o PDF non leggibili: nessuna."""
    if pagine is not None:
        return pagine
    return 1 if estensione_originale(nome_originale) in SENZA_PAGINE_FISSE else 0


def valida_storia_proprietario(storia, rev: int, proprietario: str) -> None:
    """G5-06 (audit giro 5): regola unica della storia dei proprietari (D-035), usata dallo scambio e da
    valida_integrita (quindi dal ripristino). La storia comincia dalla revisione 1, ha revisioni crescenti e non
    ripetute, nessuna oltre la revisione attuale della definizione, proprietari validi, e l'ultimo proprietario è
    quello della definizione attuale."""
    revisioni = [x for x, _ in storia]
    if (not storia or isinstance(rev, bool) or not isinstance(rev, int) or rev < 1
            or any(isinstance(x, bool) or not isinstance(x, int) for x in revisioni)
            or revisioni[0] != 1 or revisioni != sorted(set(revisioni)) or revisioni[-1] > rev
            or any(p not in PROPRIETARI for _, p in storia) or storia[-1][1] != proprietario):
        raise ErroreDominio("Storia dei proprietari incoerente con la definizione del compito.")


def leggi_storia(a: Archivio, cid: str) -> list[tuple[int, str]]:
    return [(r["rev_definizione"], r["proprietario"]) for r in a.righe(
        "SELECT rev_definizione, proprietario FROM storia_proprietario WHERE compito_id = ? ORDER BY rev_definizione",
        (cid,))]


def proprietario_a(a: Archivio, cid: str, rev: int) -> str | None:
    """D-035: proprietario del compito valido alla revisione `rev` della definizione (None se non noto)."""
    r = a.riga("SELECT proprietario FROM storia_proprietario WHERE compito_id = ? AND rev_definizione <= ? "
               "ORDER BY rev_definizione DESC LIMIT 1", (cid, rev))
    return r["proprietario"] if r else None


def leggi_compito(a: Archivio, cid: str) -> dict:
    c = a.riga("SELECT * FROM compito WHERE id = ?", (cid,))
    if not c:
        raise ErroreDominio("Compito non trovato.", 404)
    return c


@atomica
def modifica_compito(a: Archivio, ruolo: str, cid: str, dati: dict) -> dict:
    c = leggi_compito(a, cid)
    if c["creato_da"] != ruolo:
        raise ErroreDominio(f"Questo compito è stato definito dal {c['creato_da']}: solo lui può modificarne "
                            "titolo, scadenza o altri dettagli. Puoi aggiungere un punto aperto per segnalarlo.", 403)
    unito = {k: c[k] for k in CAMPI_DEFINIZIONE}
    for k, v in dati.items():
        if k in CAMPI_DEFINIZIONE:
            unito[k] = v
    if "scadenza" in dati and "natura_scadenza" not in dati:
        unito["natura_scadenza"] = "utente" if dati["scadenza"] else "nessuna"
    elimina = valida_flag(unito.get("eliminato"), "eliminato")
    d = valida_definizione(unito)
    if not scadenza_derivata_coerente({**d, "codice_modello": c["codice_modello"]}, leggi_percorso(a, c["percorso_id"])):
        raise ErroreDominio("Questa scadenza la calcola il programma dal percorso (natura «norma» o «stimata»): per "
                            "una data diversa lascia che diventi «inserita a mano».")
    if d["natura_scadenza"] in NATURE_RISERVATE and not (
            d["natura_scadenza"] == c["natura_scadenza"] and d["scadenza"] == c["scadenza"]
            and (d["natura_scadenza"] != "documento" or d["fonte"] == c["fonte"])):
        # G22-02 (audit giro 22), D-054: una natura riservata non si assegna e non si sposta su un'altra data o (per
        # «documento») su un'altra fonte; si conserva solo se resta quella del compito
        cosa = "la data e la fonte restano quelle" if d["natura_scadenza"] == "documento" else "la data resta quella"
        raise ErroreDominio(f"La natura «{d['natura_scadenza']}» della scadenza si conserva solo se {cosa} del "
                            "compito: per cambiarle registra la data come tua (natura «utente»).")
    nuova = prossima_revisione(c["rev_definizione"], "questo compito")  # G14-02
    a.esegui(
        """UPDATE compito SET fase=?, titolo=?, descrizione=?, proprietario=?, scadenza=?, natura_scadenza=?, fonte=?,
           consegna_a=?, note=?, documento_tipo=?, ore=?, eliminato=?, rev_definizione=?,
           aggiornato_il=? WHERE id=?""",
        (d["fase"], d["titolo"], d["descrizione"], d["proprietario"], d["scadenza"], d["natura_scadenza"],
         d["fonte"], d["consegna_a"], d["note"], d["documento_tipo"], d["ore"], elimina, nuova, adesso(), cid),
    )
    registra_proprietario(a, cid, nuova, d["proprietario"])
    return leggi_compito(a, cid)


def puo_cambiare_stato(ruolo: str, proprietario: str) -> tuple[bool, str]:
    if ruolo == "tutor" and proprietario in ("tutor", "entrambi", "scuola"):
        return True, ""
    if ruolo == "neoassunto" and proprietario in ("neoassunto", "entrambi"):
        return True, ""
    return False, (f"Questo compito spetta al {ETICHETTE_RUOLO[proprietario]}: lo stato lo aggiorna "
                   "lui e ti arriva con la condivisione.")


@atomica
def cambia_stato(a: Archivio, ruolo: str, cid: str, stato: str) -> dict:
    if stato not in STATI:
        raise ErroreDominio(f"Stato non valido. Valori ammessi: {', '.join(STATI)}.")
    c = leggi_compito(a, cid)
    ok, motivo = puo_cambiare_stato(ruolo, c["proprietario"])
    if not ok:
        raise ErroreDominio(motivo, 403)
    if c[f"stato_{ruolo}"] == stato:
        return c
    # D-035: lo stato porta la revisione della definizione sotto cui è stato impostato
    nuova = prossima_revisione(c[f"rev_stato_{ruolo}"], "lo stato di questo compito")  # G14-02
    a.esegui(f"UPDATE compito SET stato_{ruolo} = ?, rev_stato_{ruolo} = ?, "
             f"rifdef_stato_{ruolo} = rev_definizione, aggiornato_il = ? WHERE id = ?", (stato, nuova, adesso(), cid))
    return leggi_compito(a, cid)


def stato_complessivo(c: dict) -> str:
    p = c["proprietario"]
    if p in ("tutor", "scuola"):
        return c["stato_tutor"]
    if p == "neoassunto":
        return c["stato_neoassunto"]
    t, n = c["stato_tutor"], c["stato_neoassunto"]
    if t == n:
        return t
    return "in_corso"


def elenco_compiti(a: Archivio, ruolo: str, percorso_id: str, oggi: date | None = None,
                   includi_eliminati: bool = False) -> list[dict]:
    oggi = oggi or date.today()
    filtro = "" if includi_eliminati else " AND eliminato = 0"
    out = []
    for c in a.righe(f"SELECT * FROM compito WHERE percorso_id = ?{filtro} ORDER BY ordine", (percorso_id,)):
        c["stato_complessivo"] = stato_complessivo(c)
        c["giorni_mancanti"] = (date.fromisoformat(c["scadenza"]) - oggi).days if c["scadenza"] else None
        ok, motivo = puo_cambiare_stato(ruolo, c["proprietario"])
        c["puo_cambiare_stato"], c["motivo_stato"] = ok, motivo
        c["puo_modificare"] = c["creato_da"] == ruolo
        c["motivo_modifica"] = "" if c["puo_modificare"] else f"Definito dal {c['creato_da']}."
        out.append(c)
    return out


# ---------------------------------------------------------------- ore

@atomica
def aggiungi_attivita(a: Archivio, ruolo: str, percorso_id: str, categoria: str, data_att: str, ore,
                      descrizione: str = "") -> dict:
    p = leggi_percorso(a, percorso_id)
    d, ore = valida_attivita(categoria, ruolo, data_att, ore)
    # v27 (D-078, decisione del committente): una nuova attività ha una data dell'anno scolastico del percorso. Le
    # attività che arrivano dallo scambio o dal ripristino, o che restano fuori dopo un cambio d'anno, non si
    # rifiutano: non contano e sono segnalate (D-075)
    if not data_nell_anno(d, p["anno_scolastico"]):
        inizio = int(p["anno_scolastico"][:4])
        raise ErroreDominio(f"La data dell'attività deve essere nell'anno scolastico {p['anno_scolastico']} del percorso "
                            f"(dal 1° settembre {inizio} al 31 agosto {inizio + 1}).")
    descrizione = valida_testo(descrizione, "descrizione")
    aid = nuovo_id()
    a.esegui("INSERT INTO attivita_oraria (id, percorso_id, categoria, data, ore, descrizione, registrata_da, "
             "aggiornato_il) VALUES (?,?,?,?,?,?,?,?)",
             (aid, percorso_id, categoria, d, ore, descrizione, ruolo, adesso()))
    return a.riga("SELECT * FROM attivita_oraria WHERE id = ?", (aid,))


@atomica
def elimina_attivita(a: Archivio, ruolo: str, aid: str) -> None:
    r = a.riga("SELECT * FROM attivita_oraria WHERE id = ?", (aid,))
    if not r:
        raise ErroreDominio("Attività non trovata.", 404)
    if r["registrata_da"] != ruolo:
        raise ErroreDominio(f"Questa attività l'ha registrata il {r['registrata_da']}: solo lui può eliminarla.", 403)
    a.esegui("UPDATE attivita_oraria SET eliminata = 1, rev = ?, aggiornato_il = ? WHERE id = ?",
             (prossima_revisione(r["rev"], "questa attività"), adesso(), aid))


def _ore_decimali(x) -> Decimal:
    """G45-01 (audit giro 45): le ore registrate in decimale, dalla loro scrittura più breve (2,222 → 2.222 esatto):
    somme e confronti con le soglie si fanno su questi valori, mai su somme binarie (0,004 + 2,222 + 9,774 = 12)."""
    return x if isinstance(x, Decimal) else Decimal(repr(float(x or 0)))


def _mancanti(effettive, soglia) -> float:
    """G44-02 (audit giro 44): ore che mancano alla soglia, sottraendo in decimale il valore effettivo (non quello
    arrotondato per mostrarlo): 12 − 11,99 = 0,01 esatto, 12 − 11,989 = 0,011."""
    return float(_ore_decimali(soglia) - _ore_decimali(effettive))


def _ore_mostrate(effettive, soglia, sotto: bool, oltre: bool) -> float:
    """G13-05 (audit giro 13): ore arrotondate a due decimali per mostrarle, senza mai contraddire il confronto fatto
    sul valore effettivo (G4-08): sotto la soglia per difetto (11,999 → 11,99, non «12 su 12»), oltre il limite per
    eccesso (6,001 → 6,01), altrimenti al centesimo più vicino."""
    from decimal import ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_UP
    d = _ore_decimali(effettive)
    if 0 < d < Decimal("0.01"):
        # G43-02 (audit giro 43): una quantità positiva sotto il centesimo resta positiva (l'interfaccia e l'Excel la
        # mostrano «meno di 0,01»); arrotondarla la azzererebbe
        return float(d)
    modo = ROUND_FLOOR if sotto else ROUND_CEILING if oltre else ROUND_HALF_UP
    return float(d.quantize(Decimal("0.01"), rounding=modo))


# G46-01 (audit giro 46): precisione sufficiente perché la somma decimale delle ore sia esatta per qualunque valore
# ammesso (un float ha al più 17 cifre significative ed esponenti fino a 10^-324, le ore al massimo 12 per attività)
_CONTESTO_ORE = Context(prec=1000)


def _testo_decimale(d: Decimal) -> str:
    """G46-02 (audit giro 46): il valore decimale esatto, senza notazione esponenziale, con la virgola."""
    t = format(d, "f")
    if "." in t:
        t = t.rstrip("0").rstrip(".")
    return t.replace(".", ",")


def contatore_ore(a: Archivio, percorso_id: str) -> dict:
    with localcontext(_CONTESTO_ORE):
        return _contatore_ore(a, percorso_id)


def _contatore_ore(a: Archivio, percorso_id: str) -> dict:
    # G41-01 (audit giro 41): concorrono alle soglie solo le attività dell'anno scolastico del percorso; quelle con una
    # data fuori dall'anno restano registrate, ma non si contano e il contatore dice quante sono
    p = leggi_percorso(a, percorso_id)
    da, fino = finestra_anno(p["anno_scolastico"])
    inizio, fine = f"{da}-01", f"{fino}-31"
    # G45-01 (audit giro 45): si leggono le singole attività e si sommano in decimale (la SUM di SQLite è binaria)
    somme: dict[str, Decimal] = {}
    fuori_anno, ore_fuori = 0, Decimal(0)
    for r in a.righe("SELECT categoria, data, ore FROM attivita_oraria WHERE percorso_id = ? AND eliminata = 0",
                     (percorso_id,)):
        ore = _ore_decimali(r["ore"])
        if inizio <= str(r["data"] or "") <= fine:
            somme[r["categoria"]] = somme.get(r["categoria"], Decimal(0)) + ore
        else:
            fuori_anno += 1
            ore_fuori += ore
    categorie = []
    for cat, info in mn.ORE_NAZIONALI.items():
        effettive = somme.get(cat, Decimal(0))
        soglia = Decimal(info["ore"])
        massimo = info.get("tipo_soglia") == "massimo"
        # R12 (audit giro 1): per gli incontri 6 ore è un tetto "di norma", non un minimo
        sotto, oltre = (not massimo) and effettive < soglia, massimo and effettive > soglia
        # G44-01/02 (audit giro 44): accanto alle ore mostrate (arrotondate senza contraddire il confronto) ci sono le
        # ore effettive, per i dati numerici (Excel), e le ore mancanti calcolate sul valore effettivo, in decimale
        categorie.append({"categoria": cat, "ore": _ore_mostrate(effettive, info["ore"], sotto, oltre),
                          "ore_effettive": float(effettive), "ore_esatte": _testo_decimale(effettive),
                          "mancanti": _mancanti(effettive, soglia) if sotto else 0.0,
                          "soglia": info["ore"], "regola": info["regola"],
                          "fonte": info["fonte"], "tipo_soglia": info.get("tipo_soglia", "minimo"),
                          "sotto_soglia": sotto, "oltre_soglia": oltre})
    totale_effettivo = sum((somme.get(cat, Decimal(0)) for cat in mn.ORE_NAZIONALI), Decimal(0))
    sotto_totale = totale_effettivo < Decimal(mn.ORE_TOTALI)
    return {"categorie": categorie, "totale": _ore_mostrate(totale_effettivo, mn.ORE_TOTALI, sotto_totale, False),
            "totale_effettivo": float(totale_effettivo), "totale_esatto": _testo_decimale(totale_effettivo),
            "soglia_totale": mn.ORE_TOTALI, "sotto_soglia": sotto_totale,
            "anno_scolastico": p["anno_scolastico"], "attivita_fuori_anno": fuori_anno,
            "ore_fuori_anno": float(ore_fuori), "avviso_fuori_anno": avviso_fuori_anno(fuori_anno, float(ore_fuori),
                                                                                       p["anno_scolastico"])}


def avviso_fuori_anno(n: int, ore: float, anno_scolastico: str) -> str | None:
    """G41-01: la stessa frase nell'interfaccia e nel foglio Excel."""
    if not n:
        return None
    quante = "1 attività registrata ha" if n == 1 else f"{n} attività registrate hanno"
    return (f"{quante} una data fuori dall'anno scolastico {anno_scolastico} (1° settembre – 31 agosto): "
            f"{_fmt_ore(ore)} ore non concorrono alle soglie. Chi ha registrato l'attività può eliminarla e, se serve, "
            "registrarla di nuovo con la data giusta.")  # G42-03: non esiste una modifica della data


def _fmt_ore(x: float) -> str:
    # G42-02 (audit giro 42): una quantità positiva non si scrive mai «0» (il dominio accetta anche frazioni minime)
    if 0 < x < 0.01:  # G43-02: stessa soglia dell'interfaccia e del contatore
        return "meno di 0,01"
    return (f"{x:.2f}".rstrip("0").rstrip(".")).replace(".", ",")


# ---------------------------------------------------------------- giorni

@atomica
def imposta_giorni_mese(a: Archivio, ruolo: str, percorso_id: str, mese: str, servizio, didattici) -> dict:
    leggi_percorso(a, percorso_id)
    if ruolo != "neoassunto":
        raise ErroreDominio("I giorni di servizio li registra il neoassunto.", 403)
    s, d = valida_giorni(mese, servizio, didattici)
    p = leggi_percorso(a, percorso_id)
    inizio = int(p["anno_scolastico"][:4])
    if not mese_nell_anno(mese, p["anno_scolastico"]):
        # R01 (audit giro 1): i giorni di un altro anno non contano per questo percorso.
        raise ErroreDominio(f"Il mese {mese} non appartiene all'anno scolastico {p['anno_scolastico']} "
                            f"(da settembre {inizio} ad agosto {inizio + 1}).")
    esistente = a.riga("SELECT * FROM giorni_servizio WHERE percorso_id = ? AND mese = ?", (percorso_id, mese))
    if esistente:
        a.esegui("UPDATE giorni_servizio SET giorni_servizio=?, giorni_didattici=?, eliminato=0, rev=?, "
                 "aggiornato_il=? WHERE id=?",
                 (s, d, prossima_revisione(esistente["rev"], f"i giorni di {mese}"), adesso(), esistente["id"]))
    else:
        a.esegui("INSERT INTO giorni_servizio (id, percorso_id, mese, giorni_servizio, giorni_didattici, "
                 "aggiornato_il) VALUES (?,?,?,?,?,?)", (nuovo_id(), percorso_id, mese, s, d, adesso()))
    return riepilogo_giorni(a, percorso_id)


@atomica
def elimina_giorni_mese(a: Archivio, ruolo: str, percorso_id: str, mese: str) -> dict:
    """D-030: il neoassunto può eliminare un mese (per esempio per poter correggere l'anno scolastico).
    L'eliminazione è un contrassegno con revisione, così arriva anche al tutor con la condivisione."""
    leggi_percorso(a, percorso_id)
    if ruolo != "neoassunto":
        raise ErroreDominio("I giorni di servizio li registra e li elimina il neoassunto.", 403)
    r = a.riga("SELECT * FROM giorni_servizio WHERE percorso_id = ? AND mese = ? AND eliminato = 0",
               (percorso_id, mese))
    if not r:
        raise ErroreDominio(f"Nessun giorno registrato per {mese}.", 404)
    a.esegui("UPDATE giorni_servizio SET eliminato = 1, rev = ?, aggiornato_il = ? WHERE id = ?",
             (prossima_revisione(r["rev"], f"i giorni di {mese}"), adesso(), r["id"]))
    return riepilogo_giorni(a, percorso_id)


def soglie_giorni(percentuale: int) -> tuple[int, int]:
    """D-012: riduzione proporzionale arrotondata per eccesso (lettura prudente)."""
    return (math.ceil(mn.GIORNI_SERVIZIO * percentuale / 100), math.ceil(mn.GIORNI_DIDATTICI * percentuale / 100))


def riepilogo_giorni(a: Archivio, percorso_id: str) -> dict:
    p = leggi_percorso(a, percorso_id)
    mesi = a.righe("SELECT mese, giorni_servizio, giorni_didattici FROM giorni_servizio WHERE percorso_id = ? "
                   "AND eliminato = 0 ORDER BY mese", (percorso_id,))
    # D-030 (audit giro 3, G3-01): un mese fuori dall'anno non può esistere (il cambio d'anno è rifiutato e lo
    # scambio lo ignora); la difesa resta: se ci fosse non conterebbe.
    mesi = [m for m in mesi if mese_nell_anno(m["mese"], p["anno_scolastico"])]
    s = sum(m["giorni_servizio"] for m in mesi)
    d = sum(m["giorni_didattici"] for m in mesi)
    soglia_s, soglia_d = soglie_giorni(p["percentuale_orario"])
    return {"mesi": mesi, "servizio": s, "didattici": d,
            "soglia_servizio": soglia_s, "soglia_didattici": soglia_d,
            "raggiunte": s >= soglia_s and d >= soglia_d, "fonte": "DM 226/2022 art. 3 (soglie ridotte: D-012)"}


# ---------------------------------------------------------------- punti aperti

TESTI_PUNTO = ("domanda", "cosa_dicono_documenti", "a_chi_chiedere", "risposta")


def valida_punto(dati: dict, parziale: bool = False) -> dict:
    """G7-05 (audit giro 7): regola unica dei punti aperti (interfaccia, scambio, ripristino): i campi sono testo, la
    domanda non è vuota, lo stato è aperto o chiuso."""
    out = {}
    for k in TESTI_PUNTO:
        if parziale and k not in dati:
            continue
        out[k] = valida_testo(dati.get(k), k)
    if "domanda" in out and not out["domanda"]:
        raise ErroreDominio("La domanda non può essere vuota.")
    if "stato" in dati or not parziale:
        stato = dati.get("stato", "aperto")
        if not isinstance(stato, str) or stato not in ("aperto", "chiuso"):
            raise ErroreDominio("Stato del punto non valido.")
        out["stato"] = stato
    return out


@atomica
def crea_punto(a: Archivio, ruolo: str, percorso_id: str, dati: dict) -> dict:
    leggi_percorso(a, percorso_id)
    v = valida_punto({k: dati.get(k) for k in TESTI_PUNTO})
    pid = nuovo_id()
    a.esegui("INSERT INTO punto_aperto (id, percorso_id, domanda, cosa_dicono_documenti, a_chi_chiedere, risposta, "
             "creato_da, aggiornato_il) VALUES (?,?,?,?,?,?,?,?)",
             (pid, percorso_id, v["domanda"], v["cosa_dicono_documenti"], v["a_chi_chiedere"], v["risposta"], ruolo,
              adesso()))
    return a.riga("SELECT * FROM punto_aperto WHERE id = ?", (pid,))


@atomica
def modifica_punto(a: Archivio, ruolo: str, punto_id: str, dati: dict) -> dict:
    p = a.riga("SELECT * FROM punto_aperto WHERE id = ?", (punto_id,))
    if not p:
        raise ErroreDominio("Punto aperto non trovato.", 404)
    if p["creato_da"] != ruolo:
        raise ErroreDominio(f"Questo punto l'ha aperto il {p['creato_da']}: solo lui può modificarlo o chiuderlo.", 403)
    campi = valida_punto({k: dati[k] for k in (*TESTI_PUNTO, "stato") if k in dati}, parziale=True)
    if campi:
        sets = ", ".join(f"{k} = ?" for k in campi)
        a.esegui(f"UPDATE punto_aperto SET {sets}, rev = ?, aggiornato_il = ? WHERE id = ?",
                 (*campi.values(), prossima_revisione(p["rev"], "questo punto aperto"), adesso(), punto_id))
    return a.riga("SELECT * FROM punto_aperto WHERE id = ?", (punto_id,))


def elenco_punti(a: Archivio, percorso_id: str) -> list[dict]:
    return a.righe("SELECT * FROM punto_aperto WHERE percorso_id = ? ORDER BY stato, aggiornato_il", (percorso_id,))


# ---------------------------------------------------------------- checklist di avvio

@atomica
def imposta_checklist(a: Archivio, percorso_id: str, tipo: str, esito: str, nota: str = "") -> None:
    leggi_percorso(a, percorso_id)
    if not isinstance(tipo, str) or tipo not in mn.TIPI_DOCUMENTO:  # G7-05: anche tipi JSON inattesi
        raise ErroreDominio("Tipo di documento non valido.")
    if not isinstance(esito, str) or esito not in ("caricato", "non_disponibile", "non_pertinente"):
        raise ErroreDominio("Esito non valido.")
    nota = valida_testo(nota, "nota")
    if esito == "non_disponibile" and not nota:
        raise ErroreDominio("Per un documento non disponibile scrivi a chi va richiesto.")
    if esito == "non_pertinente" and mn.TIPI_DOCUMENTO[tipo]["obbligatorio"] and not nota:
        # R05 (audit giro 1): un documento obbligatorio non si scarta senza dire perché (C13).
        raise ErroreDominio("Questo documento è obbligatorio: per segnarlo come non pertinente scrivi il motivo "
                            "(per esempio «la scuola non usa un registro separato»).")
    if esito == "caricato" and not a.riga("SELECT 1 FROM documento WHERE percorso_id = ? AND tipo = ?",
                                          (percorso_id, tipo)):
        raise ErroreDominio("Non risulta caricato nessun documento di questo tipo.")
    a.esegui("INSERT INTO checklist (percorso_id, tipo, esito, nota) VALUES (?,?,?,?) "
             "ON CONFLICT(percorso_id, tipo) DO UPDATE SET esito = excluded.esito, nota = excluded.nota",
             (percorso_id, tipo, esito, nota))


def stato_checklist(a: Archivio, percorso_id: str) -> list[dict]:
    esiti = {r["tipo"]: r for r in a.righe("SELECT * FROM checklist WHERE percorso_id = ?", (percorso_id,))}
    caricati = {r["tipo"]: r["n"] for r in a.righe(
        "SELECT tipo, COUNT(*) AS n FROM documento WHERE percorso_id = ? GROUP BY tipo", (percorso_id,))}
    out = []
    for tipo, info in mn.TIPI_DOCUMENTO.items():
        e = esiti.get(tipo)
        esito = "caricato" if caricati.get(tipo) else (e["esito"] if e and e["esito"] != "caricato" else None)
        out.append({"tipo": tipo, "nome": info["nome"], "obbligatorio": info["obbligatorio"],
                    "perche": info["perche"], "esito": esito, "nota": e["nota"] if e else "",
                    "documenti": caricati.get(tipo, 0)})
    return out


def voce_risolta(c: dict) -> bool:
    """G2-02 (audit giro 2): una voce è risolta solo se l'esito è valido nella sostanza, da qualunque canale venga
    (interfaccia, ripristino di un backup): non disponibile = si sa a chi chiederlo; non pertinente di un
    obbligatorio = c'è il motivo."""
    if c["esito"] == "caricato":
        return True
    if c["esito"] == "non_disponibile":
        return bool((c.get("nota") or "").strip())
    if c["esito"] == "non_pertinente":
        return (not c["obbligatorio"]) or bool((c.get("nota") or "").strip())
    return False


@atomica
def completa_avvio(a: Archivio, percorso_id: str) -> dict:
    mancanti = [c["nome"] for c in stato_checklist(a, percorso_id) if c["obbligatorio"] and not voce_risolta(c)]
    if mancanti:
        raise ErroreDominio("Prima di chiudere il primo avvio, per ciascun documento obbligatorio caricalo oppure "
                            "segna a chi va richiesto. Mancano: " + "; ".join(mancanti) + ".", 409)
    a.esegui("UPDATE percorso SET avvio_completato = 1 WHERE id = ?", (percorso_id,))
    return leggi_percorso(a, percorso_id)


# ---------------------------------------------------------------- integrità complessiva (G2-02)

_RE_SHA256 = re.compile(r"^[0-9a-f]{64}$")


_RE_ISTANTE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(\.[0-9]{1,6})?[+-][0-9]{2}:[0-9]{2}")


def _istante(valore) -> bool:
    """G10-01 (audit giro 10): un istante persistente è nel formato che il programma scrive (adesso()): data e ora
    ISO con il fuso orario. Una sola data, un'ora senza fuso o un testo qualunque non sono istanti."""
    if not isinstance(valore, str) or not _RE_ISTANTE.fullmatch(valore):
        return False
    try:
        datetime.fromisoformat(valore)
        return True
    except ValueError:
        return False


MAX_INTERO_SQLITE = (1 << 63) - 1
# G13-02 (audit giro 13): massimo di una revisione: lascia spazio all'incremento (rev + 1) dentro gli interi SQLite
MAX_REVISIONE = 1 << 62


def valida_intero_persistente(valore, etichetta: str, minimo: int = 0, massimo: int = MAX_INTERO_SQLITE) -> int:
    """G13-02/03 (audit giro 13): un intero che arriva da un file o da una struttura e va in SQLite: solo int (non
    booleano, non testo, non decimale), fra minimo e massimo (mai oltre gli interi di SQLite)."""
    if type(valore) is not int or not minimo <= valore <= massimo:
        raise ErroreDominio(f"{etichetta} non valido ({valore!r}: deve essere un intero fra {minimo} e {massimo})")
    return valore


def valida_revisione(valore, minimo: int = 0) -> int:
    """G10-01 / G13-02: regola unica delle revisioni persistenti, per ripristino E scambio: intero ≥ minimo e
    ≤ MAX_REVISIONE."""
    try:
        return valida_intero_persistente(valore, "revisione", minimo, MAX_REVISIONE)
    except ErroreDominio:
        raise ErroreDominio(f"revisione non valida ({valore!r}: deve essere un intero fra {minimo} e {MAX_REVISIONE})")


def prossima_revisione(valore, etichetta: str = "elemento") -> int:
    """G14-02 (audit giro 14): la revisione che segue `valore`, prodotta in un solo punto per ogni incremento. Al
    massimo l'archivio non può registrare altre modifiche di quell'elemento senza uscire dalla propria regola: rifiuto
    (409) prima di qualunque scrittura, così l'archivio resta valido e ripristinabile."""
    attuale = valida_revisione(valore)
    if attuale >= MAX_REVISIONE:
        raise ErroreDominio(f"Revisione massima raggiunta per {etichetta} ({MAX_REVISIONE}): l'archivio non può "
                            "registrare altre modifiche di questo elemento. Esporta i dati e segnala il caso.", 409)
    return attuale + 1


def revisione_valida(valore, minimo: int = 1) -> bool:
    """G14-02: la stessa regola di valida_revisione, come esito (per i controlli d'integrità che raccolgono errori)."""
    try:
        valida_revisione(valore, minimo)
        return True
    except ErroreDominio:
        return False


MAX_PAGINA = 100_000  # G13-03: nessun documento caricabile ha più pagine; ben dentro gli interi SQLite


def valida_citazione(c, obbligatoria: bool = False) -> dict | None:
    """G10-02 (audit giro 10): struttura di una citazione persistente o proposta: un oggetto con documento_id (testo
    non vuoto), pagina (intero ≥ 1) e testo (testo), con i testi secondo la regola unica. Distinta dalla verifica
    documentale: un id testuale di un documento inesistente è una citazione «non trovata», non un dato non valido."""
    if c is None and not obbligatoria:
        return None
    if not isinstance(c, dict):
        raise ErroreDominio("Citazione non valida: deve essere un oggetto con documento, pagina e testo.")
    valida_testo(c.get("documento_id"), "documento della citazione", "Citazione non valida: manca il documento.")
    if type(c.get("pagina")) is not int or not 1 <= c["pagina"] <= MAX_PAGINA:  # G13-03: anche un massimo
        raise ErroreDominio(f"Citazione non valida: la pagina deve essere un numero intero da 1 a {MAX_PAGINA}.")
    if not isinstance(c.get("testo"), str):
        raise ErroreDominio("Citazione non valida: il testo citato deve essere un testo.")
    controlla_testo(c["testo"], "testo della citazione")
    return c


def valida_testi_annidati(valore, etichetta: str = "contenuto") -> None:
    """G10-02/03 (audit giro 10): ogni testo dentro una struttura JSON (oggetti ed elenchi a qualunque profondità)
    segue la regola unica dei testi; chiavi solo testo; altri valori solo numeri finiti, booleani o null."""
    if isinstance(valore, str):
        controlla_testo(valore, etichetta)
    elif isinstance(valore, dict):
        for k, v in valore.items():
            if not isinstance(k, str):
                raise ErroreDominio(f"Il campo «{etichetta}» contiene un nome di campo non testuale.")
            controlla_testo(k, etichetta)
            valida_testi_annidati(v, f"{etichetta}.{k}")
    elif isinstance(valore, list):
        for i, v in enumerate(valore):
            valida_testi_annidati(v, f"{etichetta}[{i}]")
    elif isinstance(valore, float) and not math.isfinite(valore):
        raise ErroreDominio(f"Il campo «{etichetta}» contiene un numero non finito.")
    elif valore is not None and not isinstance(valore, (bool, int, float)):
        raise ErroreDominio(f"Il campo «{etichetta}» contiene un valore non ammesso.")


# G11-02 (audit giro 11): campi ammessi nel contenuto di una proposta, per tipo. Sono quelli che il programma scrive
# (schema dei subagenti, modifiche dell'approvazione, nota della verifica) e che l'interfaccia sa mostrare.
CAMPI_PROPOSTA = {
    "nuovo_compito": {"titolo", "descrizione", "proprietario", "fase", "scadenza", "consegna_a", "nota_verifica"},
    "punto_aperto": {"domanda", "cosa_dicono_documenti", "a_chi_chiedere", "nota_verifica"},
    "risposta": {"risposta", "citazioni", "non_riscontrato", "piano", "nota_verifica"},
}
_STRUTTURE_PROPOSTA = {"citazioni", "piano"}


def valida_struttura_proposta(contenuto, citazione, tipo: str | None = None, esito: str | None = None) -> None:
    """G10-02 (audit giro 10): regola unica della struttura di una proposta AI, usata alla creazione, all'approvazione
    e nel ripristino: contenuto oggetto con testi ammessi a ogni livello; citazione e citazioni con la struttura valida.
    G11-02 (audit giro 11): con il tipo, anche la forma che l'interfaccia usa: solo i campi del tipo, testi (o vuoti)
    dove si aspetta un testo, piano come elenco di {compito_id (UUID4), nota (testo)}; un esito «trovata» richiede la
    citazione."""
    if not isinstance(contenuto, dict):
        raise ErroreDominio("Proposta non valida: il contenuto deve essere un oggetto.")
    valida_testi_annidati(contenuto)
    valida_citazione(citazione)
    if "citazioni" in contenuto:
        if not isinstance(contenuto["citazioni"], list):
            raise ErroreDominio("Proposta non valida: le citazioni devono essere un elenco.")
        for c in contenuto["citazioni"]:
            valida_citazione(c, obbligatoria=True)
    if tipo is None:
        return
    if tipo not in CAMPI_PROPOSTA:
        raise ErroreDominio(f"Proposta non valida: tipo {tipo!r} sconosciuto.")
    estranei = set(contenuto) - CAMPI_PROPOSTA[tipo]
    if estranei:
        raise ErroreDominio(f"Proposta non valida: campi non previsti per il tipo «{tipo}»: {', '.join(sorted(estranei))}.")
    for k, v in contenuto.items():
        if k not in _STRUTTURE_PROPOSTA and v is not None and not isinstance(v, str):
            raise ErroreDominio(f"Proposta non valida: il campo «{k}» deve essere un testo.")
    if "piano" in contenuto:
        piano = contenuto["piano"]
        if not isinstance(piano, list):
            raise ErroreDominio("Proposta non valida: il piano deve essere un elenco.")
        for i, el in enumerate(piano, 1):
            if not isinstance(el, dict) or set(el) != {"compito_id", "nota"}:
                raise ErroreDominio(f"Proposta non valida: l'elemento {i} del piano deve avere compito e nota.")
            valida_uuid4(el["compito_id"], "compito del piano")
            if not isinstance(el["nota"], str):
                raise ErroreDominio(f"Proposta non valida: la nota dell'elemento {i} del piano deve essere un testo.")
    if esito == "trovata" and citazione is None:
        raise ErroreDominio("Proposta non valida: una citazione «trovata» deve esserci.")


def valida_elenco_documenti(valore) -> list[str] | None:
    """G10-04 (audit giro 10): documenti scelti per l'assistente: assente, oppure un elenco di identificativi testuali
    (senza ripetizioni, nell'ordine dato)."""
    if valore is None:
        return None
    if not isinstance(valore, list):
        raise ErroreDominio("I documenti scelti devono essere un elenco.")
    ids = [valida_testo(x, "documento scelto", "Un documento scelto non ha identificativo.") for x in valore]
    return list(dict.fromkeys(ids))


def testo_canonico(valore, etichetta: str = "testo") -> bool:
    """G9-03 (audit giro 9): un testo persistente è valido se è quello che valida_testo scriverebbe (stesso tipo,
    nessun carattere non ammesso, nessuno spazio ai bordi)."""
    try:
        return valida_testo(valore, etichetta) == valore
    except ErroreDominio:
        return False


def _avviso_pulito(x) -> str:
    return " ".join(RE_CONTROLLO.sub(" ", str(x)).split())


def avvisi_json(avvisi) -> str:
    """G21-02 (audit giro 21): gli avvisi dell'estrazione conservati con il documento: un elenco JSON di testi su una
    riga, senza caratteri non ammessi (un messaggio d'errore di una libreria può contenerne)."""
    import json as _json
    return _json.dumps([t for t in (_avviso_pulito(x) for x in (avvisi or [])) if t], ensure_ascii=False)


def avvisi_da_json(valore) -> list[str]:
    import json as _json
    try:
        dati = _json.loads(valore) if isinstance(valore, str) else None
    except ValueError:
        return []
    return dati if isinstance(dati, list) and all(isinstance(x, str) for x in dati) else []


def avvisi_validi(valore) -> bool:
    """G21-02: regola d'integrità degli avvisi conservati: è il JSON che avvisi_json scriverebbe."""
    import json as _json
    try:
        dati = _json.loads(valore) if isinstance(valore, str) else None
    except ValueError:
        return False
    return (isinstance(dati, list) and all(isinstance(x, str) and x and testo_canonico(x) for x in dati)
            and avvisi_json(dati) == valore)


def nome_file_valido(nome) -> bool:
    """Nome originale di un documento: testo canonico, non vuoto, al massimo 255 caratteri, su una riga sola (niente
    a capo né tabulazioni, ammessi invece nei testi liberi). G6-07 e G9-06: una regola per caricamento e ripristino."""
    return isinstance(nome, str) and bool(nome) and len(nome) <= 255 and testo_canonico(nome) \
        and not re.search(r"[\t\n\r]", nome)


def valida_file_interno(documento_id, file_interno) -> str:
    """G9-04 (audit giro 9): il file di un documento è sempre «documenti/<id del documento>_<nome>», senza
    sottocartelle né «..». Poiché l'id è unico, nessun file interno può essere condiviso da due documenti (eliminarne
    uno sposterebbe in quarantena il file dell'altro)."""
    atteso = f"documenti/{documento_id}_"
    if not isinstance(file_interno, str) or not file_interno.startswith(atteso) \
            or not re.fullmatch(r"[A-Za-z0-9._-]+", file_interno[len(atteso):]) or ".." in file_interno:
        raise ErroreDominio(f"documento {documento_id}: file interno non valido (deve essere «{atteso}<nome>»)")
    return file_interno


def _valida_altre_entita(a: Archivio, prof: dict | None, errori: list[str]) -> None:
    """G4-05 (audit giro 4): ogni entità persistente ha il suo controllo, non solo quelle dei rilievi precedenti."""
    import json as _json
    if prof is not None:
        try:
            valida_uuid4(prof["id_installazione"], "installazione")
        except ErroreDominio as e:
            errori.append(e.messaggio)
    for g in a.righe("SELECT id, aggiornato_il, rev FROM giorni_servizio"):
        if not _RE_UUID4.fullmatch(str(g["id"])) or not _istante(g["aggiornato_il"]) \
                or not revisione_valida(g["rev"]):  # G14-02: anche il massimo
            errori.append(f"giorni {g['id']}: identificativo, istante o revisione non validi")
    for r in a.righe("SELECT id, aggiornato_il, rev, descrizione FROM attivita_oraria"):
        if not _RE_UUID4.fullmatch(str(r["id"])) or not _istante(r["aggiornato_il"]) \
                or not revisione_valida(r["rev"]):  # G14-02
            errori.append(f"attività {r['id']}: identificativo, istante o revisione non validi")
        if not testo_canonico(r["descrizione"]):  # G9-03: stessa regola dell'inserimento
            errori.append(f"attività {r['id']}: descrizione non valida (caratteri non ammessi o spazi ai bordi)")
    for r in a.righe("SELECT percorso_id, tipo, nota FROM checklist"):
        if not testo_canonico(r["nota"]):  # G9-03
            errori.append(f"checklist {r['tipo']}: nota non valida (caratteri non ammessi o spazi ai bordi)")
    for p in a.righe("SELECT * FROM punto_aperto"):
        try:
            v = valida_punto(p)  # G7-05: la stessa regola dell'inserimento (testi, domanda, stato)
            canonici = all(v[k] == p[k] for k in TESTI_PUNTO)
        except ErroreDominio:
            canonici = False
        if not canonici or not _RE_UUID4.fullmatch(str(p["id"])) or p["creato_da"] not in RUOLI \
                or not revisione_valida(p["rev"]) \
                or not _istante(p["aggiornato_il"]):
            errori.append(f"punto aperto {p['id']}: dati non validi")
    for d in a.righe("SELECT * FROM documento"):
        if not _RE_UUID4.fullmatch(str(d["id"])) or d["tipo"] not in mn.TIPI_DOCUMENTO \
                or not _RE_SHA256.match(str(d["sha256"])) or d["byte"] < 0 \
                or (d["pagine"] is not None and d["pagine"] < 1) or d["caricato_da"] not in RUOLI \
                or not _istante(d["caricato_il"]) or not nome_file_valido(d["nome_originale"]) \
                or not avvisi_validi(d["avvisi"]):  # G21-02
            errori.append(f"documento {d['id']}: dati non validi")
        try:
            valida_file_interno(d["id"], d["file_interno"])
        except ErroreDominio as e:
            errori.append(e.messaggio)
    # G6-03 (audit giro 6): non solo pagina >= 1, ma dentro le pagine che il documento ha davvero
    for r in a.righe("SELECT t.documento_id, t.pagina, d.pagine, d.nome_originale FROM testo_pagina t "
                     "LEFT JOIN documento d ON d.id = t.documento_id"):
        limite = limite_pagine_testo(r["pagine"], r["nome_originale"])
        if not 1 <= r["pagina"] <= limite:
            errori.append(f"documento {r['documento_id']}: pagina {r['pagina']} fuori dalle pagine del documento "
                          f"(massimo {limite})")
    for p in a.righe("SELECT * FROM proposta_ai"):
        try:
            valida_uuid4(p["id"], "proposta")
            contenuto = _json.loads(p["contenuto"])
            citazione = _json.loads(p["citazione"]) if p["citazione"] is not None else None
            # G10-02 / G11-02: la stessa regola della creazione e dell'approvazione, con tipo ed esito
            valida_struttura_proposta(contenuto, citazione, p["tipo"], p["verifica_citazione"])
            if not _istante(p["creata_il"]) or (p["decisa_il"] is not None and not _istante(p["decisa_il"])):
                raise ValueError("istante")
            if (p["stato"] == "in_attesa") != (p["decisa_il"] is None):
                raise ValueError("decisione")
        except (ErroreDominio, ValueError, TypeError):
            errori.append(f"proposta {p['id']}: dati persistenti non validi")
    for s_ in a.righe("SELECT s.compito_id FROM storia_proprietario s LEFT JOIN compito c ON c.id = s.compito_id "
                      "WHERE c.id IS NULL"):
        errori.append(f"storia del compito {s_['compito_id']} senza compito")


def valida_integrita(a: Archivio) -> list[str]:
    """Riapplica a tutto l'archivio le stesse regole dei flussi ordinari (I10). Il ripristino di un backup si
    conferma solo se non trova violazioni. Vale anche l'inverso (audit giro 3, G3-01): ogni archivio che il
    programma può produrre con operazioni ammesse deve superare questo controllo (test di composizione)."""
    errori: list[str] = []
    prof = leggi_profilo(a)
    if prof is not None and (prof["ruolo"] not in RUOLI or not prof["nome"] or not testo_canonico(prof["nome"])):
        errori.append("profilo non valido")
    percorsi = a.righe("SELECT * FROM percorso ORDER BY id")
    percorsi_per_id = {p["id"]: p for p in percorsi}
    if prof is None and percorsi:
        errori.append("percorsi presenti senza profilo")
    for p in percorsi:
        etichetta = f"percorso {p['id']}"
        try:
            valida_uuid4(p["id"])
            campi = normalizza_percorso(p, completo=True)
            diversi = [k for k, v in campi.items() if p[k] != v]
            if diversi:  # un valore che il programma non scriverebbe mai così (per esempio 50.5 o una data non ISO)
                raise ErroreDominio("valori non canonici in " + ", ".join(diversi))
        except ErroreDominio as e:
            errori.append(f"{etichetta}: {e.messaggio}")
            continue
        if p["creato_da"] not in RUOLI or p["avvio_completato"] not in (0, 1):
            errori.append(f"{etichetta}: autore o stato dell'avvio non validi")
        try:  # G10-01 (audit giro 10)
            valida_revisione(p["rev"], 1)
            if not _istante(p["aggiornato_il"]):
                raise ErroreDominio("istante di aggiornamento non valido")
        except ErroreDominio as e:
            errori.append(f"{etichetta}: {e.messaggio}")
        if not testo_canonico(p["motivazione_deroga"]):  # G9-03
            errori.append(f"{etichetta}: motivazione della deroga non valida")
        try:
            _cartella_testo(p["cartella_scambio"])
        except ErroreDominio:
            errori.append(f"{etichetta}: cartella di scambio non valida")
        for g in a.righe("SELECT * FROM giorni_servizio WHERE percorso_id = ?", (p["id"],)):
            try:
                valida_giorni(g["mese"], g["giorni_servizio"], g["giorni_didattici"])
                if g["eliminato"] not in (0, 1):
                    raise ErroreDominio("contrassegno di eliminazione non valido")
            except ErroreDominio as e:
                errori.append(f"{etichetta}, giorni {g['mese']}: {e.messaggio}")
                continue
            if not g["eliminato"] and not mese_nell_anno(g["mese"], p["anno_scolastico"]):
                errori.append(f"{etichetta}: mese {g['mese']} fuori dall'anno {p['anno_scolastico']}")
        # G6-03, stessa forma (§4.2): relazione checklist-documenti con la regola di imposta_checklist
        for r in a.righe("SELECT c.tipo FROM checklist c WHERE c.percorso_id = ? AND c.esito = 'caricato' AND NOT "
                         "EXISTS (SELECT 1 FROM documento d WHERE d.percorso_id = c.percorso_id AND d.tipo = c.tipo)",
                         (p["id"],)):
            errori.append(f"{etichetta}: voce «{r['tipo']}» segnata caricata senza alcun documento di quel tipo")
        voci = stato_checklist(a, p["id"])
        for c in voci:
            if c["esito"] is not None and not voce_risolta(c):
                errori.append(f"{etichetta}: voce «{c['nome']}» segnata {c['esito']} senza nota")
        if p["avvio_completato"] and any(c["obbligatorio"] and not voce_risolta(c) for c in voci):
            errori.append(f"{etichetta}: primo avvio dichiarato concluso con documenti obbligatori irrisolti")
    for c in a.righe("SELECT * FROM compito"):
        try:
            d = valida_definizione({k: c[k] for k in CAMPI_DEFINIZIONE if k != "eliminato"})
            valida_flag(c["eliminato"], "eliminato")  # G9-01
            if valida_codice_modello(c["codice_modello"]) != c["codice_modello"] \
                    or valida_ordine(c["ordine"]) != c["ordine"]:
                raise ErroreDominio("codice del modello o ordine non validi")
            # G10-01 (audit giro 10): revisioni e istante con la regola unica
            valida_revisione(c["rev_definizione"], 1)
            for r_ in RUOLI:
                valida_revisione(c[f"rev_stato_{r_}"])
                valida_revisione(c[f"rifdef_stato_{r_}"])
            if not _istante(c["aggiornato_il"]):
                raise ErroreDominio("istante di aggiornamento non valido")
            diversi = [k for k in ("titolo", "descrizione", "fonte", "consegna_a", "note") if d[k] != c[k]]
            if diversi:  # G9-03: testi che il programma non scriverebbe mai così (spazi ai bordi)
                raise ErroreDominio("valori non canonici in " + ", ".join(diversi))
        except ErroreDominio as e:
            errori.append(f"compito {c['id']}: {e.messaggio}")
            continue
        if c["origine"] not in ORIGINI or c["creato_da"] not in RUOLI:
            errori.append(f"compito {c['id']}: origine o autore non validi")
        try:
            valida_uuid4(c["id"], "compito")
        except ErroreDominio as e:
            errori.append(e.messaggio)
        # D-035 / G5-06: storia dei proprietari con la stessa regola dello scambio
        try:
            valida_storia_proprietario(leggi_storia(a, c["id"]), c["rev_definizione"], c["proprietario"])
        except ErroreDominio:
            errori.append(f"compito {c['id']}: storia dei proprietari incoerente con la definizione")
        for r in RUOLI:
            # I3 / D-032 / D-035: uno stato impostato (revisione > 0) deve venire da una revisione della definizione
            # nota, sotto la quale quel ruolo poteva aggiornarlo; dopo un cambio di proprietario resta, ignorato
            # dai calcoli (stato_complessivo).
            if c[f"stato_{r}"] not in STATI:
                errori.append(f"compito {c['id']}: stato del {r} non valido")
            elif c[f"rev_stato_{r}"] == 0:
                # G5-06: uno stato mai impostato è quello iniziale, senza origine (lo scambio non propaga mai la
                # revisione 0: uno stato diverso resterebbe solo in questa copia)
                if c[f"stato_{r}"] != "da_fare" or c[f"rifdef_stato_{r}"] != 0:
                    errori.append(f"compito {c['id']}: stato del {r} mai impostato ma diverso da quello iniziale")
            elif c[f"rev_stato_{r}"] > 0:
                x = c[f"rifdef_stato_{r}"]
                prop = proprietario_a(a, c["id"], x) if 1 <= x <= c["rev_definizione"] else None
                if prop is None or not puo_cambiare_stato(r, prop)[0]:
                    errori.append(f"compito {c['id']}: stato del {r} senza un'origine valida")
        p = percorsi_per_id.get(c["percorso_id"])
        if p and not c["eliminato"] and not scadenza_derivata_coerente(c, p):
            errori.append(f"compito {c['id']}: scadenza calcolata dal percorso non coerente con il percorso")
    for r in a.righe("SELECT * FROM attivita_oraria"):
        try:
            d, ore = valida_attivita(r["categoria"], r["registrata_da"], r["data"], r["ore"])
            if d != r["data"] or r["eliminata"] not in (0, 1):
                raise ErroreDominio("valori non canonici")
        except ErroreDominio as e:
            errori.append(f"attività {r['id']}: {e.messaggio}")
    _valida_altre_entita(a, prof, errori)
    if prof and percorsi:
        if prof["ruolo"] == "neoassunto" and len(percorsi) > 1:
            errori.append("l'installazione del neoassunto contiene più di un percorso")
        if prof["ruolo"] == "tutor":
            for r in a.righe("SELECT anno_scolastico, COUNT(*) AS n, SUM(trim(motivazione_deroga) = '') AS senza "
                             "FROM percorso GROUP BY anno_scolastico"):
                # oltre i tre, ogni percorso in più deve avere la motivazione della deroga
                if r["n"] > mn.TUTOR_MAX_NEOASSUNTI and r["senza"] > mn.TUTOR_MAX_NEOASSUNTI:
                    errori.append(f"anno {r['anno_scolastico']}: più di {mn.TUTOR_MAX_NEOASSUNTI} percorsi senza "
                                  "motivazione della deroga")
    return errori
