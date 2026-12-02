"""Regressioni dell'audit giro 43 e delle decisioni del committente D-077/D-078 (contratto v27).

- G43-01: la documentazione di packaging non ripete la vecchia procedura di apertura su macOS.
- G43-02: una quantità positiva di ore sotto il centesimo resta positiva nel contatore e nell'Excel.
- G43-03: un intero scritto con migliaia di cifre si rifiuta come dato non valido, non con un errore imprevisto.
- D-078: una nuova attività con data fuori dall'anno scolastico del percorso si rifiuta, con il motivo.
- La forma dell'interfaccia di G43-02 è in tests/test_ui.py.

Eseguito sul commit congelato del giro 43 prima della correzione: lì falliva per la ragione descritta."""

from pathlib import Path

import pytest

from tutorprova import dominio, esporta
from tutorprova.db import Archivio
from tutorprova.dominio import ErroreDominio
from tutorprova.server import create_app

RADICE = Path(__file__).resolve().parents[1]
H = {"X-TutorProva": "1"}


def test_g43_01_packaging_senza_la_procedura_mac_superata():
    testo = (RADICE / "packaging" / "README_BUILD.md").read_text(encoding="utf-8")
    assert "xattr" not in testo
    assert "scegliere **Apri**" not in testo
    assert "GUIDA_UTENTE.md" in testo and "Apri comunque" in testo


def test_g43_02_ore_minime_restano_positive(archivio, percorso_neo, tmp_path):
    """Sul commit congelato 0,001 ore di laboratorio davano «0» nel contatore, nel totale e nell'Excel."""
    from openpyxl import load_workbook
    pid = percorso_neo["id"]
    dominio.aggiungi_attivita(archivio, "neoassunto", pid, "laboratori", "2026-10-01", 0.001)
    c = dominio.contatore_ore(archivio, pid)
    lab = next(x for x in c["categorie"] if x["categoria"] == "laboratori")
    assert lab["ore"] > 0 and c["totale"] > 0, c
    assert lab["sotto_soglia"] and c["sotto_soglia"]
    f = tmp_path / "s.xlsx"
    esporta.scadenzario_xlsx(archivio, "neoassunto", pid, f)
    righe = [[x.value for x in r] for r in load_workbook(f)["Ore"].iter_rows()]
    assert next(r for r in righe if r[0] == "laboratori")[1] > 0, righe


def test_g43_03_intero_di_migliaia_di_cifre_rifiutato():
    with pytest.raises(ErroreDominio):
        dominio._intero("9" * 5000, "Numero non valido")


def test_g43_03_anche_via_http(tmp_path, cartella_dati):
    """Il rifiuto arriva all'utente come errore di dato (400), non come «errore imprevisto» (500)."""
    a = Archivio(tmp_path / "a.sqlite3")
    c = create_app(a).test_client()
    c.post("/api/profilo", json={"ruolo": "neoassunto", "nome": "N"}, headers=H)
    pid = c.post("/api/percorsi", json={"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                        "data_presa_servizio": "2026-09-01", "nome_tutor": "T", "nome_neoassunto": "N"},
                 headers=H).get_json()["id"]
    r = c.put(f"/api/percorsi/{pid}/giorni/2026-10", json={"giorni_servizio": "9" * 5000, "giorni_didattici": 0},
              headers=H)
    assert r.status_code == 400, (r.status_code, r.get_json())
    a.chiudi()


@pytest.mark.parametrize("data_att", ["2026-08-31", "2027-09-01", "2025-11-01"])
def test_d078_nuova_attivita_fuori_anno_rifiutata(archivio, percorso_neo, data_att):
    pid = percorso_neo["id"]
    with pytest.raises(ErroreDominio, match="nell'anno scolastico 2026/27 del percorso"):
        dominio.aggiungi_attivita(archivio, "neoassunto", pid, "laboratori", data_att, 2)
    assert archivio.righe("SELECT * FROM attivita_oraria WHERE percorso_id = ?", (pid,)) == []
