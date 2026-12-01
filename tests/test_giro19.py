"""Regressioni dell'audit giro 19: la formattazione che cambia il valore o la visibilità del testo (apice, pedice,
posizione alzata o abbassata, barrato, nascosto), diretta o ereditata dagli stili, non si appiattisce in testo
ordinario: il testo resta fra due segnaposto (o, se nascosto, è sostituito da un segnaposto); e le cancellazioni
dichiarate come proprietà di una riga o di una cella di tabella seguono la stessa regola unica delle esclusioni.

Ogni test è stato eseguito sul commit c2c3e27 (codice di f5a6630) prima della correzione e lì falliva per la ragione
descritta nel suo commento, salvo quelli dichiarati protettivi (vedi LAVORI/AUDIT/giro19/RIMEDIAZIONE.md)."""

import docx
import pytest
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

from tutorprova import config, documenti
from tutorprova.ai import proposte

S = "\ufffc"


def _testo(f):
    testi, pagine, avvisi = documenti.estrai_testo(f)
    assert pagine is None
    return (testi[0] if testi else ""), avvisi


def _approva(archivio, pid, f, citazione, scadenza):
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte", "ai_privacy_ok": {"ponte": True}})
    d = documenti.carica_documento(archivio, "tutor", pid, "ptof", f)
    q = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito",
                      {"fase": "avvio", "titolo": "Bilancio", "proprietario": "neoassunto", "scadenza": scadenza},
                      {"documento_id": d["id"], "pagina": 1, "testo": citazione})
    c = proposte.approva(archivio, "tutor", q["id"], {"conferma_data_documentale": True})["creato"]
    return q, c


# ---------------------------------------------------------------- G19-01

def _proprieta(run, tag, valore=None):
    rpr = run._r.get_or_add_rPr()
    el = OxmlElement(tag)
    if valore is not None:
        el.set(qn("w:val"), valore)
    rpr.append(el)


def _word_formato(tmp_path, formato):
    d = docx.Document()
    p = d.add_paragraph("Consegna il 2")
    r = p.add_run("0")
    if formato == "apice":
        r.font.superscript = True
    elif formato == "pedice":
        r.font.subscript = True
    elif formato == "nascosto":
        r.font.hidden = True
    elif formato == "alzato":
        _proprieta(r, "w:position", "6")
    elif formato == "barrato":
        r.font.strike = True
    elif formato == "doppio_barrato":
        r.font.double_strike = True
    elif formato == "stile_carattere":
        st = d.styles.add_style("Apice di prova", WD_STYLE_TYPE.CHARACTER)
        st.font.superscript = True
        r.style = st
    elif formato == "stile_ereditato":
        base = d.styles.add_style("Base nascosta", WD_STYLE_TYPE.CHARACTER)
        base.font.hidden = True
        derivato = d.styles.add_style("Derivato", WD_STYLE_TYPE.CHARACTER)
        derivato.base_style = base
        r.style = derivato
    else:
        raise AssertionError(formato)
    p.add_run(" dicembre 2026")
    f = tmp_path / f"formato_{formato}.docx"
    d.save(f)
    return f


VISIBILI = ["apice", "pedice", "alzato", "barrato", "doppio_barrato", "stile_carattere"]
NASCOSTI = ["nascosto", "stile_ereditato"]


@pytest.mark.parametrize("formato", VISIBILI)
def test_g19_01_formato_che_cambia_il_valore(tmp_path, formato):
    """Sul commit c2c3e27 w:rPr era ignorato per intero: «2⁰», «2₀», un «0» alzato o barrato (anche per uno stile
    di carattere) diventavano «20»: «Consegna il 20 dicembre 2026», un'altra data valida."""
    testo, _ = _testo(_word_formato(tmp_path, formato))
    assert "Consegna il 20 dicembre 2026" not in testo, testo
    # G20-01: la rappresentazione è diventata «inizio segmento alterato … fine» (prima due segnaposto)
    assert "Consegna il 2\ufff90\ufffb dicembre 2026" in testo, testo


@pytest.mark.parametrize("formato", NASCOSTI)
def test_g19_01_testo_nascosto(tmp_path, formato):
    """Sul commit c2c3e27 un «0» nascosto (direttamente o per uno stile ereditato) diventava visibile: «20». Ora è
    sostituito da un segnaposto, senza togliere il testo al documento (nessun controllo di completezza fallito)."""
    testo, avvisi = _testo(_word_formato(tmp_path, formato))
    assert "Consegna il 20 dicembre 2026" not in testo and "Consegna il 2 dicembre 2026" not in testo, testo
    assert f"Consegna il 2{S} dicembre 2026" in testo, (testo, avvisi)


def test_g19_01_paragrafo_nascosto_per_stile(tmp_path):
    """Stessa forma trovata dall'autore (§4.2): uno stile di paragrafo nascosto nasconde tutte le sue frasi."""
    d = docx.Document()
    st = d.styles.add_style("Paragrafo nascosto", WD_STYLE_TYPE.PARAGRAPH)
    st.font.hidden = True
    d.add_paragraph("Consegna il 2 dicembre 2026", style=st)
    d.add_paragraph("Testo visibile.")
    f = tmp_path / "par_nascosto.docx"
    d.save(f)
    testo, _ = _testo(f)
    assert "2 dicembre 2026" not in testo and "Testo visibile." in testo, testo


def test_g19_01_stile_di_paragrafo_predefinito_con_nome_diverso(tmp_path):
    """Lo stile di paragrafo predefinito si riconosce dall'attributo w:default, non dal nome «Normal» (nei Word
    italiani può essere «Normale»): un predefinito che nasconde il testo vale anche così."""
    d = docx.Document()
    normal = d.styles["Normal"]._element
    normal.set(qn("w:styleId"), "Normale")
    d.styles["Normal"].font.hidden = True
    d.add_paragraph("Consegna il 2 dicembre 2026")
    f = tmp_path / "normale.docx"
    d.save(f)
    for p in docx.Document(str(f)).element.body.iter(qn("w:pStyle")):
        assert False, "il paragrafo non deve avere uno stile esplicito"
    testo, _ = _testo(f)
    assert "2 dicembre 2026" not in testo, testo


def test_g19_01_formati_ordinari_non_separano(tmp_path):
    """Protettivo: grassetto, corsivo, sottolineato, colore, corpo e una linea di base esplicita che annulla l'apice
    di uno stile non cambiano il valore: la frase resta intera, senza segnaposto."""
    d = docx.Document()
    st = d.styles.add_style("Apice annullato", WD_STYLE_TYPE.CHARACTER)
    st.font.superscript = True
    p = d.add_paragraph("Consegna il ")
    a = p.add_run("2")
    a.bold = True
    a.italic = True
    b = p.add_run("1")
    b.underline = True
    b.font.size = docx.shared.Pt(14)
    b.font.color.rgb = docx.shared.RGBColor(0xC0, 0x00, 0x00)
    c = p.add_run(" dicembre")
    c.style = st
    _proprieta(c, "w:vertAlign", "baseline")
    p.add_run(" 2026")
    f = tmp_path / "ordinari.docx"
    d.save(f)
    testo, avvisi = _testo(f)
    assert "Consegna il 21 dicembre 2026" in testo and S not in testo, testo
    assert not avvisi, avvisi


def test_g19_01_fino_al_compito_approvato(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Sul commit c2c3e27 «Consegna il 2⁰ dicembre 2026» (apice di Word) faceva approvare il 20/12/2026 come
    «documento»."""
    q, c = _approva(archivio, percorso_tutor["id"], _word_formato(tmp_path, "apice"),
                    "Consegna il 20 dicembre 2026", "2026-12-20")
    assert q["verifica_citazione"] == "non_trovata"
    assert c["natura_scadenza"] == "utente"


# ---------------------------------------------------------------- G19-02

def _revisione(tag):
    el = OxmlElement(tag)
    el.set(qn("w:id"), "1")
    el.set(qn("w:author"), "Autore")
    return el


def _word_tabella(tmp_path, marcatura):
    d = docx.Document()
    t = d.add_table(rows=2, cols=1)
    t.cell(0, 0).text = "Consegna il 2 dicembre 2026"
    t.cell(1, 0).text = "Consegna il 3 dicembre 2026"
    if marcatura == "riga_cancellata":
        t.rows[0]._tr.get_or_add_trPr().append(_revisione("w:del"))
    elif marcatura == "cella_cancellata":
        t.cell(0, 0)._tc.get_or_add_tcPr().append(_revisione("w:cellDel"))
    elif marcatura == "riga_inserita":
        t.rows[0]._tr.get_or_add_trPr().append(_revisione("w:ins"))
    f = tmp_path / f"tabella_{marcatura}.docx"
    d.save(f)
    return f


@pytest.mark.parametrize("marcatura", ["riga_cancellata", "cella_cancellata"])
def test_g19_02_cancellazione_di_riga_o_cella(tmp_path, marcatura):
    """Sul commit c2c3e27 la cancellazione dichiarata nelle proprietà della riga (w:trPr/w:del) o della cella
    (w:tcPr/w:cellDel) non era un antenato del testo: _escluso non la vedeva e la riga cancellata restava corrente."""
    testo, avvisi = _testo(_word_tabella(tmp_path, marcatura))
    assert "2 dicembre 2026" not in testo and "Consegna il 3 dicembre 2026" in testo, (testo, avvisi)


def test_g19_02_riga_inserita_resta(tmp_path):
    """Protettivo: una riga inserita con le revisioni è testo corrente."""
    testo, avvisi = _testo(_word_tabella(tmp_path, "riga_inserita"))
    assert "Consegna il 2 dicembre 2026" in testo and "Consegna il 3 dicembre 2026" in testo, testo
    assert not avvisi, avvisi


def test_g19_02_fino_al_compito_approvato(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Sul commit c2c3e27 la citazione presa dalla riga cancellata risultava «trovata» e il compito approvato aveva
    natura «documento»."""
    q, c = _approva(archivio, percorso_tutor["id"], _word_tabella(tmp_path, "riga_cancellata"),
                    "Consegna il 2 dicembre 2026", "2026-12-02")
    assert q["verifica_citazione"] == "non_trovata"
    assert c["natura_scadenza"] == "utente"
