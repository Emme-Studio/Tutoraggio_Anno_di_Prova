"""Regressioni dell'audit giro 26 (parte del dominio; G26-01, -02, -03 sono in tests/test_ui.py).

- G26-04: una sincronizzazione legge e scrive nella stessa cartella, quella valida all'inizio, anche se nel frattempo
  il percorso ne indica un'altra.

Eseguito sul commit 9ea4f9c (codice di 8d740b5) prima della correzione: lì falliva per la ragione descritta."""

from tutorprova import dominio, scambio
from tutorprova.db import Archivio


def test_g26_04_una_sola_cartella_per_sincronizzazione(tmp_path, monkeypatch):
    """Sul commit 9ea4f9c la sincronizzazione leggeva dalla cartella A e, cambiata la cartella fra lettura e
    scrittura, scriveva il proprio file nella cartella B."""
    cart_a, cart_b = tmp_path / "A", tmp_path / "B"
    cart_a.mkdir()
    cart_b.mkdir()
    t = Archivio(tmp_path / "t.sqlite3")
    dominio.imposta_profilo(t, "tutor", "T")
    p = dominio.crea_percorso(t, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                           "nome_neoassunto": "N", "cartella_scambio": str(cart_a)})
    originale = scambio.leggi_e_applica

    def leggi_poi_cambia(a, pid, cartella=None):
        esito = originale(a, pid, cartella)
        dominio.aggiorna_percorso(a, "tutor", pid, {"cartella_scambio": str(cart_b)})  # cambio a metà operazione
        return esito

    monkeypatch.setattr(scambio, "leggi_e_applica", leggi_poi_cambia)
    r = scambio.sincronizza(t, p["id"])
    nome = scambio.nome_file(p["id"], "tutor")
    assert (cart_a / nome).exists() and not (cart_b / nome).exists(), r["file_scritto"]
    t.chiudi()
