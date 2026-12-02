"""Regressioni dell'audit giro 40.

- G40-01: la preparazione del ponte non rilegge un documento che nel frattempo può essere stato eliminato.
- G40-02: il titolo del compito N15 dice il limite di 6 ore come il DM e la sezione Ore («di norma non oltre»).
- G40-03 è in tests/test_modello.py (formati del controllo delle date annuali).

Eseguito sul commit congelato del giro 40 prima della correzione: lì falliva per la ragione descritta."""

from tutorprova import config, documenti
from tutorprova import modello_nazionale as mn
from tutorprova.ai import ponte, subagenti


def test_g40_01_preparazione_con_documento_eliminato_durante_la_lettura(archivio, percorso_tutor, tmp_path, monkeypatch):
    """Sul commit congelato, se il documento veniva eliminato dopo la lettura del testo e prima della dichiarazione
    di copertura, `prepara` cadeva con «TypeError: 'NoneType' object is not subscriptable». Ora il messaggio usa la
    dichiarazione costruita con lo stesso testo già letto."""
    pid = percorso_tutor["id"]
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte"})
    f = tmp_path / "circolare.txt"
    f.write_text("La riunione di avvio si tiene entro il mese di ottobre.", encoding="utf-8")
    doc = documenti.carica_documento(archivio, "tutor", pid, "circolare_altro", f)
    originale = subagenti.blocco_documenti

    def leggi_poi_elimina(*args, **kwargs):
        risultato = originale(*args, **kwargs)
        documenti.elimina_documento(archivio, "tutor", doc["id"])   # un'altra operazione, fra lettura e uso
        return risultato

    monkeypatch.setattr(subagenti, "blocco_documenti", leggi_poi_elimina)
    r = ponte.prepara(archivio, pid, "estrattore_scadenze", "", [doc["id"]])
    assert "La riunione di avvio" in r["messaggio"]
    assert r["copertura"][0]["dichiarazione"] in r["messaggio"]


def test_g40_02_titolo_n15_dice_il_limite_come_il_dm():
    n15 = next(c for c in mn.COMPITI if c["codice_modello"] == "N15")
    assert "di norma non oltre 6 ore complessive" in n15["titolo"], n15["titolo"]
    assert mn.ORE_NAZIONALI["incontri"]["tipo_soglia"] == "massimo"
