"""Regressioni dell'audit giro 45.

- G45-01: somme e confronti delle ore con le soglie in decimale, senza errori della somma binaria.
- G45-02 (interfaccia) è in tests/test_ui.py.

Eseguito sul commit congelato del giro 45 prima della correzione: lì falliva per la ragione descritta."""

from openpyxl import load_workbook

from tutorprova import dominio, esporta


def test_g45_01_soglie_senza_errori_binari(archivio, percorso_neo, tmp_path):
    """Sul commit congelato 0,004 + 2,222 + 9,774 ore di laboratorio davano 11,999999999999998 («sotto la soglia»),
    e 0,4 + 0,1 + 1,1 + 4,4 ore di incontri davano 6,000000000000001 («oltre il limite»), anche nell'Excel."""
    pid = percorso_neo["id"]
    for ore in (0.004, 2.222, 9.774):
        dominio.aggiungi_attivita(archivio, "neoassunto", pid, "laboratori", "2026-10-01", ore)
    for ore in (0.4, 0.1, 1.1, 4.4):
        dominio.aggiungi_attivita(archivio, "neoassunto", pid, "incontri", "2026-10-01", ore)
    cont = dominio.contatore_ore(archivio, pid)
    c = {x["categoria"]: x for x in cont["categorie"]}
    assert c["laboratori"]["ore_effettive"] == 12 and c["laboratori"]["sotto_soglia"] is False, c["laboratori"]
    assert c["laboratori"]["ore"] == 12 and c["laboratori"]["mancanti"] == 0
    assert c["incontri"]["ore_effettive"] == 6 and c["incontri"]["oltre_soglia"] is False, c["incontri"]
    assert cont["totale_effettivo"] == 18
    f = tmp_path / "s.xlsx"
    esporta.scadenzario_xlsx(archivio, "neoassunto", pid, f)
    righe = {r[0]: r for r in ([x.value for x in r] for r in load_workbook(f)["Ore"].iter_rows())}
    assert righe["laboratori"][1] == 12 and righe["laboratori"][5] != "sotto la soglia", righe["laboratori"]
