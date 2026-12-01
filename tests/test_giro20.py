"""Regressioni dell'audit giro 20: un segmento di testo con formattazione che ne cambia il valore (apice, pedice,
posizione, barrato) è delimitato da due segni distinti (inizio U+FFF9, fine U+FFFB) e la verifica delle citazioni lo
tratta come NON citabile per intero (non basta che una citazione non ne attraversi i confini); risposte dei servizi
di forma inattesa rifiutate anche quando contengono qualche blocco valido.

Ogni test è stato eseguito sul commit 223b627 (codice di f650bf1) prima della correzione e lì falliva per la ragione
descritta nel suo commento, salvo quelli dichiarati protettivi (vedi LAVORI/AUDIT/giro20/RIMEDIAZIONE.md)."""

import docx
import pytest
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

from tutorprova import config, documenti
from tutorprova.ai import proposte, servizi
from tutorprova.dominio import ErroreDominio

INIZIO, FINE, S = "\ufff9", "\ufffb", "\ufffc"


def _testo(f):
    testi, pagine, avvisi = documenti.estrai_testo(f)
    assert pagine is None
    return (testi[0] if testi else ""), avvisi


def _word_frase_formattata(tmp_path, formato):
    d = docx.Document()
    d.add_paragraph("Testo ordinario della circolare.")
    r = d.add_paragraph().add_run(" Entro il 20 dicembre 2026 ")
    if formato == "barrato":
        r.font.strike = True
    elif formato == "doppio_barrato":
        r.font.double_strike = True
    elif formato == "apice":
        r.font.superscript = True
    elif formato == "pedice":
        r.font.subscript = True
    elif formato == "alzato":
        pos = OxmlElement("w:position")
        pos.set(qn("w:val"), "-6")
        r._r.get_or_add_rPr().append(pos)
    elif formato == "stile":
        st = d.styles.add_style("Barrato di prova", WD_STYLE_TYPE.CHARACTER)
        st.font.strike = True
        r.style = st
    f = tmp_path / f"frase_{formato}.docx"
    d.save(f)
    return f


FORMATI = ["barrato", "doppio_barrato", "apice", "pedice", "alzato", "stile"]


@pytest.mark.parametrize("formato", FORMATI)
def test_g20_01_segmento_formattato_non_citabile(tmp_path, formato):
    """Sul commit 223b627 il testo alterato stava fra due segnaposto, ma con gli spazi dentro i delimitatori
    («￼ Entro il 20 dicembre 2026 ￼») la citazione intera, o un suo pezzo, risultava «trovata»."""
    testo, _ = _testo(_word_frase_formattata(tmp_path, formato))
    assert "Entro il 20 dicembre 2026" in testo  # il testo resta leggibile per l'assistente
    for citato in ("Entro il 20 dicembre 2026", "il 20 dicembre 2026", "Entro il 20 dicembre"):
        assert not proposte._contiene(testo, citato), citato
    assert proposte._contiene(testo, "Testo ordinario della circolare.")


def test_g20_01_fino_al_compito_approvato(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Sul commit 223b627 la scadenza barrata «Entro il 20 dicembre 2026» risultava «trovata» e, approvata, il
    compito aveva natura «documento»."""
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte", "ai_privacy_ok": {"ponte": True}})
    pid = percorso_tutor["id"]
    d = documenti.carica_documento(archivio, "tutor", pid, "ptof", _word_frase_formattata(tmp_path, "barrato"))
    q = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito",
                      {"fase": "avvio", "titolo": "Bilancio", "proprietario": "neoassunto", "scadenza": "2026-12-20"},
                      {"documento_id": d["id"], "pagina": 1, "testo": "Entro il 20 dicembre 2026"})
    assert q["verifica_citazione"] == "non_trovata"
    c = proposte.approva(archivio, "tutor", q["id"], {"conferma_data_documentale": True})["creato"]
    assert c["natura_scadenza"] == "utente"


@pytest.mark.parametrize("pagina,citato", [
    (f"Prima {INIZIO} Entro il 20 dicembre 2026 {FINE} dopo il testo", "Entro il 20 dicembre 2026"),
    (f"Prima {INIZIO}Entro il 20 dicembre 2026 senza chiusura", "il 20 dicembre 2026 senza"),
    (f"Prima {INIZIO}a{FINE} e {INIZIO} Entro il 20 dicembre 2026 {FINE}", "Entro il 20 dicembre 2026"),
])
def test_g20_01_regola_dei_segmenti(pagina, citato):
    """La regola, sul testo: ogni segmento fra un segno di inizio e il primo segno di fine (o la fine del testo, se il
    segno di fine manca) non è citabile. Sul commit 223b627 i segni non esistevano: tutti «trovati»."""
    assert not proposte._contiene(pagina, citato)


@pytest.mark.parametrize("marcatore", [INIZIO, FINE, S])
def test_g20_01_citazione_con_un_segno_non_verificata(marcatore):
    """Una citazione che riporta uno dei segni (copiata così dall'assistente) non è verificata."""
    pagina = f"Consegna il 2{marcatore} dicembre 2026 in segreteria"
    assert not proposte._contiene(pagina, f"Consegna il 2{marcatore} dicembre 2026")


def test_g20_01_testo_fuori_dai_segmenti_resta_citabile():
    """Protettivo: il testo fuori dai segmenti alterati resta citabile, anche sulla stessa riga."""
    pagina = f"La consegna è entro il 31 ottobre 2026 {INIZIO}(vecchia data: 15 ottobre){FINE} in segreteria"
    assert proposte._contiene(pagina, "La consegna è entro il 31 ottobre 2026")
    assert proposte._contiene(pagina, "in segreteria")


# ---------------------------------------------------------------- G20-02

@pytest.mark.parametrize("servizio,elementi,includi", [
    ("anthropic", [{"type": "text", "text": "{}"}, None], lambda b: b.get("type") == "text"),
    ("anthropic", [{"type": "text", "text": "{}"}, {"type": "text"}], lambda b: b.get("type") == "text"),
    ("gemini", [{"text": "{}"}, 42], lambda p: not p.get("thought")),
    ("gemini", [{"text": "{}"}, {}], lambda p: not p.get("thought")),
])
def test_g20_02_blocchi_malformati_rifiutati(servizio, elementi, includi):
    """Sul commit 223b627 _unisci_testi saltava in silenzio gli elementi che non sono oggetti e prendeva come testo
    vuoto un blocco scelto senza «text»: «{}» accettato da una risposta di forma inattesa."""
    with pytest.raises(ErroreDominio) as e:
        servizi._unisci_testi(servizio, elementi, includi)
    assert e.value.codice == 502


def test_g20_02_blocchi_non_scelti_ignorati():
    """Protettivo: un blocco ben formato ma non di testo (per esempio il ragionamento) si ignora."""
    elementi = [{"type": "thinking", "thinking": "..."}, {"type": "text", "text": "{\"proposte\": []}"}]
    assert servizi._unisci_testi("anthropic", elementi, lambda b: b.get("type") == "text") == "{\"proposte\": []}"
