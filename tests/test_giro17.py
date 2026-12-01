"""Regressioni dell'audit giro 17: estrazione dei Word come sottosistema con tre proprietà sorvegliate separatamente.
(1) Nessun contenuto escluso entra (revisioni cancellate o spostate, copie di riserva: stessa regola per paragrafi,
caselle di testo e controllo). (2) Nessun contenuto si omette in silenzio: ogni elemento che il programma non sa
rendere come testo (simboli, campi data, numeri di pagina, rimandi alle note, formule, oggetti) lascia un segnaposto
che separa, mai un buco che unisce. (3) Solo le intestazioni e i piè di pagina attivi entrano, una volta sola.

Ogni test è stato eseguito sul commit a4310a6 (codice di 51ace55) prima della correzione e lì falliva per la ragione
descritta nel suo commento, salvo quelli dichiarati protettivi (vedi LAVORI/AUDIT/giro17/RIMEDIAZIONE.md)."""

import docx
import pytest
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

from tutorprova import config, documenti
from tutorprova.ai import proposte

SEGNAPOSTO = "\ufffc"


def _testo(f):
    testi, pagine, avvisi = documenti.estrai_testo(f)
    assert pagine is None
    return (testi[0] if testi else ""), avvisi


def _approva(archivio, pid, f, citazione, scadenza="2026-12-02"):
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte", "ai_privacy_ok": {"ponte": True}})
    d = documenti.carica_documento(archivio, "tutor", pid, "ptof", f)
    q = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito",
                      {"fase": "avvio", "titolo": "Bilancio", "proprietario": "neoassunto", "scadenza": scadenza},
                      {"documento_id": d["id"], "pagina": 1, "testo": citazione})
    c = proposte.approva(archivio, "tutor", q["id"], {"conferma_data_documentale": True})["creato"]
    return q, c


# ---------------------------------------------------------------- G17-01

def _casella(testo):
    return parse_xml(
        f'<w:r {nsdecls("w")} xmlns:v="urn:schemas-microsoft-com:vml"><w:pict><v:shape><v:textbox><w:txbxContent><w:p><w:r><w:t>{testo}</w:t></w:r>'
        '</w:p></w:txbxContent></v:textbox></v:shape></w:pict></w:r>')


def _word_casella(tmp_path, involucro):
    d = docx.Document()
    p = d.add_paragraph("Testo corrente senza scadenze.")
    r = _casella("Consegna il 2 dicembre 2026")
    if involucro:
        el = OxmlElement(involucro)
        el.set(qn("w:id"), "1")
        el.set(qn("w:author"), "A")
        el.append(r)
        p._p.append(el)
    else:
        p._p.append(r)
    f = tmp_path / f"casella_{involucro or 'normale'}.docx".replace(":", "_")
    d.save(f)
    return f


@pytest.mark.parametrize("involucro", ["w:del", "w:moveFrom"])
def test_g17_01_casella_esclusa_non_entra(tmp_path, involucro):
    """Sul commit a4310a6 _caselle_docx cercava tutte le caselle del paragrafo senza la regola delle esclusioni: una
    casella dentro un testo cancellato (o spostato altrove) con le revisioni entrava come testo corrente."""
    testo, _ = _testo(_word_casella(tmp_path, involucro))
    assert "Testo corrente senza scadenze." in testo
    assert "2 dicembre 2026" not in testo


@pytest.mark.parametrize("involucro", [None, "w:ins", "w:moveTo"])
def test_g17_01_casella_corrente_letta_una_volta(tmp_path, involucro):
    """Protettivo: una casella normale, o dentro un testo inserito o spostato qui, si legge, una volta sola."""
    testo, _ = _testo(_word_casella(tmp_path, involucro))
    assert testo.count("Consegna il 2 dicembre 2026") == 1


def test_g17_01_fino_al_compito_approvato(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Sul commit a4310a6 la citazione presa da una casella cancellata risultava «trovata» e il compito approvato
    aveva natura «documento»."""
    q, c = _approva(archivio, percorso_tutor["id"], _word_casella(tmp_path, "w:del"), "Consegna il 2 dicembre 2026")
    assert q["verifica_citazione"] == "non_trovata"
    assert c["natura_scadenza"] == "utente" and c["fonte"].endswith(proposte.MARCATORE_NON_VERIFICATA)


def test_g17_01_controllo_nei_due_sensi(tmp_path):
    """Il controllo di completezza vale nei due sensi: conta il testo corrente non attraversato E il testo escluso
    attraversato. Sul commit a4310a6 contava solo il primo, quindi un contenuto escluso entrato non lo rilevava."""
    import docx as _docx
    d = _docx.Document(str(_word_casella(tmp_path, "w:del")))
    tutti = set(d.element.body.iter(documenti._W + "t"))
    assert documenti._testo_non_letto(d.element.body, tutti) > 0


# ---------------------------------------------------------------- G17-02

def _oggetto(tipo):
    if tipo == "sym":
        r = OxmlElement("w:r")
        s = OxmlElement("w:sym")
        s.set(qn("w:font"), "Symbol")
        s.set(qn("w:char"), "F02D")
        r.append(s)
        return r
    if tipo in ("pgNum", "dayShort", "monthLong", "yearLong"):
        r = OxmlElement("w:r")
        r.append(OxmlElement(f"w:{tipo}"))
        return r
    if tipo == "footnoteReference":
        r = OxmlElement("w:r")
        n = OxmlElement("w:footnoteReference")
        n.set(qn("w:id"), "1")
        r.append(n)
        return r
    if tipo == "oMath":
        return parse_xml(f'<m:oMath {nsdecls("m")}><m:r><m:t>1</m:t></m:r></m:oMath>')
    if tipo == "drawing":
        r = OxmlElement("w:r")
        r.append(OxmlElement("w:drawing"))
        return r
    if tipo == "ignoto":
        r = OxmlElement("w:r")
        r.append(parse_xml('<x:qualcosa xmlns:x="urn:esempio"/>'))
        return r
    raise AssertionError(tipo)


OGGETTI = ["sym", "pgNum", "dayShort", "monthLong", "yearLong", "footnoteReference", "oMath", "drawing", "ignoto"]


def _word_oggetto(tmp_path, tipo):
    d = docx.Document()
    p = d.add_paragraph()
    p.add_run("Consegna il 2")
    p._p.append(_oggetto(tipo))
    p.add_run(" dicembre 2026")
    f = tmp_path / f"oggetto_{tipo}.docx"
    d.save(f)
    return f


@pytest.mark.parametrize("tipo", OGGETTI)
def test_g17_02_oggetto_non_reso_lascia_un_segnaposto(tmp_path, tipo):
    """Sul commit a4310a6 un elemento che rappresenta un contenuto senza w:t (simbolo, campo data, numero di pagina,
    rimando a una nota, formula, disegno, elemento sconosciuto) spariva, e invisibile anche al controllo di
    completezza: «2[simbolo] dicembre» diventava «2 dicembre»."""
    testo, avvisi = _testo(_word_oggetto(tmp_path, tipo))
    assert "Consegna il 2 dicembre 2026" not in testo
    assert f"Consegna il 2{SEGNAPOSTO} dicembre 2026" in testo
    if tipo != "drawing":  # un disegno (per esempio il logo della scuola) non merita un avviso a ogni caricamento
        assert any("segnaposto" in a for a in avvisi), avvisi


def test_g17_02_fino_al_compito_approvato(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Sul commit a4310a6 la citazione «Consegna il 2 dicembre 2026» su «2[simbolo] dicembre» risultava «trovata» e
    il compito approvato aveva natura «documento»."""
    q, c = _approva(archivio, percorso_tutor["id"], _word_oggetto(tmp_path, "sym"), "Consegna il 2 dicembre 2026")
    assert q["verifica_citazione"] == "non_trovata"
    assert c["natura_scadenza"] == "utente"


def test_g17_02_citazione_con_segnaposto_non_verificata():
    """Una citazione che riporta il segnaposto (copiata così dall'assistente) contiene una parte ignota: non è una
    citazione verificata, anche se compare identica nel testo estratto."""
    pagina = f"Consegna il 2{SEGNAPOSTO} dicembre 2026 in segreteria"
    assert not proposte._contiene(pagina, f"Consegna il 2{SEGNAPOSTO} dicembre 2026")
    assert proposte._contiene(pagina, "dicembre 2026 in segreteria")


def test_g17_02_marcatori_senza_contenuto_non_separano(tmp_path):
    """Protettivo: segnalibri, errori di ortografia, inizio e fine dei commenti, permessi, campi (istruzione e
    delimitatori) e interruzioni di pagina già calcolate non sono contenuto: la frase resta intera, senza segnaposto."""
    d = docx.Document()
    p = d.add_paragraph()
    p.add_run("Consegna il 2")
    for tag, attributi in [("w:bookmarkStart", {"w:id": "0", "w:name": "x"}), ("w:bookmarkEnd", {"w:id": "0"}),
                           ("w:proofErr", {"w:type": "spellStart"}), ("w:commentRangeStart", {"w:id": "0"}),
                           ("w:commentRangeEnd", {"w:id": "0"}), ("w:permStart", {"w:id": "0"}),
                           ("w:permEnd", {"w:id": "0"})]:
        el = OxmlElement(tag)
        for k, v in attributi.items():
            el.set(qn(k), v)
        p._p.append(el)
    r = OxmlElement("w:r")
    r.append(OxmlElement("w:lastRenderedPageBreak"))
    p._p.append(r)
    p.add_run("1 dicembre 2026")
    f = tmp_path / "marcatori.docx"
    d.save(f)
    testo, avvisi = _testo(f)
    assert "Consegna il 21 dicembre 2026" in testo and SEGNAPOSTO not in testo, testo
    assert not any("segnaposto" in a for a in avvisi)


# ---------------------------------------------------------------- G17-03

def test_g17_03_intestazione_prima_pagina_inattiva(tmp_path):
    """Sul commit a4310a6 si leggevano tutte le varianti definite: l'intestazione della prima pagina con
    «Prima pagina diversa» spento (rimasta da un modello riusato) entrava come testo del documento."""
    d = docx.Document()
    d.add_paragraph("Documento corrente.")
    s = d.sections[0]
    s.different_first_page_header_footer = False
    s.first_page_header.paragraphs[0].text = "Consegna il 2 dicembre 2026"
    f = tmp_path / "prima_inattiva.docx"
    d.save(f)
    testo, _ = _testo(f)
    assert "Documento corrente." in testo and "2 dicembre 2026" not in testo


def test_g17_03_intestazione_pari_inattiva(tmp_path):
    """Stessa forma trovata dall'autore (§4.2): l'intestazione delle pagine pari senza «Pari e dispari diverse»."""
    d = docx.Document()
    d.add_paragraph("Documento corrente.")
    d.settings.odd_and_even_pages_header_footer = False
    d.sections[0].even_page_header.paragraphs[0].text = "Consegna il 2 dicembre 2026"
    f = tmp_path / "pari_inattiva.docx"
    d.save(f)
    testo, _ = _testo(f)
    assert "2 dicembre 2026" not in testo


def test_g17_03_varianti_attive_lette_una_volta(tmp_path):
    """Protettivo: prima pagina e pagine pari attive si leggono; un'intestazione ereditata da una sezione precedente
    e attivata nella seconda si legge; l'intestazione normale comune a due sezioni si legge una volta sola."""
    d = docx.Document()
    d.add_paragraph("Sezione uno.")
    s1 = d.sections[0]
    s1.header.paragraphs[0].text = "Intestazione comune"
    s1.different_first_page_header_footer = False
    s1.first_page_header.paragraphs[0].text = "Prima pagina ereditata"
    d.settings.odd_and_even_pages_header_footer = True
    s1.even_page_header.paragraphs[0].text = "Pagine pari"
    s2 = d.add_section()
    s2.different_first_page_header_footer = True  # eredita la definizione della prima sezione
    d.add_paragraph("Sezione due.")
    f = tmp_path / "attive.docx"
    d.save(f)
    testo, _ = _testo(f)
    assert testo.count("Intestazione comune") == 1
    assert testo.count("Prima pagina ereditata") == 1
    assert testo.count("Pagine pari") == 1


def test_g17_03_fino_al_compito_approvato(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Sul commit a4310a6 la citazione presa dall'intestazione inattiva risultava «trovata» e il compito approvato
    aveva natura «documento»."""
    d = docx.Document()
    d.add_paragraph("Documento corrente.")
    s = d.sections[0]
    s.different_first_page_header_footer = False
    s.first_page_header.paragraphs[0].text = "Consegna il 2 dicembre 2026"
    f = tmp_path / "intestazione.docx"
    d.save(f)
    q, c = _approva(archivio, percorso_tutor["id"], f, "Consegna il 2 dicembre 2026")
    assert q["verifica_citazione"] == "non_trovata"
    assert c["natura_scadenza"] == "utente"
