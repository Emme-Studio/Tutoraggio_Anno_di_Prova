"""C03, C04, C07, C08, C10 e regole di proprietà a livello di dominio."""

from datetime import date

import pytest

from tutorprova import dominio
from tutorprova.dominio import ErroreDominio


def _compito_base(**kw):
    d = {"fase": "avvio", "titolo": "Prova", "proprietario": "tutor", "fonte": "test"}
    d.update(kw)
    return d


def test_i1_scadenza_senza_natura_rifiutata(archivio, percorso_tutor):
    with pytest.raises(ErroreDominio, match="dire da dove viene"):
        dominio.crea_compito(archivio, "tutor", percorso_tutor["id"],
                             _compito_base(scadenza="2026-12-14", natura_scadenza="nessuna"))


def test_i1_natura_senza_scadenza_rifiutata(archivio, percorso_tutor):
    with pytest.raises(ErroreDominio, match="natura 'nessuna'"):
        dominio.crea_compito(archivio, "tutor", percorso_tutor["id"], _compito_base(natura_scadenza="documento"))


def test_i1_default_natura(archivio, percorso_tutor):
    c = dominio.crea_compito(archivio, "tutor", percorso_tutor["id"], _compito_base(scadenza="2026-12-14"))
    assert c["natura_scadenza"] == "utente"
    c = dominio.crea_compito(archivio, "tutor", percorso_tutor["id"], _compito_base())
    assert c["scadenza"] is None and c["natura_scadenza"] == "nessuna"


def test_i1_anche_nel_database(archivio, percorso_tutor):
    import sqlite3
    with pytest.raises(sqlite3.IntegrityError):
        archivio.esegui("UPDATE compito SET natura_scadenza = 'documento', scadenza = NULL WHERE percorso_id = ?",
                        (percorso_tutor["id"],))


def test_fonte_obbligatoria(archivio, percorso_tutor):
    with pytest.raises(ErroreDominio, match="fonte"):
        dominio.crea_compito(archivio, "tutor", percorso_tutor["id"], _compito_base(fonte="  "), origine="ai_approvato")


def test_scadenza_bilancio():
    assert dominio.scadenza_secondo_mese("2026-09-01") == "2026-10-31"
    assert dominio.scadenza_secondo_mese("2026-09-15") == "2026-11-14"
    assert dominio.scadenza_secondo_mese("2026-12-31") == "2027-02-27"  # 28/02 - 1 giorno


def test_scadenza_bilancio_nel_percorso(archivio, percorso_tutor):
    cs = {c["codice_modello"]: c for c in dominio.elenco_compiti(archivio, "tutor", percorso_tutor["id"])}
    assert cs["N06"]["scadenza"] == "2026-10-31" and cs["N06"]["natura_scadenza"] == "stimata"
    assert "stimata" in cs["N06"]["fonte"]
    assert cs["N24"]["scadenza"] == "2027-08-31" and cs["N24"]["natura_scadenza"] == "norma"
    assert cs["N02"]["scadenza"] is None


def test_ricalcolo_non_tocca_scadenze_documentate(archivio, percorso_tutor):
    pid = percorso_tutor["id"]
    cs = {c["codice_modello"]: c for c in dominio.elenco_compiti(archivio, "tutor", pid)}
    dominio.modifica_compito(archivio, "tutor", cs["N07"]["id"],
                             {"scadenza": "2026-12-14", "natura_scadenza": "documento", "fonte": "Decreto p. 4"})
    dominio.aggiorna_percorso(archivio, "tutor", pid, {"data_presa_servizio": "2026-10-01"})
    cs = {c["codice_modello"]: c for c in dominio.elenco_compiti(archivio, "tutor", pid)}
    assert cs["N07"]["scadenza"] == "2026-12-14"           # documento: intatta
    assert cs["N06"]["scadenza"] == "2026-11-30"           # stimata: ricalcolata


def test_stato_complessivo():
    f = dominio.stato_complessivo
    base = {"proprietario": "entrambi"}
    assert f({**base, "stato_tutor": "fatto", "stato_neoassunto": "fatto"}) == "fatto"
    assert f({**base, "stato_tutor": "fatto", "stato_neoassunto": "da_fare"}) == "in_corso"
    assert f({**base, "stato_tutor": "da_fare", "stato_neoassunto": "da_fare"}) == "da_fare"
    assert f({**base, "stato_tutor": "non_applicabile", "stato_neoassunto": "non_applicabile"}) == "non_applicabile"
    assert f({"proprietario": "neoassunto", "stato_tutor": "fatto", "stato_neoassunto": "da_fare"}) == "da_fare"
    assert f({"proprietario": "scuola", "stato_tutor": "fatto", "stato_neoassunto": "da_fare"}) == "fatto"


def test_cambio_stato_proprieta(archivio, percorso_tutor):
    cs = {c["codice_modello"]: c for c in dominio.elenco_compiti(archivio, "tutor", percorso_tutor["id"])}
    with pytest.raises(ErroreDominio, match="spetta al neoassunto"):
        dominio.cambia_stato(archivio, "tutor", cs["N06"]["id"], "fatto")
    c = dominio.cambia_stato(archivio, "tutor", cs["N02"]["id"], "fatto")
    assert c["stato_tutor"] == "fatto" and c["rev_stato_tutor"] == 1
    c = dominio.cambia_stato(archivio, "tutor", cs["N02"]["id"], "fatto")  # nessun cambio
    assert c["rev_stato_tutor"] == 1


def test_definizione_altrui(archivio, percorso_tutor):
    cs = dominio.elenco_compiti(archivio, "tutor", percorso_tutor["id"])
    with pytest.raises(ErroreDominio, match="definito dal tutor"):
        dominio.modifica_compito(archivio, "neoassunto", cs[0]["id"], {"titolo": "x"})


def test_contatore_ore(archivio, percorso_tutor):
    pid = percorso_tutor["id"]
    dominio.aggiungi_attivita(archivio, "tutor", pid, "peer_to_peer", "2026-12-01", 3)
    dominio.aggiungi_attivita(archivio, "tutor", pid, "peer_to_peer", "2026-12-08", 3.5)
    c = dominio.contatore_ore(archivio, pid)
    peer = next(x for x in c["categorie"] if x["categoria"] == "peer_to_peer")
    assert peer["ore"] == 6.5 and peer["sotto_soglia"]
    assert c["totale"] == 6.5 and c["sotto_soglia"]
    with pytest.raises(ErroreDominio, match="registra il neoassunto"):
        dominio.aggiungi_attivita(archivio, "tutor", pid, "online", "2026-12-01", 2)


def test_soglie_giorni():
    assert dominio.soglie_giorni(100) == (180, 120)
    assert dominio.soglie_giorni(50) == (90, 60)
    assert dominio.soglie_giorni(33) == (60, 40)   # 59.4 -> 60, 39.6 -> 40 (per eccesso, D-012)


def test_giorni_solo_neoassunto(archivio, percorso_neo):
    r = dominio.imposta_giorni_mese(archivio, "neoassunto", percorso_neo["id"], "2026-09", 26, 20)
    assert r["servizio"] == 26 and r["didattici"] == 20
    with pytest.raises(ErroreDominio, match="non possono superare"):
        dominio.imposta_giorni_mese(archivio, "neoassunto", percorso_neo["id"], "2026-10", 10, 11)
    with pytest.raises(ErroreDominio, match="tra 0 e 30"):
        dominio.imposta_giorni_mese(archivio, "neoassunto", percorso_neo["id"], "2026-11", 31, 0)


def test_tre_neoassunti_al_massimo(archivio, percorso_tutor):
    for _ in range(2):
        dominio.crea_percorso(archivio, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune"})
    with pytest.raises(ErroreDominio, match="al massimo 3"):
        dominio.crea_percorso(archivio, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune"})


def test_anno_scolastico():
    for bad in ("2026/28", "26/27", "2026-27", ""):
        with pytest.raises(ErroreDominio):
            dominio._valida_anno(bad)
    assert dominio._valida_anno("2099/00") == "2099/00"


def test_giorni_mancanti(archivio, percorso_tutor):
    cs = {c["codice_modello"]: c for c in dominio.elenco_compiti(archivio, "tutor", percorso_tutor["id"],
                                                                 oggi=date(2026, 10, 1))}
    assert cs["N06"]["giorni_mancanti"] == 30
    assert cs["N02"]["giorni_mancanti"] is None


def test_checklist_bloccante(archivio, percorso_tutor):
    pid = percorso_tutor["id"]
    with pytest.raises(ErroreDominio, match="Mancano"):
        dominio.completa_avvio(archivio, pid)
    with pytest.raises(ErroreDominio, match="a chi va richiesto"):
        dominio.imposta_checklist(archivio, pid, "ptof", "non_disponibile", "")
    for c in dominio.stato_checklist(archivio, pid):
        if c["obbligatorio"]:
            dominio.imposta_checklist(archivio, pid, c["tipo"], "non_disponibile", "segreteria")
    assert dominio.completa_avvio(archivio, pid)["avvio_completato"] == 1


def test_impostazioni_file_bloccato(cartella_dati, monkeypatch):
    """§4.2 dopo il difetto Windows del documento aperto: anche il salvataggio delle impostazioni deve dare
    un errore leggibile, non un'eccezione imprevista."""
    import os
    from tutorprova import config
    monkeypatch.setattr(config.time, "sleep", lambda s: None)
    def bloccato(*a, **k):
        raise PermissionError(32, "in uso")
    monkeypatch.setattr(config.os, "replace", bloccato)
    with pytest.raises(ErroreDominio, match="bloccato da un altro programma"):
        config.scrivi_impostazioni({"ai_attiva": False})
