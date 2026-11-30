"""C01, C02 — modello nazionale."""

import re

from tutorprova import modello_nazionale as mn


def test_ore_nazionali():
    assert {k: v["ore"] for k, v in mn.ORE_NAZIONALI.items()} == {
        "incontri": 6, "laboratori": 12, "peer_to_peer": 12, "online": 20}
    assert sum(v["ore"] for v in mn.ORE_NAZIONALI.values()) == mn.ORE_TOTALI == 50
    for v in mn.ORE_NAZIONALI.values():
        assert re.search(r"art\. \d+", v["fonte"])


def test_fonti():
    codici = set()
    for c in mn.COMPITI:
        assert c["fonte"].strip(), c
        assert re.search(r"DM 226/2022 art\. \d+", c["fonte"]), c["fonte"]
        assert c["fase"] in mn.FASI
        assert c["proprietario"] in ("tutor", "neoassunto", "entrambi", "scuola")
        assert c["codice_modello"] not in codici
        codici.add(c["codice_modello"])
        if c["documento_tipo"]:
            assert c["documento_tipo"] in mn.TIPI_DOCUMENTO


def test_nessuna_data_fissa_nel_modello():
    # D-015: il modello non contiene date annuali.
    for c in mn.COMPITI:
        assert c["scadenza_regola"] in (None, "secondo_mese", "31_agosto")
