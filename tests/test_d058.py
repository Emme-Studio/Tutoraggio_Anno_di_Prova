"""D-058 (decisione del committente, 01/12/2026, opzione 2 «verdetto solo in negativo»): il programma non dichiara mai
che una citazione dell'assistente è nel documento. Se il brano compare nel testo letto, lo presenta come riferimento
da controllare sull'originale; se non compare, avvisa.

Eseguiti sul commit 01ea051 (codice di 3104cae, rev30) prima della modifica: lì fallivano per la ragione descritta nel
commento, salvo quelli dichiarati protettivi."""

from tutorprova import config, documenti
from tutorprova.ai import proposte

RIFERIMENTO = "[riferimento indicato dall'assistente, da controllare sull'originale]"  # proposte.MARCATORE_RIFERIMENTO


def _ponte():
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte", "ai_privacy_ok": {"ponte": True}})


def _proposta(archivio, pid, d, testo, pagina=1):
    return proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito",
                         {"fase": "avvio", "titolo": "Bilancio", "proprietario": "neoassunto", "scadenza": "2026-10-31"},
                         {"documento_id": d["id"], "pagina": pagina, "testo": testo})


def test_d058_citazione_presente_e_solo_un_riferimento(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Sul commit 01ea051 una citazione presente nel testo letto dava una fonte senza alcuna avvertenza (cioè
    presentata come verificata). Ora porta l'avvertenza del riferimento da controllare sull'originale."""
    _ponte()
    f = tmp_path / "circolare.txt"
    f.write_text("Il bilancio va consegnato entro il 31 ottobre 2026.", encoding="utf-8")
    d = documenti.carica_documento(archivio, "tutor", percorso_tutor["id"], "ptof", f)
    q = _proposta(archivio, percorso_tutor["id"], d, "va consegnato entro il 31 ottobre 2026")
    c = proposte.approva(archivio, "tutor", q["id"], {})["creato"]
    assert "«va consegnato entro il 31 ottobre 2026»" in c["fonte"]
    assert c["fonte"].endswith(RIFERIMENTO), c["fonte"]
    assert proposte.MARCATORE_NON_VERIFICATA not in c["fonte"]


def test_d058_marcatore_unico():
    """Il testo della prova è quello del programma."""
    assert proposte.MARCATORE_RIFERIMENTO == RIFERIMENTO


def test_d058_citazione_assente_avvisa(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Protettivo: una citazione che non compare nel testo letto porta l'avviso, come prima."""
    _ponte()
    f = tmp_path / "circolare.txt"
    f.write_text("Il bilancio va consegnato entro il 31 ottobre 2026.", encoding="utf-8")
    d = documenti.carica_documento(archivio, "tutor", percorso_tutor["id"], "ptof", f)
    q = _proposta(archivio, percorso_tutor["id"], d, "frase che nel documento non c'è affatto")
    c = proposte.approva(archivio, "tutor", q["id"], {})["creato"]
    assert c["fonte"].endswith(proposte.MARCATORE_NON_VERIFICATA)
    assert RIFERIMENTO not in c["fonte"]
