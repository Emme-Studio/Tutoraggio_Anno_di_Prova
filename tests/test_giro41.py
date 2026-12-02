"""Regressioni dell'audit giro 41.

- G41-01: alle soglie delle ore concorrono solo le attività dell'anno scolastico del percorso; le altre sono contate
  a parte e segnalate (interfaccia ed Excel; l'interfaccia è in tests/test_ui.py).
- G41-02: ciò che l'estrattore riferisce di non aver trovato arriva all'utente (ponte qui; richiesta diretta in
  tests/test_ai.py).

Eseguito sul commit congelato del giro 41 prima della correzione: lì falliva per la ragione descritta."""

import json

import pytest

from conftest import attivita_ricevuta
from tutorprova import config, dominio, esporta
from tutorprova.ai import ponte


@pytest.mark.parametrize("data_att, conta", [("2026-08-31", False), ("2026-09-01", True), ("2027-08-31", True),
                                             ("2027-09-01", False), ("2025-11-01", False)])
def test_g41_01_ore_solo_dell_anno_scolastico(archivio, percorso_neo, data_att, conta):
    """Sul commit congelato 12 ore di laboratorio del 1° novembre 2025 facevano «soglia raggiunta» nel percorso
    2026/27. Ora valgono solo le date dal 1° settembre 2026 al 31 agosto 2027; le altre si contano a parte."""
    pid = percorso_neo["id"]
    assert percorso_neo["anno_scolastico"] == "2026/27"
    if conta:
        dominio.aggiungi_attivita(archivio, "neoassunto", pid, "laboratori", data_att, 12)
    else:  # v27 (D-078): fuori dall'anno non si inserisce più; può arrivare dallo scambio o dal ripristino
        attivita_ricevuta(archivio, pid, "laboratori", data_att, 12)
    c = dominio.contatore_ore(archivio, pid)
    lab = next(x for x in c["categorie"] if x["categoria"] == "laboratori")
    assert lab["ore"] == (12 if conta else 0), c
    assert lab["sotto_soglia"] is (not conta)
    assert c["attivita_fuori_anno"] == (0 if conta else 1)
    assert (c["avviso_fuori_anno"] is None) is conta
    if not conta:
        assert "fuori dall'anno scolastico 2026/27" in c["avviso_fuori_anno"] and "12 ore" in c["avviso_fuori_anno"]


def test_g41_01_avvertenza_anche_nel_foglio_excel(archivio, percorso_neo, tmp_path):
    from openpyxl import load_workbook
    pid = percorso_neo["id"]
    attivita_ricevuta(archivio, pid, "laboratori", "2025-11-01", 12)
    f = tmp_path / "s.xlsx"
    esporta.scadenzario_xlsx(archivio, "neoassunto", pid, f)
    righe = [[c.value for c in r] for r in load_workbook(f)["Ore"].iter_rows()]
    lab = next(r for r in righe if r[0] == "laboratori")
    assert lab[1] == 0, righe
    attenzione = [r for r in righe if r[0] == "ATTENZIONE"]
    assert attenzione, "manca l'avvertenza ATTENZIONE nel foglio Ore"
    assert "non concorrono alle soglie" in attenzione[0][3], righe


def test_g41_02_ponte_riferisce_cio_che_l_estrattore_non_ha_trovato(archivio, percorso_tutor):
    """Sul commit congelato l'importazione restituiva {'proposte': [], 'avvisi': []}: il «non trovato» spariva."""
    pid = percorso_tutor["id"]
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte"})
    risposta = {"compiti": [], "non_trovato": ["Scadenza della relazione finale non riscontrata nelle pagine fornite"],
                "pagine_lette": [1]}
    r = ponte.importa(archivio, "tutor", pid, "estrattore_scadenze", json.dumps(risposta))
    assert r["proposte"] == []
    assert r["avvisi"] == ["L'assistente riferisce di non aver trovato (da controllare sul documento): Scadenza della "
                           "relazione finale non riscontrata nelle pagine fornite"], r

