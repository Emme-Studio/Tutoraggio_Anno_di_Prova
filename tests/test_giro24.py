"""Regressioni dell'audit giro 24 (parte del dominio; G24-01, -02, -03, -04, -05 all'interfaccia sono in
tests/test_ui.py).

- G24-03: cambiando l'anno di un percorso verso un anno con già tre neoassunti, la motivazione della deroga si può dare
  con la stessa modifica (dato locale); senza motivazione il rifiuto non lascia modifiche parziali.

Ogni test è stato eseguito sul commit 6e29949 (codice di 9760116, rev29) prima della correzione e lì falliva per la
ragione descritta nel suo commento, salvo quelli dichiarati protettivi (vedi LAVORI/AUDIT/giro24/RIMEDIAZIONE.md)."""

import pytest

from tutorprova import dominio
from tutorprova.dominio import ErroreDominio


def _quattro(archivio):
    dominio.imposta_profilo(archivio, "tutor", "Tutor")
    for i in range(3):
        dominio.crea_percorso(archivio, "tutor", {"anno_scolastico": "2026/27", "nome_neoassunto": str(i),
                                                  "tipo_posto": "comune"})
    return dominio.crea_percorso(archivio, "tutor", {"anno_scolastico": "2025/26", "nome_neoassunto": "Quarto",
                                                     "tipo_posto": "comune"})


def test_g24_03_cambio_anno_con_la_motivazione(archivio):
    """Sul commit 6e29949 la motivazione inviata con il cambio d'anno era ignorata (si usava solo quella salvata):
    rifiuto 409 che chiedeva proprio la motivazione."""
    p = _quattro(archivio)
    r = dominio.aggiorna_percorso(archivio, "tutor", p["id"], {"anno_scolastico": "2026/27",
                                                              "motivazione_deroga": "Assegnazione motivata"})
    assert r["anno_scolastico"] == "2026/27" and r["motivazione_deroga"] == "Assegnazione motivata"
    assert dominio.valida_integrita(archivio) == []


def test_g24_03_senza_motivazione_nessuna_modifica(archivio):
    """Protettivo: senza motivazione il cambio si rifiuta e il percorso resta com'era (anno, revisione, compiti)."""
    p = _quattro(archivio)
    prima = dominio.leggi_percorso(archivio, p["id"])
    with pytest.raises(ErroreDominio, match="Motivazione della deroga"):
        dominio.aggiorna_percorso(archivio, "tutor", p["id"], {"anno_scolastico": "2026/27", "scuola": "Altra"})
    assert dominio.leggi_percorso(archivio, p["id"]) == prima


def test_g24_03_motivazione_senza_cambio_d_anno_ignorata(archivio):
    """Protettivo: senza cambio d'anno la motivazione inviata non si usa (non si può cancellare quella necessaria)."""
    p = _quattro(archivio)
    r = dominio.aggiorna_percorso(archivio, "tutor", p["id"], {"scuola": "Altra", "motivazione_deroga": "x"})
    assert r["motivazione_deroga"] == p["motivazione_deroga"]
