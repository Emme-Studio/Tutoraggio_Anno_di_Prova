"""Regressioni dell'audit giro 16: testo dei Word letto per intero dentro ogni paragrafo (con esclusioni dichiarate,
non con un elenco di contenitori ammessi) e, se resta testo in una struttura non riconosciuta, nessun testo invece di
un testo con buchi; confini numerici con connettori di qualunque lunghezza.

Ogni test è stato eseguito sul commit 2ace224 (codice di dca7818) prima della correzione e lì falliva per la ragione
descritta nel suo commento, salvo quelli dichiarati protettivi (vedi LAVORI/AUDIT/giro16/RIMEDIAZIONE.md)."""

from itertools import product

import docx
import pytest
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

from tutorprova import config, documenti
from tutorprova.ai import proposte

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def _run(testo):
    r = OxmlElement("w:r")
    t = OxmlElement("w:t")
    t.text = testo
    t.set(qn("xml:space"), "preserve")
    r.append(t)
    return r


def _contenitore(tag, testo):
    """Un contenitore inline (dentro il paragrafo) con un run di testo."""
    if tag == "w:sdt":
        el, dentro = OxmlElement("w:sdt"), OxmlElement("w:sdtContent")
        el.append(dentro)
    elif tag == "w:fldSimple":
        el = dentro = OxmlElement("w:fldSimple")
        el.set(qn("w:instr"), " DATE ")
    elif tag in ("w:ins", "w:moveTo"):
        el = dentro = OxmlElement(tag)
        el.set(qn("w:id"), "1")
        el.set(qn("w:author"), "A")
    elif tag == "w:customXml":
        el = dentro = OxmlElement("w:customXml")
        el.set(qn("w:element"), "data")
    else:
        el = dentro = OxmlElement(tag)
    dentro.append(_run(testo))
    return el


def _word_con(tmp_path, tag, nome="circolare.docx"):
    d = docx.Document()
    p = d.add_paragraph()
    p.add_run("Consegna il 2")
    p._p.append(_contenitore(tag, "1"))
    p.add_run(" dicembre 2026")
    f = tmp_path / nome
    d.save(f)
    return f


INLINE = ["w:sdt", "w:smartTag", "w:customXml", "w:fldSimple", "w:ins", "w:moveTo", "w:hyperlink", "w:dir", "w:bdo"]


@pytest.mark.parametrize("tag", INLINE)
def test_g16_01_contenitori_inline_letti(tmp_path, tag):
    """Sul commit 2ace224 il testo di un paragrafo era Paragraph.text: un controllo di contenuto inline (e così
    smartTag, customXml, campo semplice, testo inserito con revisioni…) era omesso senza avviso, e «2[1] dicembre»
    diventava «2 dicembre», un'altra data valida."""
    testi, pagine, avvisi = documenti.estrai_testo(_word_con(tmp_path, tag))
    assert pagine is None
    assert testi and "Consegna il 21 dicembre 2026" in testi[0], (testi, avvisi)


def test_g16_01_struttura_non_riconosciuta_nessun_testo(tmp_path):
    """Se resta testo in un contenitore di blocco che il programma non riconosce, non si conserva un testo con buchi
    (che creerebbe adiacenze false): nessun testo, con un avviso. Sul commit 2ace224 il blocco era omesso in silenzio
    e le righe vicine restavano, unite nella verifica delle citazioni."""
    d = docx.Document()
    d.add_paragraph("Consegna il 2")
    ignoto = d.element.body.makeelement("{urn:esempio}contenitore", {})
    p = OxmlElement("w:p")
    p.append(_run("1"))
    ignoto.append(p)
    d.element.body.insert(1, ignoto)
    d.add_paragraph("dicembre 2026")
    f = tmp_path / "strano.docx"
    d.save(f)
    testi, _, avvisi = documenti.estrai_testo(f)
    assert not testi or not testi[0].strip()
    assert any("non riconosciut" in a for a in avvisi), avvisi


def test_g16_01_esclusioni_dichiarate(tmp_path):
    """Protettivo: testo cancellato con le revisioni, istruzioni dei campi, definizioni delle tabulazioni e la copia
    di riserva delle caselle di testo non entrano nel testo; la casella di testo si legge una volta sola."""
    d = docx.Document()
    p = d.add_paragraph()
    p.add_run("Consegna il 21")
    cancellato = OxmlElement("w:del")
    cancellato.set(qn("w:id"), "2")
    cancellato.set(qn("w:author"), "A")
    r = OxmlElement("w:r")
    dt = OxmlElement("w:delText")
    dt.text = "9"
    r.append(dt)
    cancellato.append(r)
    p._p.append(cancellato)
    cancellato2 = OxmlElement("w:del")  # alcuni programmi scrivono w:t anche nel testo cancellato
    cancellato2.set(qn("w:id"), "3")
    cancellato2.set(qn("w:author"), "A")
    cancellato2.append(_run("7"))
    p._p.append(cancellato2)
    r2 = OxmlElement("w:r")
    istr = OxmlElement("w:instrText")
    istr.text = " PAGE "
    r2.append(istr)
    p._p.append(r2)
    p.add_run(" dicembre 2026")
    f = tmp_path / "revisioni.docx"
    d.save(f)
    testi, _, avvisi = documenti.estrai_testo(f)
    assert "Consegna il 21 dicembre 2026" in testi[0] and "9" not in testi[0] and "7" not in testi[0] and "PAGE" not in testi[0], testi
    assert not any("non riconosciut" in a for a in avvisi)


def test_g16_01_fino_al_compito_approvato(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Sul commit 2ace224, con il Word «Consegna il 2[1] dicembre 2026» (controllo inline), la citazione
    «Consegna il 2 dicembre 2026» risultava «trovata» e il compito approvato aveva natura «documento»."""
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte", "ai_privacy_ok": {"ponte": True}})
    pid = percorso_tutor["id"]
    d = documenti.carica_documento(archivio, "tutor", pid, "ptof", _word_con(tmp_path, "w:sdt"))
    q = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito",
                      {"fase": "avvio", "titolo": "Bilancio", "proprietario": "neoassunto", "scadenza": "2026-12-02"},
                      {"documento_id": d["id"], "pagina": 1, "testo": "Consegna il 2 dicembre 2026"})
    assert q["verifica_citazione"] == "non_trovata"
    c = proposte.approva(archivio, "tutor", q["id"], {"conferma_data_documentale": True})["creato"]
    assert c["natura_scadenza"] == "utente" and c["fonte"].endswith(proposte.MARCATORE_NON_VERIFICATA)


# ---------------------------------------------------------------- G16-02

def _sequenze():
    simboli = ["-", "/", "⁄", "+", "~", "–"]
    for a, b in product(simboli, repeat=2):
        for sx, mezzo, dx in [("", "", ""), (" ", "", " "), (" ", " ", " "), ("", " ", "")]:
            yield sx + a + mezzo + b + dx
    for misto in [".-", "-.", ", -", "- ,", " .- ", "...", "..", "…", " -- ", " - - ", " / / ", " / - ", "---"]:
        yield misto


@pytest.mark.parametrize("legame", list(_sequenze()))
def test_g16_02_connettori_composti(legame):
    """Sul commit 2ace224 _numero_legato toglieva un solo carattere: «1 -- 2 dicembre», «1 / / 2», «1.-2»… lasciavano
    «2 dicembre 2026» unità intera, e la data «nella citazione»."""
    prima = f"Scadenza 1{legame}2 dicembre 2026"
    dopo = f"Consegna entro il 2 dicembre 2026{legame}2027 in segreteria"
    assert not proposte._contiene(prima, "2 dicembre 2026")
    assert not proposte.data_nella_citazione("2026-12-02", prima)
    assert not proposte._contiene(dopo, "entro il 2 dicembre 2026")
    assert not proposte.data_nella_citazione("2026-12-02", dopo)


@pytest.mark.parametrize("originale,citato", [
    ("Punto 1. 2 dicembre 2026: consegna", "2 dicembre 2026: consegna"),
    ("Consegna — 2 dicembre 2026", "2 dicembre 2026"),
    ("«2 dicembre 2026»", "2 dicembre 2026"),
    ("- 2 dicembre 2026: consegna", "2 dicembre 2026: consegna"),
    ("Nota (1) 2 dicembre 2026: consegna", "2 dicembre 2026: consegna"),
    ("entro il 31 ottobre 2026, 2027 escluso", "entro il 31 ottobre 2026"),
    ("Consegna! 2 dicembre 2026", "2 dicembre 2026"),
    ("Riunione del 3 - - - aula 2 dicembre 2026", "aula 2 dicembre 2026"),
])
def test_g16_02_date_autonome_restano_trovate(originale, citato):
    """Protettivo: senza un'altra cifra legata dalla sequenza (o con parentesi, virgolette, punteggiatura di frase
    seguita da spazio) la data resta un'unità intera."""
    assert proposte._contiene(originale, citato)


def test_g16_02_fino_al_compito_approvato(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Sul commit 2ace224 il documento «1 -- 2 dicembre 2026» faceva approvare «2 dicembre 2026» come «documento»."""
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte", "ai_privacy_ok": {"ponte": True}})
    pid = percorso_tutor["id"]
    f = tmp_path / "circolare.txt"
    f.write_text("Scadenza del bilancio: 1 -- 2 dicembre 2026", encoding="utf-8")
    d = documenti.carica_documento(archivio, "tutor", pid, "ptof", f)
    q = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito",
                      {"fase": "avvio", "titolo": "Bilancio", "proprietario": "neoassunto", "scadenza": "2026-12-02"},
                      {"documento_id": d["id"], "pagina": 1, "testo": "2 dicembre 2026"})
    assert q["verifica_citazione"] == "non_trovata"
    c = proposte.approva(archivio, "tutor", q["id"], {"conferma_data_documentale": True})["creato"]
    assert c["natura_scadenza"] == "utente" and c["fonte"].endswith(proposte.MARCATORE_NON_VERIFICATA)
