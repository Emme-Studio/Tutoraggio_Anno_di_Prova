"""Regressioni dell'audit giro 28 (parte del modello; G28-01, -02, -03 sono in tests/test_ui.py).

- G28-04: la finestra del colloquio e del test finale (art. 13 c. 1 del DM 226/2022) comprende gli esami di
  qualifica e di Stato nel termine delle attività didattiche.

Eseguito sul commit congelato del giro 28 prima della correzione: lì falliva per la ragione descritta."""

from tutorprova import modello_nazionale as mn


def test_g28_04_finestra_del_colloquio_comprende_gli_esami():
    """Sul commit congelato la descrizione del compito N23 diceva solo «tra la fine delle attività didattiche e la
    conclusione dell'anno scolastico», senza gli esami di qualifica e di Stato."""
    n23 = next(c for c in mn.COMPITI if c["codice_modello"] == "N23")
    assert "compresi gli esami di qualifica e di Stato" in n23["descrizione"], n23["descrizione"]
    assert "art. 13 c. 1" in n23["descrizione"]
