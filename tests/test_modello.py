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


_MESI = "gennaio|febbraio|marzo|aprile|maggio|giugno|luglio|agosto|settembre|ottobre|novembre|dicembre"
# G40-03 (audit giro 40): anche giorno-mese-anno con trattini o punti e l'anno scolastico per esteso (2026/2027)
_DATA_ANNUALE = re.compile(r"\b\d{1,2}[./-]\d{1,2}[./-]\d{2,4}\b"
                           r"|\b\d{4}-\d{2}-\d{2}\b"
                           rf"|\b\d{{1,2}}\s+(?:{_MESI})\s+\d{{4}}\b"
                           r"|\b(?:19|20)\d{2}[/-](?:(?:19|20)\d{2}|\d{2})\b", re.I)


def test_g40_03_il_controllo_riconosce_i_formati_comuni():
    """G40-03 (audit giro 40): sul commit congelato il controllo delle date annuali non riconosceva «31-10-2026» né
    «2026/2027». Il controllo si prova sui formati, compresi quelli che non deve confondere con una data."""
    for testo in ("31-10-2026", "31.10.2026", "31/10/26", "2026-10-31", "15 gennaio 2027", "2026/27", "2026/2027",
                  "2026-2027"):
        assert _DATA_ANNUALE.search(testo), testo
    for testo in ("DM 226/2022 art. 13 c. 3", "art. 7 c. 2", "entro il 31 agosto", "di norma non oltre 6 ore complessive"):
        assert not _DATA_ANNUALE.search(testo), testo


def test_nessuna_data_annuale_nei_testi_del_modello():
    """A2 (osservazione dell'audit giro 39, §8.3): la regola della scadenza non basta; nemmeno i testi del modello
    (titoli, descrizioni, fonti, consegne) e dei tipi di documento contengono una data di un anno determinato o un
    anno scolastico."""
    trovate = [(c["codice_modello"], k, _DATA_ANNUALE.search(v).group()) for c in mn.COMPITI for k, v in c.items()
               if isinstance(v, str) and _DATA_ANNUALE.search(v)]
    trovate += [(t, k, _DATA_ANNUALE.search(v).group()) for t, i in mn.TIPI_DOCUMENTO.items() for k, v in i.items()
                if isinstance(v, str) and _DATA_ANNUALE.search(v)]
    assert trovate == [], trovate


def test_g3_14_colloquio_e_test_finale_distinti():
    """G3-14 (audit giro 3): colloquio (art. 13 c. 2) e test finale (c. 3) sono detti entrambi."""
    n23 = next(c for c in mn.COMPITI if c["codice_modello"] == "N23")
    assert "Colloquio e test finale" in n23["titolo"]
    assert "art. 13 c. 2" in n23["descrizione"] and "art. 13 c. 3" in n23["descrizione"]
