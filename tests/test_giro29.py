"""Regressioni dell'audit giro 29 (parte del dominio dell'assistente; G29-01, -02, -03, -05, -06 sono in
tests/test_ui.py; il caso del coordinatore di G29-04 è in tests/test_ai.py).

- G29-04: il pianificatore scarta le indicazioni su compiti inesistenti e ora lo dice.

Eseguito sul commit congelato del giro 29 prima della correzione: lì falliva per la ragione descritta."""

import json

from tutorprova import config
from tutorprova.ai import ponte


def test_g29_04_ponte_dice_quante_indicazioni_del_piano_ha_scartato(archivio, percorso_tutor):
    """Sul commit congelato una risposta valida con un compito inventato produceva {'proposte': []} senza alcun
    avviso: l'utente leggeva «0 proposte importate» e non sapeva perché."""
    pid = percorso_tutor["id"]
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte"})
    risposta = {"piano": [{"compito_id": "inventato", "nota": "da fare"}], "punti_aperti": []}
    r = ponte.importa(archivio, "tutor", pid, "pianificatore", json.dumps(risposta))
    assert r["proposte"] == []
    assert r.get("avvisi") == ["Scartata 1 indicazione del piano su 1: si riferiva a un compito che non esiste in "
                               "questo percorso."], r
