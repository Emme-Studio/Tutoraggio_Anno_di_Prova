"""Regressioni dell'audit giro 44.

- G44-01: il foglio Ore dell'Excel porta le ore effettive: le categorie si sommano al totale e al registrato.
- G44-02: le ore mancanti si calcolano sul valore effettivo (la forma dell'interfaccia è in tests/test_ui.py).
- G44-03: il runner delle prove di discriminazione non esegue un .pyc preesistente al posto del sorgente perturbato.

Eseguito sul commit congelato del giro 44 prima della correzione: lì falliva per la ragione descritta."""

import importlib.util
import os
import py_compile
import sys
from pathlib import Path

from tutorprova import dominio, esporta

RADICE = Path(__file__).resolve().parents[1]


def test_g44_01_ore_excel_sommabili(archivio, percorso_neo, tmp_path):
    """Sul commit congelato 0,019 ore per categoria davano celle 0,02/0,01/0,01/0,01 (somma 0,05) e totale 0,07,
    contro 0,076 registrate."""
    from openpyxl import load_workbook
    pid = percorso_neo["id"]
    for ruolo, cat in (("neoassunto", "incontri"), ("neoassunto", "laboratori"), ("tutor", "peer_to_peer"),
                       ("neoassunto", "online")):
        dominio.aggiungi_attivita(archivio, ruolo, pid, cat, "2026-10-01", 0.019)
    f = tmp_path / "s.xlsx"
    esporta.scadenzario_xlsx(archivio, "neoassunto", pid, f)
    righe = [[x.value for x in r] for r in load_workbook(f)["Ore"].iter_rows()]
    categorie = [r[1] for r in righe if r[0] in ("incontri", "laboratori", "peer_to_peer", "online")]
    totale = next(r for r in righe if r[0] == "TOTALE")[1]
    assert abs(sum(categorie) - 0.076) < 1e-9 and abs(totale - 0.076) < 1e-9, (categorie, totale)


def test_g44_02_mancanti_sul_valore_effettivo(archivio, percorso_neo):
    """Sul commit congelato l'interfaccia sottraeva dalla soglia il valore già arrotondato: 11,99 → «meno di 0,01»,
    11,989 → «0,02». Ora il dominio dà le ore mancanti esatte: 0,01 e 0,011."""
    pid = percorso_neo["id"]
    dominio.aggiungi_attivita(archivio, "neoassunto", pid, "laboratori", "2026-10-01", 11.99)
    dominio.aggiungi_attivita(archivio, "neoassunto", pid, "online", "2026-10-01", 11.989)
    c = {x["categoria"]: x for x in dominio.contatore_ore(archivio, pid)["categorie"]}
    assert c["laboratori"]["mancanti"] == 0.01, c["laboratori"]
    assert c["online"]["mancanti"] == 8.011, c["online"]
    assert c["incontri"]["mancanti"] == 0.0   # tetto, non soglia minima


def test_g44_03_runner_non_usa_pyc_preesistenti(tmp_path, monkeypatch):
    """Sul commit congelato un .pyc valido per dimensione e data del sorgente originale veniva eseguito al posto del
    sorgente perturbato della stessa lunghezza: la prova risultava «non discrimina» anche con un test corretto."""
    progetto = tmp_path / "progetto"
    (progetto / "tests").mkdir(parents=True)
    modulo = progetto / "modulo_prova.py"
    modulo.write_text("VALORE = 20\n", encoding="utf-8")
    (progetto / "tests" / "test_modulo.py").write_text(
        "import sys, os\nsys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))\n"
        "import modulo_prova\n\ndef test_valore():\n    assert modulo_prova.VALORE == 20\n", encoding="utf-8")
    py_compile.compile(str(modulo), cfile=str(progetto / "__pycache__" / f"modulo_prova.{sys.implementation.cache_tag}.pyc"))
    st = modulo.stat()
    modulo.write_text("VALORE = 15\n", encoding="utf-8")          # stessa lunghezza
    os.utime(modulo, ns=(st.st_atime_ns, st.st_mtime_ns))         # stessa data: il .pyc risulta ancora valido
    spec = importlib.util.spec_from_file_location("prova_discriminazione_t", RADICE / "strumenti" / "prova_discriminazione.py")
    runner = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(runner)
    monkeypatch.setattr(runner, "RADICE", progetto)
    monkeypatch.delenv("PYTHONPYCACHEPREFIX", raising=False)
    codice, uscita = runner.pytest("tests/test_modulo.py")
    assert codice != 0, "il runner ha eseguito il .pyc del sorgente originale invece di quello perturbato:\n" + uscita
