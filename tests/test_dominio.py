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
    # G22-02 (D-054): la natura «documento» non si assegna più modificando un compito; resta negli archivi precedenti
    # alla v21, che qui si simulano scrivendola direttamente
    archivio.esegui("UPDATE compito SET scadenza = ?, natura_scadenza = 'documento', fonte = ? WHERE id = ?",
                    ("2026-12-14", "Decreto p. 4", cs["N07"]["id"]))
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


# ---------------------------------------------------------------- migrazione schema 1 -> 2 (R08)

def _archivio_v1(percorso, stato="fatto"):
    import sqlite3
    from pathlib import Path
    con = sqlite3.connect(percorso)
    con.executescript((Path(__file__).parent / "dati" / "schema_v1.sql").read_text(encoding="utf-8"))
    con.execute("INSERT INTO meta VALUES ('schema_versione', '1')")
    con.execute("INSERT INTO profilo VALUES (1, 'tutor', 'T', 'inst-1')")
    con.execute("INSERT INTO percorso (id, anno_scolastico, tipo_posto, creato_da, aggiornato_il) "
                "VALUES ('p1', '2026/27', 'comune', 'tutor', 'x')")
    con.execute("INSERT INTO compito (id, percorso_id, fase, titolo, proprietario, natura_scadenza, fonte, origine, "
                "creato_da, stato_tutor, aggiornato_il) VALUES ('c1','p1','avvio','T','tutor','nessuna','f',"
                f"'utente','tutor','{stato}','x')")
    con.execute("INSERT INTO documento VALUES ('d1','p1','ptof','ptof.pdf','h',1,1,'documenti/d1_ptof.pdf','x','tutor')")
    con.execute("INSERT INTO testo_pagina VALUES ('d1', 1, 'testo')")
    con.execute("INSERT INTO checklist VALUES ('p1','ptof','caricato','')")
    con.commit()
    con.close()


def test_migrazione_da_schema_1(tmp_path):
    import sqlite3
    from tutorprova.db import Archivio
    f = tmp_path / "v1.sqlite3"
    _archivio_v1(f)
    a = Archivio(f)
    # G21-02: la catena delle migrazioni arriva allo schema 3 (avvisi dei documenti, vuoti per i documenti esistenti)
    assert a.riga("SELECT valore FROM meta WHERE chiave='schema_versione'")["valore"] == "3"
    assert a.riga("SELECT avvisi FROM documento WHERE id='d1'")["avvisi"] == "[]"
    assert a.riga("SELECT stato_tutor FROM compito WHERE id='c1'")["stato_tutor"] == "fatto"
    assert a.riga("SELECT motivazione_deroga FROM percorso WHERE id='p1'")["motivazione_deroga"] == ""
    assert a.righe("PRAGMA foreign_key_check") == []
    assert "REFERENCES documento" in a.riga("SELECT sql FROM sqlite_master WHERE name='testo_pagina'")["sql"]
    with pytest.raises(sqlite3.IntegrityError):
        a.esegui("UPDATE compito SET stato_tutor = 'boh' WHERE id = 'c1'")
    a.esegui("DELETE FROM documento WHERE id='d1'")      # la cascata verso testo_pagina funziona ancora
    assert a.righe("SELECT * FROM testo_pagina") == []
    a.chiudi()


def test_migrazione_con_dati_non_validi_non_tocca_nulla(tmp_path):
    import sqlite3
    f = tmp_path / "v1.sqlite3"
    _archivio_v1(f, stato="boh")
    from tutorprova.db import Archivio
    with pytest.raises(sqlite3.IntegrityError):
        Archivio(f)
    con = sqlite3.connect(f)
    assert con.execute("SELECT valore FROM meta WHERE chiave='schema_versione'").fetchone()[0] == "1"
    assert con.execute("SELECT stato_tutor FROM compito").fetchone()[0] == "boh"
    con.close()


# ---------------------------------------------------------------- regressioni audit giro 1

def test_r01_giorni_fuori_anno_scolastico(archivio, percorso_neo):
    pid = percorso_neo["id"]
    for mese in ("2026-08", "2027-09", "2019-05"):
        with pytest.raises(ErroreDominio, match="non appartiene all'anno scolastico 2026/27"):
            dominio.imposta_giorni_mese(archivio, "neoassunto", pid, mese, 10, 5)
    assert dominio.imposta_giorni_mese(archivio, "neoassunto", pid, "2026-09", 10, 5)["servizio"] == 10
    assert dominio.imposta_giorni_mese(archivio, "neoassunto", pid, "2027-08", 3, 0)["servizio"] == 13


def test_r03_cambio_anno_aggiorna_scadenza_di_norma(archivio, percorso_tutor):
    pid = percorso_tutor["id"]
    dominio.aggiorna_percorso(archivio, "tutor", pid, {"anno_scolastico": "2027/28"})
    n24 = next(c for c in dominio.elenco_compiti(archivio, "tutor", pid) if c["codice_modello"] == "N24")
    assert n24["scadenza"] == "2028-08-31" and n24["natura_scadenza"] == "norma"


def test_r04_quarto_neoassunto_con_motivazione(archivio, percorso_tutor):
    for _ in range(2):
        dominio.crea_percorso(archivio, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune"})
    with pytest.raises(ErroreDominio, match="salvo motivata impossibilità"):
        dominio.crea_percorso(archivio, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune"})
    p = dominio.crea_percorso(archivio, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                                  "motivazione_deroga": "nessun altro docente della classe di concorso"})
    assert p["motivazione_deroga"] == "nessun altro docente della classe di concorso"


def test_r11_percentuale_zero_rifiutata(archivio):
    dominio.imposta_profilo(archivio, "neoassunto", "N")
    for v in (0, "0", -5, 101, "abc"):
        with pytest.raises(ErroreDominio, match="percentuale"):
            dominio.crea_percorso(archivio, "neoassunto", {"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                                           "percentuale_orario": v})
    p = dominio.crea_percorso(archivio, "neoassunto", {"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                                       "percentuale_orario": None})
    assert p["percentuale_orario"] == 100


def test_r12_incontri_sono_un_tetto(archivio, percorso_neo):
    pid = percorso_neo["id"]
    inc = lambda: next(c for c in dominio.contatore_ore(archivio, pid)["categorie"] if c["categoria"] == "incontri")
    assert inc()["tipo_soglia"] == "massimo" and not inc()["sotto_soglia"] and not inc()["oltre_soglia"]
    dominio.aggiungi_attivita(archivio, "neoassunto", pid, "incontri", "2026-11-10", 4)
    dominio.aggiungi_attivita(archivio, "neoassunto", pid, "incontri", "2026-11-11", 3)
    assert inc()["oltre_soglia"] and not inc()["sotto_soglia"]
    lab = next(c for c in dominio.contatore_ore(archivio, pid)["categorie"] if c["categoria"] == "laboratori")
    assert lab["sotto_soglia"] and lab["tipo_soglia"] == "minimo"


# ---------------------------------------------------------------- regressioni audit giro 2

def test_g3_01_cambio_anno_rifiutato_con_mesi_estranei(archivio, percorso_neo, tmp_path):
    """G3-01 / D-030 (audit giro 3, sostituisce D-029): l'anno non cambia finché ci sono mesi estranei; eliminato il
    mese (contrassegno con revisione), il cambio riesce e il backup dell'archivio si ripristina uguale."""
    from tutorprova import esporta
    from tutorprova.db import Archivio
    pid = percorso_neo["id"]
    dominio.imposta_giorni_mese(archivio, "neoassunto", pid, "2026-09", 30, 20)
    with pytest.raises(ErroreDominio, match=r"2026-09.*correggerli o eliminarli"):
        dominio.aggiorna_percorso(archivio, "neoassunto", pid, {"anno_scolastico": "2027/28"})
    assert dominio.leggi_percorso(archivio, pid)["anno_scolastico"] == "2026/27"  # niente a metà
    r = dominio.elimina_giorni_mese(archivio, "neoassunto", pid, "2026-09")
    assert r["servizio"] == 0 and r["mesi"] == []
    dominio.aggiorna_percorso(archivio, "neoassunto", pid, {"anno_scolastico": "2027/28"})
    assert dominio.valida_integrita(archivio) == []
    copia = Archivio(tmp_path / "copia.sqlite3")
    esporta.ripristina_json(copia, esporta.backup_json(archivio))
    assert esporta.confronto_canonico(copia) == esporta.confronto_canonico(archivio)
    copia.chiudi()
    # mese reinserito dopo l'eliminazione: torna valido (stessa riga, contrassegno tolto)
    dominio.imposta_giorni_mese(archivio, "neoassunto", pid, "2027-09", 20, 15)
    with pytest.raises(ErroreDominio):
        dominio.elimina_giorni_mese(archivio, "tutor", pid, "2027-09")
    assert dominio.mese_nell_anno("2027-09", "2027/28") and not dominio.mese_nell_anno("2027-09", "2026/27")
    assert not dominio.mese_nell_anno("2027-13", "2027/28") and not dominio.mese_nell_anno("x", "2027/28")

def test_g2_05_limite_tutor_per_anno(archivio, percorso_tutor):
    # percorso_tutor è del 2026/27: tre percorsi in anni passati non contano
    for an in ("2023/24", "2024/25", "2025/26"):
        dominio.crea_percorso(archivio, "tutor", {"anno_scolastico": an, "tipo_posto": "comune"})
    for _ in range(2):
        dominio.crea_percorso(archivio, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune"})
    with pytest.raises(ErroreDominio, match="per il 2026/27 ne segui già 3"):
        dominio.crea_percorso(archivio, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune"})
    vecchio = archivio.riga("SELECT id FROM percorso WHERE anno_scolastico = '2023/24'")["id"]
    with pytest.raises(ErroreDominio, match="segui già 3"):
        dominio.aggiorna_percorso(archivio, "tutor", vecchio, {"anno_scolastico": "2026/27"})


def test_g2_02_integrita_e_checklist_dopo_ripristino(archivio, percorso_tutor):
    pid = percorso_tutor["id"]
    # dato vietato inserito "di nascosto" (come da un canale non controllato): il database lo rifiuta
    import sqlite3
    with pytest.raises(sqlite3.IntegrityError):
        archivio.esegui("INSERT INTO checklist (percorso_id, tipo, esito, nota) VALUES (?, 'ptof', 'non_pertinente', '')",
                        (pid,))
    with pytest.raises(sqlite3.IntegrityError):
        archivio.esegui("UPDATE percorso SET anno_scolastico = 'xxxx' WHERE id = ?", (pid,))
    with pytest.raises(sqlite3.IntegrityError):
        archivio.esegui("UPDATE percorso SET anno_scolastico = '2026/28' WHERE id = ?", (pid,))
    assert dominio.valida_integrita(archivio) == []


def test_g2_numeri_esatti_niente_troncamenti(archivio, percorso_neo):
    """Audit giro 2 (nota su R11): 50.7 non diventa 50, True non diventa 1, NaN e infinito non sono ore."""
    for cattivo in (50.7, True, "50,5", "abc"):
        with pytest.raises(ErroreDominio, match="numero intero"):
            # G23-06: con il nome del tutor, così il rifiuto viene dalla percentuale anche se quel controllo manca
            dominio.crea_percorso(archivio, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                                      "nome_tutor": "T", "percentuale_orario": cattivo})
    assert dominio._percentuale(50.0) == 50 and dominio._percentuale("75") == 75
    pid = percorso_neo["id"]
    for cattivo in (20.5, True, "venti"):
        with pytest.raises(ErroreDominio, match="numeri interi"):
            dominio.imposta_giorni_mese(archivio, "neoassunto", pid, "2026-10", cattivo, 10)
    for cattivo in (float("nan"), float("inf"), True):
        with pytest.raises(ErroreDominio, match="un numero"):
            dominio._numero(cattivo, "Le ore devono essere un numero.")
