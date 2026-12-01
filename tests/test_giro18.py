"""Regressioni dell'audit giro 18: la stessa classificazione dei paragrafi vale per i blocchi (testo, metadati senza
contenuto dichiarati, contenitori, segnaposto per tutto il resto: un blocco importato non sparisce), e le alternative
di compatibilità (mc:AlternateContent) hanno una selezione sola, comune a paragrafi, caselle, intestazioni e
controllo: esattamente una scelta, altrimenti nessun testo e un avviso.

Ogni test è stato eseguito sul commit 2db1e16 (codice di 4091647) prima della correzione e lì falliva per la ragione
descritta nel suo commento, salvo quelli dichiarati protettivi (vedi LAVORI/AUDIT/giro18/RIMEDIAZIONE.md)."""

import docx
import pytest
from docx.opc.packuri import PackURI
from docx.opc.part import Part
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

from tutorprova import config, documenti
from tutorprova.ai import proposte

SEGNAPOSTO = "\ufffc"
MC = 'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006"'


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


# ---------------------------------------------------------------- G18-01

def _word_altchunk(tmp_path):
    d = docx.Document()
    p = d.add_paragraph("Consegna il 2")
    pezzo = Part(PackURI("/word/afchunk.htm"), "text/html", b"<html><body><p>oppure il 3</p></body></html>",
                 d.part.package)
    rid = d.part.relate_to(pezzo, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/aFChunk")
    el = OxmlElement("w:altChunk")
    el.set(qn("r:id"), rid)
    p._p.addnext(el)
    d.add_paragraph("dicembre 2026")
    f = tmp_path / "altchunk.docx"
    d.save(f)
    return f


def test_g18_01_blocco_importato_lascia_un_segnaposto(tmp_path):
    """Sul commit 2db1e16 _blocchi_docx non aveva un ramo per i blocchi non riconosciuti: un w:altChunk (contenuto
    importato da un'altra parte del pacchetto, senza w:t nel corpo) spariva senza avviso, e le righe vicine si
    univano nella verifica («Consegna il 2» + «dicembre 2026»)."""
    testo, avvisi = _testo(_word_altchunk(tmp_path))
    assert testo.split("\n") == ["Consegna il 2", SEGNAPOSTO, "dicembre 2026"], testo
    assert any("altChunk" in a for a in avvisi), avvisi


def test_g18_01_blocco_sconosciuto_senza_testo(tmp_path):
    """Stessa forma trovata dall'autore (§4.2): un qualunque blocco sconosciuto senza w:t spariva allo stesso modo."""
    d = docx.Document()
    d.add_paragraph("Consegna il 2")
    d.element.body.insert(1, d.element.body.makeelement("{urn:esempio}vuoto", {}))
    d.add_paragraph("dicembre 2026")
    f = tmp_path / "ignoto.docx"
    d.save(f)
    testo, _ = _testo(f)
    assert SEGNAPOSTO in testo and "Consegna il 2\ndicembre 2026" not in testo, testo


def test_g18_01_metadati_di_blocco_non_separano(tmp_path):
    """Protettivo: le proprietà della sezione (sempre presenti in fondo al corpo), segnalibri e inizio/fine dei
    commenti fra i paragrafi, proprietà di tabelle e celle non sono contenuto: nessun segnaposto, nessun avviso."""
    d = docx.Document()
    d.add_paragraph("Primo paragrafo")
    corpo = d.element.body
    for tag, attributi in [("w:bookmarkStart", {"w:id": "0", "w:name": "x"}), ("w:bookmarkEnd", {"w:id": "0"}),
                           ("w:commentRangeStart", {"w:id": "1"}), ("w:commentRangeEnd", {"w:id": "1"}),
                           ("w:proofErr", {"w:type": "gramStart"}), ("w:permStart", {"w:id": "2"}),
                           ("w:permEnd", {"w:id": "2"})]:
        el = OxmlElement(tag)
        for k, v in attributi.items():
            el.set(qn(k), v)
        corpo.insert(1, el)
    t = d.add_table(rows=1, cols=2)
    t.cell(0, 0).text = "Cella A"
    t.cell(0, 1).text = "Cella B"
    d.add_paragraph("Ultimo paragrafo")
    f = tmp_path / "metadati.docx"
    d.save(f)
    testo, avvisi = _testo(f)
    assert SEGNAPOSTO not in testo, testo
    assert "Primo paragrafo" in testo and "Cella A | Cella B" in testo and "Ultimo paragrafo" in testo
    assert not avvisi, avvisi


def test_g18_01_fino_al_compito_approvato(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Sul commit 2db1e16 la citazione «Consegna il 2 dicembre 2026», formata unendo le righe intorno al blocco
    importato, risultava «trovata» e il compito approvato aveva natura «documento»."""
    q, c = _approva(archivio, percorso_tutor["id"], _word_altchunk(tmp_path), "Consegna il 2 dicembre 2026")
    assert q["verifica_citazione"] == "non_trovata"
    assert c["natura_scadenza"] == "utente"


# ---------------------------------------------------------------- G18-02

def _alternative(scelte, riserva=True, testo_riserva="Consegna il 4 dicembre 2026"):
    rami = "".join(f'<mc:Choice Requires="w14"><w:r><w:t xml:space="preserve">{t}</w:t></w:r></mc:Choice>'
                   for t in scelte)
    if riserva:
        rami += f'<mc:Fallback><w:r><w:t>{testo_riserva}</w:t></w:r></mc:Fallback>'
    return parse_xml(f'<mc:AlternateContent {nsdecls("w")} {MC}>{rami}</mc:AlternateContent>')


DUE = ["Consegna il 3 dicembre 2026. ", "Consegna il 2 dicembre 2026"]


def _word_alternative(tmp_path, dove, scelte, nome):
    d = docx.Document()
    ac = _alternative(scelte)
    if dove == "corpo":
        d.add_paragraph()._p.append(ac)
    elif dove == "casella":
        p = d.add_paragraph("Testo corrente.")
        r = parse_xml(f'<w:r {nsdecls("w")} xmlns:v="urn:schemas-microsoft-com:vml"><w:pict><v:shape><v:textbox>'
                      '<w:txbxContent><w:p/></w:txbxContent></v:textbox></v:shape></w:pict></w:r>')
        r.find(".//" + qn("w:txbxContent")).find(qn("w:p")).append(ac)
        p._p.append(r)
    elif dove == "intestazione":
        d.add_paragraph("Testo corrente.")
        d.sections[0].header.paragraphs[0]._p.append(ac)
    f = tmp_path / nome
    d.save(f)
    return f


@pytest.mark.parametrize("dove", ["corpo", "casella", "intestazione"])
def test_g18_02_alternative_multiple_nessun_testo(tmp_path, dove):
    """Sul commit 2db1e16 tutti i mc:Choice erano attraversati e concatenati: due rappresentazioni incompatibili
    davano «Consegna il 3 dicembre 2026. Consegna il 2 dicembre 2026». Una selezione non determinabile ora non dà
    testo, con un avviso; la stessa regola per il corpo, le caselle e le intestazioni."""
    testo, avvisi = _testo(_word_alternative(tmp_path, dove, DUE, f"alt_{dove}.docx"))
    assert "2 dicembre 2026" not in testo and "3 dicembre 2026" not in testo, testo
    assert any("alternativ" in a for a in avvisi), avvisi


def test_g18_02_una_scelta_letta_una_volta_senza_riserva(tmp_path):
    """Protettivo: con una sola scelta (il caso normale dei Word) si legge quella, una volta, e mai la copia di
    riserva; nessun avviso."""
    testo, avvisi = _testo(_word_alternative(tmp_path, "corpo", ["Consegna il 2 dicembre 2026"], "una.docx"))
    assert testo.count("Consegna il 2 dicembre 2026") == 1 and "4 dicembre" not in testo, testo
    assert not avvisi, avvisi


def test_g18_02_alternativa_di_blocco(tmp_path):
    """Stessa forma trovata dall'autore (§4.2): sul commit 2db1e16 un'alternativa al livello dei blocchi (fra i
    paragrafi del corpo) spariva, anche con una sola scelta; ora si legge la scelta, mai la riserva."""
    d = docx.Document()
    d.add_paragraph("Prima.")
    ac = parse_xml(f'<mc:AlternateContent {nsdecls("w")} {MC}><mc:Choice Requires="w14"><w:p><w:r>'
                   '<w:t>Paragrafo scelto</w:t></w:r></w:p></mc:Choice><mc:Fallback><w:p><w:r><w:t>Riserva</w:t>'
                   '</w:r></w:p></mc:Fallback></mc:AlternateContent>')
    d.element.body.insert(1, ac)
    d.add_paragraph("Dopo.")
    f = tmp_path / "blocco.docx"
    d.save(f)
    testo, avvisi = _testo(f)
    assert testo.split("\n") == ["Prima.", "Paragrafo scelto", "Dopo."], testo
    assert not avvisi, avvisi


def test_g18_02_fino_al_compito_approvato(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Sul commit 2db1e16 la data del secondo ramo risultava «trovata» e il compito approvato aveva natura
    «documento»."""
    f = _word_alternative(tmp_path, "corpo", DUE, "alt.docx")
    q, c = _approva(archivio, percorso_tutor["id"], f, "Consegna il 2 dicembre 2026")
    assert q["verifica_citazione"] == "non_trovata"
    assert c["natura_scadenza"] == "utente"
