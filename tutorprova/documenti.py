"""Documenti caricati dall'utente: copia verificata, estrazione del testo, copertura dichiarata.

I7: l'originale scelto dall'utente viene solo letto; si lavora su una copia con sha256 verificato.
Nessuna cancellazione: un documento eliminato viene spostato in quarantena (regola di progetto).
"""

from __future__ import annotations

import contextvars
import errno
import hashlib
import re
import shutil
import tempfile
from pathlib import Path

from . import config, dominio
from . import modello_nazionale as mn
from .db import Archivio
from .dominio import ErroreDominio

ESTENSIONI_AMMESSE = (".pdf", ".docx", ".txt", ".md", ".xlsx", ".pptx", ".zip", ".png", ".jpg", ".jpeg")
_SENZA_PAGINE_FISSE = dominio.SENZA_PAGINE_FISSE  # testo estratto come pagina 1 (regola unica in dominio)


def _sha256(percorso: Path) -> str:
    h = hashlib.sha256()
    with open(percorso, "rb") as f:
        for blocco in iter(lambda: f.read(1024 * 1024), b""):
            h.update(blocco)
    return h.hexdigest()


def _nome_sanificato(nome: str) -> str:
    base = Path(nome.replace("\\", "/")).name
    stem, ext = Path(base).stem, Path(base).suffix.lower()
    stem = re.sub(r"[^A-Za-z0-9._-]+", "_", stem)
    # G9-04, stessa forma (§4.2): niente «..» nel nome interno (lo schema lo rifiuta: «verbale..finale» falliva)
    stem = re.sub(r"\.{2,}", ".", stem).strip("._") or "documento"
    ext = re.sub(r"[^a-z0-9.]+", "", ext)
    return stem[:80] + ext


# ---------------------------------------------------------------- estrazione del testo

def _estrai_pdf(percorso: Path) -> tuple[list[str], int | None, list[str]]:
    """Ritorna (testi per pagina, numero pagine, avvisi)."""
    from pypdf import PdfReader
    avvisi: list[str] = []
    lettore = PdfReader(str(percorso))
    if lettore.is_encrypted:
        try:
            if not lettore.decrypt(""):
                return [], None, ["PDF protetto da password: testo non estratto."]
        except Exception as e:  # noqa: BLE001 - qualunque errore di decifratura diventa un avviso
            return [], None, [f"PDF cifrato, testo non estratto ({e})."]
    testi: list[str] = []
    for i, pagina in enumerate(lettore.pages, start=1):
        try:
            testi.append((pagina.extract_text() or "").strip().translate(_NEUTRALIZZA))  # G21-01
        except Exception as e:  # noqa: BLE001
            testi.append("")
            avvisi.append(f"errore nell'estrazione della pagina {i}: {e}")
    return testi, len(testi), avvisi


# G8-01 (audit giro 8): una sola descrizione di ciò che si legge di un Word, usata dalla sezione Documenti e dalla
# copertura inviata all'assistente
AMBITO_WORD = "testo letto da corpo, tabelle, caselle di testo, intestazioni e piè di pagina; note e commenti esclusi"

_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
_MC_FALLBACK = "{http://schemas.openxmlformats.org/markup-compatibility/2006}Fallback"


# G16-01/G17 (audit giri 16-17): l'estrazione dei Word ha tre proprietà, ciascuna con una regola sola.
# (1) Nessun contenuto escluso entra: _ESCLUSI vale per i paragrafi, per le caselle di testo e per il controllo.
# (2) Nessun contenuto si omette in silenzio: dentro un paragrafo ogni elemento è testo decodificato, oppure un
#     marcatore senza contenuto dichiarato, oppure un contenitore da attraversare; tutto il resto (simboli, campi data,
#     numeri di pagina, rimandi alle note, formule, disegni, elementi sconosciuti) lascia un SEGNAPOSTO, che separa ciò
#     che ha accanto (un connettore per la verifica delle citazioni) invece di unirlo: «2[simbolo] dicembre» non
#     diventa mai «2 dicembre». (3) Solo le intestazioni e i piè di pagina attivi entrano, una volta sola.
_MC = "{http://schemas.openxmlformats.org/markup-compatibility/2006}"
SEGNAPOSTO = "\ufffc"  # U+FFFC: sostituisce un oggetto che non si può rappresentare come testo
# G20-01 (audit giro 20): un segmento con formattazione che ne cambia il valore (apice, pedice, posizione, barrato)
# resta leggibile ma è delimitato da due segni distinti; la verifica delle citazioni lo tratta come NON citabile per
# intero (ai/proposte.py), non solo come un confine da non attraversare.
INIZIO_ALTERATO = "\ufff9"  # U+FFF9 INTERLINEAR ANNOTATION ANCHOR
FINE_ALTERATO = "\ufffb"  # U+FFFB INTERLINEAR ANNOTATION TERMINATOR
SEGNI = (SEGNAPOSTO, INIZIO_ALTERATO, FINE_ALTERATO)
# G21-01 (audit giro 21): i caratteri di questo blocco che arrivano DAL DOCUMENTO non possono fare da segni di
# controllo: diventano il segnaposto (in ogni formato, prima di ogni altro uso del testo).
_NEUTRALIZZA = str.maketrans({"\ufff9": SEGNAPOSTO, "\ufffa": SEGNAPOSTO, "\ufffb": SEGNAPOSTO})


def testo_leggibile(testo) -> bool:
    """G21-03 (audit giro 21): regola unica del «testo disponibile»: resta almeno una lettera o una cifra fuori dai
    segni del programma (un testo fatto solo di segnaposto o di spazi non è un testo)."""
    return isinstance(testo, str) and any(ch.isalnum() for ch in testo)
_ESCLUSI = frozenset({_W + "del", _W + "moveFrom", _MC_FALLBACK})  # cancellato, spostato altrove, copia di riserva
_TESTO_SPECIALE = {_W + "tab": "\t", _W + "ptab": "\t", _W + "br": "\n", _W + "cr": "\n",
                   _W + "noBreakHyphen": "-", _W + "softHyphen": ""}
_SENZA_CONTENUTO = frozenset(_W + n for n in (
    "pPr", "rPr", "sdtPr", "sdtEndPr", "smartTagPr", "customXmlPr", "fldChar", "instrText", "delInstrText",
    "lastRenderedPageBreak", "bookmarkStart", "bookmarkEnd", "proofErr", "commentRangeStart", "commentRangeEnd",
    "commentReference", "permStart", "permEnd", "moveFromRangeStart", "moveFromRangeEnd", "moveToRangeStart",
    "moveToRangeEnd", "customXmlInsRangeStart", "customXmlInsRangeEnd", "customXmlDelRangeStart",
    "customXmlDelRangeEnd", "customXmlMoveFromRangeStart", "customXmlMoveFromRangeEnd", "customXmlMoveToRangeStart",
    "customXmlMoveToRangeEnd", "annotationRef", "separator", "continuationSeparator", "footnoteRef", "endnoteRef"))
# contenitori che portano testo nei loro figli (si attraversano); markup compatibility: solo la scelta principale
_CONTENITORI = frozenset(_W + n for n in (
    "r", "hyperlink", "sdt", "sdtContent", "smartTag", "customXml", "fldSimple", "ins", "moveTo", "dir", "bdo")) \
    | {_MC + "AlternateContent", _MC + "Choice"}
# oggetti che possono contenere caselle di testo: segnaposto qui, contenuto letto a parte da _caselle_docx
_OGGETTI = frozenset({_W + "pict", _W + "drawing", _W + "object"})


# G18-01 (audit giro 18): la stessa classificazione vale per i blocchi (corpo, celle, intestazioni, caselle):
# paragrafi, tabelle, contenitori da attraversare, metadati senza contenuto dichiarati; ogni altro blocco (contenuto
# importato w:altChunk, sottodocumenti, elementi sconosciuti) lascia una riga con il segnaposto, mai un buco.
_METADATI_BLOCCO = _SENZA_CONTENUTO | frozenset(_W + n for n in ("sectPr", "tcPr", "tblPr", "tblGrid", "trPr",
                                                                   "tblPrEx"))
_CONTENITORI_BLOCCO = frozenset({_W + "customXml", _W + "sdtContent", _W + "ins", _W + "moveTo",
                                 _MC + "AlternateContent", _MC + "Choice"})


def _alternative_ambigue(radice) -> int:
    """G18-02 (audit giro 18): una sola selezione delle alternative di compatibilità, comune a paragrafi, caselle,
    intestazioni e controllo. Un mc:AlternateContent si legge solo se ha esattamente una scelta (il caso dei Word):
    si legge quella, mai la copia di riserva (esclusa da _ESCLUSI). Con più scelte (o nessuna) il programma non sa
    quale rappresentazione è quella corrente: ritorna quante sono, e il documento resta senza testo."""
    return sum(1 for ac in radice.iter(_MC + "AlternateContent")
               if not _escluso(ac) and len(ac.findall(_MC + "Choice")) != 1)


def _cancellato(el) -> bool:
    """G19-02 (audit giro 19): cancellazioni dichiarate come proprietà invece che come involucro: una riga di
    tabella con w:trPr/w:del, una cella con w:tcPr/w:cellDel."""
    if el.tag == _W + "tr":
        return el.find(f"{_W}trPr/{_W}del") is not None
    if el.tag == _W + "tc":
        return el.find(f"{_W}tcPr/{_W}cellDel") is not None
    return False


def _escluso(el, fino_a=None) -> bool:
    """Vero se el, o un suo antenato fino a `fino_a` (escluso), è un contenuto escluso: dentro un involucro di
    _ESCLUSI o marcato come cancellato nelle proprietà (G19-02). Una funzione sola per le tabelle, le caselle di
    testo e il controllo; i paragrafi applicano la stessa _ESCLUSI scendendo."""
    for a in (el, *el.iterancestors()):
        if a is fino_a:
            return False
        if a.tag in _ESCLUSI or _cancellato(a):
            return True
    return False


# G19-01 (audit giro 19): la formattazione che cambia il valore o la visibilità del testo non si appiattisce in testo
# ordinario. Proprietà effettive di un run (dirette, poi stile di carattere con i suoi stili di base, poi stile di
# paragrafo, poi valori predefiniti del documento): nascosto (w:vanish) → il testo è sostituito da un segnaposto;
# apice o pedice (w:vertAlign), posizione alzata o abbassata (w:position), barrato (w:strike, w:dstrike) → il testo
# resta fra due segnaposto, che lo separano da ciò che ha accanto («2⁰» non diventa «20»). Per le proprietà a
# interruttore (nascosto, barrato) basta un livello attivo, senza la regola XOR degli stili: nel dubbio separa.
_FORMATI = contextvars.ContextVar("formati_word", default=None)
_INTERRUTTORI = (_W + "vanish", _W + "strike", _W + "dstrike")
_DISATTIVO = {"0", "false", "off", "none"}


def _attivo(el) -> bool:
    return el is not None and str(el.get(_W + "val", "true")).lower() not in _DISATTIVO


class _Formati:
    def __init__(self, stili):
        self._stili = {}
        self._predefiniti = None
        self._paragrafo_predefinito = None  # lo stile con w:default="1" (non sempre «Normal»: «Normale», …)
        if stili is not None:
            for st in stili.iter(_W + "style"):
                self._stili[(st.get(_W + "type"), st.get(_W + "styleId"))] = st
                predefinito = str(st.get(_W + "default", "")).lower() in ("1", "true", "on")
                if st.get(_W + "type") == "paragraph" and predefinito:
                    self._paragrafo_predefinito = st.get(_W + "styleId")
            self._predefiniti = stili.find(f"{_W}docDefaults/{_W}rPrDefault/{_W}rPr")

    def _catena(self, tipo, ident):
        visti = set()
        while ident and (tipo, ident) in self._stili and ident not in visti:
            visti.add(ident)
            st = self._stili[(tipo, ident)]
            yield st.find(_W + "rPr")
            base = st.find(_W + "basedOn")
            ident = base.get(_W + "val") if base is not None else None

    def livelli(self, run, paragrafo):
        """Le w:rPr che valgono per il run, dalla più forte alla più debole."""
        diretta = run.find(_W + "rPr")
        yield diretta
        stile_r = diretta.find(_W + "rStyle") if diretta is not None else None
        if stile_r is not None:
            yield from self._catena("character", stile_r.get(_W + "val"))
        ppr = paragrafo.find(_W + "pPr") if paragrafo is not None else None
        stile_p = ppr.find(_W + "pStyle") if ppr is not None else None
        yield from self._catena("paragraph", stile_p.get(_W + "val") if stile_p is not None
                                else self._paragrafo_predefinito)
        yield self._predefiniti

    def modo(self, run, paragrafo) -> str:
        """'nascosto', 'separato' o 'ordinario'."""
        livelli = [x for x in self.livelli(run, paragrafo) if x is not None]
        if any(_attivo(x.find(_W + "vanish")) or _attivo(x.find(_W + "specVanish")) for x in livelli):
            return "nascosto"
        if any(_attivo(x.find(t)) for x in livelli for t in _INTERRUTTORI[1:]):
            return "separato"
        for x in livelli:  # non interruttori: vale il livello più forte che li indica
            va = x.find(_W + "vertAlign")
            if va is not None:
                if va.get(_W + "val") in ("superscript", "subscript"):
                    return "separato"
                break
        for x in livelli:
            pos = x.find(_W + "position")
            if pos is not None:
                if str(pos.get(_W + "val", "0")).lstrip("+-0") != "":
                    return "separato"
                break
        return "ordinario"


def _modo_run(run) -> str:
    formati = _FORMATI.get()
    if formati is None:
        return "ordinario"
    paragrafo = next((a for a in run.iterancestors(_W + "p")), None)
    return formati.modo(run, paragrafo)


def _testo_paragrafo(paragrafo, visti: set | None, segnaposti: list | None = None) -> str:
    parti: list[str] = []

    def visita(el):
        for figlio in el:
            tag = figlio.tag
            if not isinstance(tag, str) or tag in _ESCLUSI or tag in _SENZA_CONTENUTO:
                continue  # commenti XML; contenuti esclusi; marcatori senza contenuto
            if tag == _W + "t":
                parti.append((figlio.text or "").translate(_NEUTRALIZZA))  # G21-01
                if visti is not None:
                    visti.add(figlio)
            elif tag in _TESTO_SPECIALE:
                parti.append(_TESTO_SPECIALE[tag])
            elif tag == _W + "r" and (modo := _modo_run(figlio)) != "ordinario":
                if modo == "nascosto":  # sostituito, e i suoi w:t contano come attraversati
                    parti.append(SEGNAPOSTO)
                    if visti is not None:
                        visti.update(figlio.iter(_W + "t"))
                else:  # valore cambiato: leggibile, ma fra i segni di un segmento non citabile (G20-01)
                    parti.append(INIZIO_ALTERATO)
                    visita(figlio)
                    parti.append(FINE_ALTERATO)
            elif tag in _CONTENITORI:
                visita(figlio)
            else:  # oggetto o elemento che non si sa rendere come testo: un segnaposto, mai un buco
                parti.append(SEGNAPOSTO)
                if segnaposti is not None and tag not in _OGGETTI:
                    segnaposti.append(tag.rsplit("}", 1)[-1])

    visita(paragrafo)
    return "".join(parti)


def _blocchi_docx(contenitore, genitore, visti: set | None = None, segnaposti: list | None = None) -> list[str]:
    """G6-04 (audit giro 6): righe di testo di un contenitore Word (corpo, cella, intestazione, casella di testo),
    in ordine: paragrafi, tabelle (anche annidate nelle celle), controlli di contenuto e caselle di testo."""
    from docx.table import Table
    righe: list[str] = []
    for el in contenitore.iterchildren():
        if not isinstance(el.tag, str) or el.tag in _ESCLUSI or el.tag in _METADATI_BLOCCO:
            continue
        if el.tag == _W + "p":
            t = _testo_paragrafo(el, visti, segnaposti).strip()
            if t:
                righe.append(t)
            righe.extend(_caselle_docx(el, genitore, visti, segnaposti))
        elif el.tag == _W + "tbl":
            for riga in Table(el, genitore).rows:
                if _escluso(riga._tr):  # G19-02: riga cancellata con le revisioni
                    continue
                celle = []
                precedente = None
                for c in riga.cells:
                    if _escluso(c._tc):  # G19-02: cella cancellata con le revisioni
                        continue
                    # G5-04 (audit giro 5): una cella unita su più colonne compare ripetuta con lo stesso elemento
                    # XML; si salta per identità dell'elemento, non per uguaglianza del testo
                    if c._tc is precedente:
                        continue
                    precedente = c._tc
                    celle.append(" ".join(_blocchi_docx(c._tc, genitore, visti, segnaposti)).strip())
                if any(celle):
                    righe.append(" | ".join(celle))
        elif el.tag == _W + "sdt":
            contenuto = el.find(_W + "sdtContent")
            if contenuto is not None:
                righe.extend(_blocchi_docx(contenuto, genitore, visti, segnaposti))
        elif el.tag in _CONTENITORI_BLOCCO:
            righe.extend(_blocchi_docx(el, genitore, visti, segnaposti))
        else:  # blocco che non si sa leggere: una riga con il segnaposto, mai un buco (G18-01)
            righe.append(SEGNAPOSTO)
            if segnaposti is not None:
                segnaposti.append(el.tag.rsplit("}", 1)[-1])
    return righe


def _caselle_docx(paragrafo, genitore, visti: set | None = None, segnaposti: list | None = None) -> list[str]:
    """Testo delle caselle di testo ancorate a un paragrafo, con la stessa regola delle esclusioni dei paragrafi
    (G17-01): mai una casella dentro un testo cancellato o spostato altrove, né la copia di riserva mc:Fallback.
    Una casella dentro un'altra casella si legge attraverso quella esterna."""
    righe: list[str] = []
    for casella in paragrafo.iter(_W + "txbxContent"):
        if _escluso(casella, paragrafo) or any(x.tag == _W + "txbxContent"
                                               for x in _antenati_fino_a(casella, paragrafo)):
            continue
        righe.extend(_blocchi_docx(casella, genitore, visti, segnaposti))
    return righe


def _antenati_fino_a(el, fino_a):
    for x in el.iterancestors():
        if x is fino_a:
            return
        yield x


def _testo_non_letto(radice, visti: set) -> int:
    """G16-01/G17-01: confronto del testo attraversato con tutto il testo della parte. Conta i caratteri di testo
    corrente (fuori da _ESCLUSI) NON attraversati e quelli attraversati ma esclusi (un contenuto escluso entrato):
    diverso da zero = estrazione non fedele."""
    difformi = 0
    for t in radice.iter(_W + "t"):
        if not (t.text or "").strip():
            continue
        if _escluso(t) == (t in visti):
            difformi += len(t.text.strip())
    return difformi


def _estrai_docx(percorso: Path) -> tuple[list[str], int | None, list[str]]:
    import docx
    d = docx.Document(str(percorso))
    gettone = _FORMATI.set(_Formati(d.styles.element))
    try:
        return _estrai_docx_con_formati(d)
    finally:
        _FORMATI.reset(gettone)


def _estrai_docx_con_formati(d) -> tuple[list[str], int | None, list[str]]:
    visti: set = set()
    segnaposti: list[str] = []
    ambigue = _alternative_ambigue(d.element.body)
    righe = _blocchi_docx(d.element.body, d, visti, segnaposti)
    non_letti = _testo_non_letto(d.element.body, visti)
    # G17-03 (audit giro 17): solo le varianti ATTIVE di intestazioni e piè di pagina (quella normale sempre; la prima
    # pagina se la sezione ha «Prima pagina diversa»; le pagine pari se il documento ha «Pari e dispari diverse»), con
    # la definizione propria o ereditata dalle sezioni precedenti, ciascuna una volta sola. Limite dichiarato: una
    # variante attiva può non comparire su nessuna pagina (dipende dall'impaginazione, che il programma non calcola).
    pari = d.settings.odd_and_even_pages_header_footer
    lette: set = set()
    for sezione in d.sections:
        prima = sezione.different_first_page_header_footer
        for nome, parte, attiva in (("Intestazione", sezione.header, True),
                                    ("Intestazione", sezione.first_page_header, prima),
                                    ("Intestazione", sezione.even_page_header, pari),
                                    ("Piè di pagina", sezione.footer, True),
                                    ("Piè di pagina", sezione.first_page_footer, prima),
                                    ("Piè di pagina", sezione.even_page_footer, pari)):
            if not attiva:
                continue
            radice = parte._element  # definizione propria o ereditata
            if radice in lette:
                continue
            lette.add(radice)
            ambigue += _alternative_ambigue(radice)
            righe.extend(f"[{nome}] {r}" for r in _blocchi_docx(radice, parte, visti, segnaposti))
            non_letti += _testo_non_letto(radice, visti)
    if ambigue:
        return [""], None, [f"il Word contiene {ambigue} rappresentazioni alternative (mc:AlternateContent) fra cui il "
                            "programma non sa scegliere quella corrente: per non conservare un testo che il documento "
                            "non mostra, il testo non è stato estratto. Salvalo come PDF e caricalo di nuovo, oppure "
                            "caricalo come file di testo."]
    if non_letti:
        # nel dubbio nessun testo: un testo con buchi farebbe risultare «trovate» frasi che il documento non contiene
        return [""], None, [f"il Word contiene testo in strutture non riconosciute ({non_letti} caratteri): per non "
                            "conservare un testo incompleto, il testo non è stato estratto. Salvalo come PDF e "
                            "caricalo di nuovo, oppure caricalo come file di testo."]
    avvisi = []
    if segnaposti:
        tipi = ", ".join(sorted(set(segnaposti)))
        avvisi.append(f"{len(segnaposti)} elementi non rappresentabili come testo ({tipi}) sono indicati con un "
                      "segnaposto: le frasi che li contengono non risultano come citazioni verificate.")
    return ["\n".join(righe)], None, avvisi


def _estrai_testo_semplice(percorso: Path) -> tuple[list[str], int | None, list[str]]:
    grezzo = percorso.read_bytes()
    avvisi: list[str] = []
    try:
        testo = grezzo.decode("utf-8-sig")
    except UnicodeDecodeError:
        testo = grezzo.decode("cp1252", errors="replace")
        avvisi.append("il file non è in UTF-8: letto come Windows-1252, alcuni caratteri potrebbero essere errati.")
    return [testo.strip().translate(_NEUTRALIZZA)], None, avvisi  # come il Word: nessuna pagina fissa (R14)


def estrai_testo(percorso: Path) -> tuple[list[str], int | None, list[str]]:
    """Ritorna (testi per pagina, valore per documento.pagine, avvisi). Non solleva: gli errori sono avvisi."""
    ext = percorso.suffix.lower()
    try:
        if ext == ".pdf":
            testi, pagine, avvisi = _estrai_pdf(percorso)
        elif ext == ".docx":
            testi, pagine, avvisi = _estrai_docx(percorso)
        elif ext in (".txt", ".md"):
            testi, pagine, avvisi = _estrai_testo_semplice(percorso)
        else:
            return [], None, ["formato senza estrazione del testo: il documento è conservato ma l'assistente "
                              "non potrà leggerlo."]
    except Exception as e:  # noqa: BLE001 - l'estrazione non deve mai impedire il caricamento
        return [], None, [f"estrazione del testo non riuscita ({type(e).__name__}: {e}): il documento è conservato "
                          "ma il suo testo non è disponibile."]
    if ext == ".pdf":
        vuote = [str(i) for i, t in enumerate(testi, start=1) if not t]
        if vuote and len(vuote) == len(testi) and testi:
            avvisi.append("nessuna pagina con testo estraibile — probabilmente una scansione: serve un OCR.")
        elif vuote:
            avvisi.append("pagine senza testo estraibile: " + ", ".join(vuote) + " — probabilmente scansioni")
    elif testi and not testi[0]:
        avvisi.append("nessun testo trovato nel documento.")
    return testi, pagine, avvisi


# ---------------------------------------------------------------- caricamento

def _copertura_da_righe(doc: dict, righe: list[dict]) -> dict:
    totali = dominio.limite_pagine_testo(doc["pagine"], doc["nome_originale"])
    # G6-03: una riga fuori dalle pagine del documento non conta (non esiste)
    con_testo = [r for r in righe if 1 <= r["pagina"] <= totali and testo_leggibile(r["testo"])]  # G21-03
    return {"pagine_totali": totali, "pagine_con_testo": len(con_testo),
            "caratteri": sum(len(r["testo"]) for r in con_testo)}


def carica_documento(a: Archivio, ruolo: str, percorso_id: str, tipo: str, percorso_file: str | Path, *,
                     nome_originale: str | None = None) -> dict:
    """G6-07 (audit giro 6): `nome_originale` è il nome con cui l'utente conosce il file (dal browser); se manca è il
    nome del file indicato. Il file interno ha sempre un nome sanificato."""
    dominio.leggi_percorso(a, percorso_id)
    if ruolo not in dominio.RUOLI:
        raise ErroreDominio("Ruolo non valido.")
    if not isinstance(tipo, str) or tipo not in mn.TIPI_DOCUMENTO:
        raise ErroreDominio("Tipo di documento non valido: scegli uno dei tipi proposti nella checklist.")
    sorgente = Path(percorso_file)
    if not sorgente.is_file():
        raise ErroreDominio(f"Il file indicato non esiste o non è un file: {sorgente}")
    nome_originale = nome_originale or sorgente.name
    if not dominio.nome_file_valido(nome_originale):  # G9-06, §4.2: la stessa regola anche per un file indicato
        raise ErroreDominio("Il nome del file non è valido: rinominalo (senza caratteri di controllo né a capo) e "
                            "riprova.")
    ext = sorgente.suffix.lower()
    if ext not in ESTENSIONI_AMMESSE:
        raise ErroreDominio(f"Formato '{ext or '(nessuna estensione)'}' non ammesso. Formati ammessi: "
                            + ", ".join(ESTENSIONI_AMMESSE) + ".")
    if dominio.estensione_originale(nome_originale) != ext:
        # G22-01 (audit giro 22): il formato si riconosce dal file, il controllo d'integrità dal nome originale: le due
        # estensioni devono coincidere, altrimenti un caricamento accettato lascerebbe un archivio non valido
        raise ErroreDominio("L'estensione del nome del file non è valida (contiene caratteri non ammessi o non "
                            "corrisponde al formato): rinomina il file con un'estensione semplice, per esempio "
                            "«.pdf» o «.txt», e riprova.")
    try:
        sha_origine = _sha256(sorgente)
    except OSError as e:
        raise ErroreDominio(f"Impossibile leggere il file indicato ({e.strerror or e}).")
    dimensione = sorgente.stat().st_size
    if dimensione == 0:
        raise ErroreDominio("Il file indicato è vuoto.")

    did = dominio.nuovo_id()
    nome = _nome_sanificato(sorgente.name)
    relativo = f"documenti/{did}_{nome}"
    destinazione = config.cartella_dati() / relativo
    try:
        shutil.copyfile(sorgente, destinazione)  # la sorgente è aperta solo in lettura (I7)
    except OSError as e:
        destinazione.unlink(missing_ok=True)
        raise ErroreDominio(f"Copia del documento non riuscita ({e.strerror or e}).")
    if _sha256(destinazione) != sha_origine:
        destinazione.unlink(missing_ok=True)
        raise ErroreDominio("La copia del documento non è identica all'originale (impronta sha256 diversa): "
                            "caricamento annullato, riprova.")

    testi, pagine, avvisi = estrai_testo(destinazione)
    if pagine == 0:
        # G5-03 (audit giro 5): un PDF leggibile ma senza pagine non è un documento (e pagine = 0 viola I10)
        destinazione.unlink(missing_ok=True)
        raise ErroreDominio("Il PDF non contiene pagine: carica un documento PDF con almeno una pagina.")
    try:
        with a.transazione():
            a.esegui("INSERT INTO documento (id, percorso_id, tipo, nome_originale, sha256, byte, pagine, "
                     "file_interno, caricato_il, caricato_da, avvisi) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                     (did, percorso_id, tipo, nome_originale, sha_origine, dimensione, pagine, relativo,
                      dominio.adesso(), ruolo, dominio.avvisi_json(avvisi)))  # G21-02: conservati
            for n, t in enumerate(testi, start=1):
                a.esegui("INSERT INTO testo_pagina (documento_id, pagina, testo) VALUES (?,?,?)", (did, n, t))
            dominio.imposta_checklist(a, percorso_id, tipo, "caricato")
    except Exception:
        destinazione.unlink(missing_ok=True)  # la copia appena creata da questa chiamata, non un dato dell'utente
        raise
    return leggi_documento(a, did)


def carica_da_bytes(a: Archivio, ruolo: str, percorso_id: str, tipo: str, nome_file: str,
                    contenuto: bytes) -> dict:
    # G6-07 (audit giro 6): si conserva il nome originale (senza cartelle), si sanifica solo il nome del file interno
    originale = Path(str(nome_file or "").replace("\\", "/")).name.strip()
    if not dominio.nome_file_valido(originale):  # G6-07, G9-06: la stessa regola del ripristino
        raise ErroreDominio("Il nome del file non è valido: rinominalo (senza caratteri di controllo) e riprova.")
    nome = _nome_sanificato(originale)
    if not Path(nome).suffix:
        raise ErroreDominio("Il nome del file non ha estensione: impossibile riconoscere il formato.")
    # G22-01 (audit giro 22): l'estensione sanificata e quella del nome originale si confrontano in carica_documento
    if not contenuto:
        raise ErroreDominio("Il file ricevuto è vuoto.")
    # G71-03 (audit giro 71): la cartella temporanea e il file provvisorio possono non riuscire (disco pieno, cartella
    # temporanea non scrivibile): errore che spiega, prima di toccare l'archivio
    try:
        cartella_tmp = tempfile.TemporaryDirectory(prefix="tutorprova_")
    except OSError as e:
        raise ErroreDominio(_motivo_provvisorio(e), 503) from None
    with cartella_tmp as tmp:
        provvisorio = Path(tmp) / nome
        try:
            provvisorio.write_bytes(contenuto)
        except OSError as e:
            raise ErroreDominio(_motivo_provvisorio(e), 503) from None
        return carica_documento(a, ruolo, percorso_id, tipo, provvisorio, nome_originale=originale)


def _motivo_provvisorio(e: OSError) -> str:
    causa = "il disco è pieno" if e.errno == errno.ENOSPC else f"il sistema ha risposto: {e.strerror or 'errore'}"
    return (f"Non riesco a preparare il documento ricevuto nella cartella temporanea del sistema ({causa}). "
            "Nessun documento è stato aggiunto. Libera spazio sul disco, poi riprova.")


def leggi_documento(a: Archivio, documento_id: str) -> dict:
    doc = a.riga("SELECT * FROM documento WHERE id = ?", (documento_id,))
    if not doc:
        raise ErroreDominio("Documento non trovato.", 404)
    cop = _copertura_da_righe(doc, a.righe(
        "SELECT pagina, testo FROM testo_pagina WHERE documento_id = ?", (documento_id,)))
    doc["pagine_totali"] = cop["pagine_totali"]
    doc["pagine_estratte"] = cop["pagine_con_testo"]
    doc["avvisi"] = dominio.avvisi_da_json(doc.get("avvisi"))  # G21-02: quelli conservati col documento
    return doc


# ---------------------------------------------------------------- lettura

def copertura(a: Archivio, documento_id: str) -> dict:
    doc = a.riga("SELECT * FROM documento WHERE id = ?", (documento_id,))
    if not doc:
        raise ErroreDominio("Documento non trovato.", 404)
    return _copertura_da_righe(doc, a.righe(
        "SELECT pagina, testo FROM testo_pagina WHERE documento_id = ?", (documento_id,)))


def testo(a: Archivio, documento_id: str, max_caratteri: int | None = None) -> dict:
    """Testo con intestazioni '[pagina N]'. Se supera max_caratteri tronca a confine di pagina e lo dichiara."""
    cop = copertura(a, documento_id)
    righe = a.righe("SELECT pagina, testo FROM testo_pagina WHERE documento_id = ? ORDER BY pagina",
                    (documento_id,))
    blocchi, incluse, usati, troncato = [], [], 0, False
    for r in righe:
        if not r["testo"].strip():
            continue
        blocco = f"[pagina {r['pagina']}]\n{r['testo']}"
        costo = len(blocco) + (2 if blocchi else 0)
        if max_caratteri is not None and usati + costo > max_caratteri:
            troncato = True
            break
        blocchi.append(blocco)
        incluse.append(r["pagina"])
        usati += costo
    return {"testo": "\n\n".join(blocchi), "pagine_incluse": incluse,
            "pagine_totali": cop["pagine_totali"], "troncato": troncato}


def elenco_documenti(a: Archivio, percorso_id: str) -> list[dict]:
    dominio.leggi_percorso(a, percorso_id)
    ids = a.righe("SELECT id FROM documento WHERE percorso_id = ? ORDER BY caricato_il, id", (percorso_id,))
    return [leggi_documento(a, r["id"]) for r in ids]


# ---------------------------------------------------------------- eliminazione (quarantena)

def percorso_interno(file_interno: str) -> Path:
    """R08 (audit giro 1): il percorso registrato nell'archivio (che può venire da un backup) deve restare
    dentro la cartella `documenti` del programma; altrimenti si rifiuta, senza toccare il file."""
    radice = (config.cartella_dati() / "documenti").resolve()
    p = (config.cartella_dati() / str(file_interno or "")).resolve()
    if radice not in p.parents:
        raise ErroreDominio("Percorso interno del documento non valido: operazione rifiutata.", 400)
    return p


def elimina_documento(a: Archivio, ruolo: str, documento_id: str) -> None:
    with a.esclusiva():  # G4-02: controllo dell'ultimo file, spostamento e cancellazione senza interferenze
        return _elimina_documento(a, ruolo, documento_id)


def _elimina_documento(a: Archivio, ruolo: str, documento_id: str) -> None:
    doc = a.riga("SELECT * FROM documento WHERE id = ?", (documento_id,))
    if not doc:
        raise ErroreDominio("Documento non trovato.", 404)
    if doc["caricato_da"] != ruolo:
        raise ErroreDominio(f"Questo documento l'ha caricato il {doc['caricato_da']}: solo lui può eliminarlo.", 403)
    # D-031 (audit giro 3, G3-07): dopo il primo avvio un documento obbligatorio resta sempre risolto
    perc = a.riga("SELECT avvio_completato FROM percorso WHERE id = ?", (doc["percorso_id"],))
    altri = a.riga("SELECT COUNT(*) AS n FROM documento WHERE percorso_id = ? AND tipo = ? AND id <> ?",
                   (doc["percorso_id"], doc["tipo"], documento_id))["n"]
    voce = a.riga("SELECT esito, nota FROM checklist WHERE percorso_id = ? AND tipo = ?",
                  (doc["percorso_id"], doc["tipo"]))
    gia_segnata = bool(voce) and voce["esito"] != "caricato" and dominio.voce_risolta(
        {"esito": voce["esito"], "nota": voce["nota"], "obbligatorio": True})
    if perc and perc["avvio_completato"] and mn.TIPI_DOCUMENTO[doc["tipo"]]["obbligatorio"] and not altri \
            and not gia_segnata:
        raise ErroreDominio(f"«{mn.TIPI_DOCUMENTO[doc['tipo']]['nome']}» è un documento obbligatorio e questo è "
                            "l'unico file caricato: carica prima il nuovo file, oppure segna il documento come non "
                            "disponibile (a chi richiederlo) o non pertinente (il motivo); poi potrai eliminare "
                            "questo.", 409)
    base = config.cartella_dati()
    # G9-04 (audit giro 9): il file si sposta solo se è davvero di questo documento e di nessun altro
    dominio.valida_file_interno(documento_id, doc["file_interno"])
    if a.riga("SELECT 1 AS x FROM documento WHERE file_interno = ? AND id <> ?", (doc["file_interno"], documento_id)):
        raise ErroreDominio("Il file interno di questo documento è registrato anche per un altro documento: "
                            "eliminazione rifiutata, nessun file spostato. Verifica l'archivio (backup).", 409)
    origine = percorso_interno(doc["file_interno"])
    quarantena = base / "quarantena"
    quarantena.mkdir(exist_ok=True)
    spostato = None
    if origine.exists():
        spostato = quarantena / origine.name
        if spostato.exists():  # nessuna sovrascrittura in quarantena: nome reso unico
            spostato = quarantena / f"{origine.stem}.{dominio.nuovo_id()[:8]}{origine.suffix}"
        try:
            shutil.move(str(origine), str(spostato))  # nessuna cancellazione: il file resta in quarantena
        except OSError:
            # Su Windows un file aperto (da Word, da un'anteprima, da un download in corso) non si può spostare.
            raise ErroreDominio("Non riesco a spostare il file del documento: probabilmente è aperto in un altro "
                                "programma. Chiudilo e riprova. Il documento non è stato eliminato.", 409)
    try:
        with a.transazione():
            a.esegui("DELETE FROM documento WHERE id = ?", (documento_id,))  # testo_pagina in cascata
            resta = a.riga("SELECT 1 FROM documento WHERE percorso_id = ? AND tipo = ?",
                           (doc["percorso_id"], doc["tipo"]))
            if not resta:
                a.esegui("DELETE FROM checklist WHERE percorso_id = ? AND tipo = ? AND esito = 'caricato'",
                         (doc["percorso_id"], doc["tipo"]))
    except Exception:
        if spostato is not None and spostato.exists():
            shutil.move(str(spostato), str(origine))
        raise
