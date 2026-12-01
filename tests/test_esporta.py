"""C19 (xlsx), C20 (ics), C21 (backup/ripristino) e lettura di formati."""

import json
from datetime import date, datetime, timezone

import openpyxl
import pytest

from tutorprova import documenti, dominio, esporta
from tutorprova.db import Archivio
from tutorprova.dominio import ErroreDominio

OGGI = date(2026, 10, 1)


@pytest.fixture
def pieno(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Archivio del tutor con dati in ogni tabella del backup tranne i giorni di servizio, che registra solo il
    neoassunto (G6-09, audit giro 6): il loro passaggio nel backup è coperto dalle sequenze multiple di test_giro4
    e da test_g6_09_backup_con_giorni_di_servizio."""
    a, pid = archivio, percorso_tutor["id"]
    dominio.crea_compito(a, "tutor", pid, {"fase": "avvio", "titolo": "Compito con, virgola; e accènti è",
                                           "proprietario": "entrambi", "scadenza": "2026-11-05"})
    dominio.crea_compito(a, "tutor", pid, {"fase": "avvio", "titolo": "Compito eliminato",
                                           "proprietario": "tutor", "scadenza": "2026-12-01"})
    el = a.riga("SELECT id FROM compito WHERE titolo = 'Compito eliminato'")["id"]
    dominio.modifica_compito(a, "tutor", el, {"eliminato": 1})
    dominio.aggiungi_attivita(a, "tutor", pid, "peer_to_peer", "2026-10-10", 3, "osservazione")
    dominio.crea_punto(a, "tutor", pid, {"domanda": "Chi firma il patto?", "a_chi_chiedere": "segreteria"})
    f = tmp_path / "d.txt"
    f.write_text("testo del decreto", encoding="utf-8")
    documenti.carica_documento(a, "tutor", pid, "decreto_nomina", f)
    dominio.imposta_checklist(a, pid, "ptof", "non_disponibile", "chiedere al dirigente")
    a.esegui("INSERT INTO proposta_ai (id, percorso_id, subagente, tipo, contenuto, citazione, verifica_citazione, "
             "stato, creata_il) VALUES ('3f1d2c4b-5a6e-4f70-8a9b-0c1d2e3f4a5b', ?, 'x', 'punto_aperto', '{}', NULL, 'assente', 'in_attesa', "
             "'2026-10-01T10:00:00+00:00')",  # G10-01: un istante come lo scrive il programma (con il fuso)
             (pid,))
    return a, pid


# ------------------------------------------------------------------ C19

def test_xlsx(pieno, tmp_path):
    a, pid = pieno
    out = esporta.scadenzario_xlsx(a, "tutor", pid, tmp_path / "s.xlsx", oggi=OGGI)
    wb = openpyxl.load_workbook(out)
    assert wb.sheetnames == ["Scadenzario", "Ore", "Punti aperti"]
    ws = wb["Scadenzario"]
    assert ws["A1"].value == "Esportato il 2026-10-01: giorni mancanti calcolati a quella data"
    intest = [c.value for c in ws[2]]
    assert intest == esporta.COLONNE_SCADENZARIO
    assert "Fonte" in intest and "Scadenza" in intest
    compiti = dominio.elenco_compiti(a, "tutor", pid, oggi=OGGI)
    righe = [r for r in ws.iter_rows(min_row=3, values_only=False) if r[0].value is not None]
    assert len(righe) == len(compiti) == 24 + 1  # 24 del modello + 1 inserito; l'eliminato manca
    col = {n: i for i, n in enumerate(intest)}
    titoli = [r[col["Attività"]].value for r in righe]
    assert "Compito eliminato" not in titoli
    colori = {"tutor": "C6EFCE", "neoassunto": "BDD7EE", "entrambi": "F8CBAD", "scuola": "D9D9D9"}
    for r, c in zip(righe, compiti):
        assert r[col["Chi"]].value == c["proprietario"]
        assert r[col["Chi"]].fill.fgColor.rgb.endswith(colori[c["proprietario"]])
        assert r[col["Fonte"]].value == c["fonte"] and c["fonte"]
        assert r[col["Giorni mancanti"]].value == c["giorni_mancanti"]
        assert r[col["N."]].value == righe.index(r) + 1
    nuovo = next(r for r in righe if r[col["Attività"]].value.startswith("Compito con"))
    assert nuovo[col["Scadenza"]].value.date() == date(2026, 11, 5)
    assert nuovo[col["Giorni mancanti"]].value == 35 and nuovo[col["Natura scadenza"]].value == "inserita a mano"
    senza = next(r for r in righe if r[col["Attività"]].value.startswith("Designazione del tutor"))
    assert senza[col["Scadenza"]].value is None and senza[col["Giorni mancanti"]].value is None
    ore = {r[0]: r[1] for r in wb["Ore"].iter_rows(min_row=2, values_only=True)}
    assert ore["peer_to_peer"] == 3 and ore["TOTALE"] == 3
    punti = list(wb["Punti aperti"].iter_rows(min_row=2, values_only=True))
    assert punti[0][0] == "Chi firma il patto?" and punti[0][2] == "segreteria"


# ------------------------------------------------------------------ C20

def _eventi(testo: str) -> list[dict]:
    """Parser minimo: spiega le righe piegate e raccoglie i VEVENT."""
    assert "\r\n" in testo and "\n" not in testo.replace("\r\n", "")
    righe = []
    for r in testo.split("\r\n")[:-1]:
        if r.startswith(" "):
            righe[-1] += r[1:]
        else:
            righe.append(r)
    ev, cur = [], None
    for r in righe:
        if r == "BEGIN:VEVENT":
            cur = {}
        elif r == "END:VEVENT":
            ev.append(cur)
            cur = None
        elif cur is not None:
            k, _, v = r.partition(":")
            cur[k.split(";")[0]] = v
    return ev


def test_ics(pieno, tmp_path):
    a, pid = pieno
    out = esporta.scadenze_ics(a, pid, tmp_path / "s.ics",
                               adesso=datetime(2026, 10, 1, 8, 0, tzinfo=timezone.utc))
    grezzo = out.read_bytes()
    testo = grezzo.decode("utf-8")
    assert testo.startswith("BEGIN:VCALENDAR\r\n") and testo.endswith("END:VCALENDAR\r\n")
    assert all(len(r.encode("utf-8")) <= 75 for r in testo.split("\r\n"))
    ev = _eventi(testo)
    con_data = [c for c in dominio.elenco_compiti(a, "tutor", pid) if c["scadenza"]]
    assert len(ev) == len(con_data) >= 3
    assert {e["UID"] for e in ev} == {c["id"] + "@tutorprova" for c in con_data}
    nuovo = next(e for e in ev if e["SUMMARY"].startswith(r"Compito con\, virgola\; e accènti è"))
    assert nuovo["DTSTART"] == "20261105" and nuovo["DTEND"] == "20261106"
    assert "Fonte: inserito a mano dal tutor" in nuovo["DESCRIPTION"] and "inserita a mano" in nuovo["DESCRIPTION"]
    assert "(tutor e neoassunto)" in nuovo["SUMMARY"]
    titoli_senza_data = [c["titolo"] for c in dominio.elenco_compiti(a, "tutor", pid) if not c["scadenza"]]
    assert titoli_senza_data and not any(any(t in e["SUMMARY"] for t in titoli_senza_data) for e in ev)
    assert not any("Compito eliminato" in e["SUMMARY"] for e in ev)
    # stabilità: due esportazioni producono gli stessi UID
    out2 = esporta.scadenze_ics(a, pid, tmp_path / "s2.ics")
    assert {e["UID"] for e in _eventi(out2.read_bytes().decode("utf-8"))} == {e["UID"] for e in ev}


def test_ics_piegatura_titolo_lungo_con_accenti(archivio, percorso_tutor, tmp_path):
    a, pid = archivio, percorso_tutor["id"]
    lungo = "Perché è così " * 20
    dominio.crea_compito(a, "tutor", pid, {"fase": "avvio", "titolo": lungo.strip(), "proprietario": "tutor",
                                           "scadenza": "2026-11-05"})
    out = esporta.scadenze_ics(a, pid, tmp_path / "l.ics")
    testo = out.read_bytes().decode("utf-8")  # se si spezzasse un carattere multibyte, qui fallirebbe
    assert all(len(r.encode("utf-8")) <= 75 for r in testo.split("\r\n"))
    ev = _eventi(testo)
    assert any(e["SUMMARY"].startswith(lungo.strip()) for e in ev)


# ------------------------------------------------------------------ C21

def test_backup_roundtrip(pieno, tmp_path):
    a, pid = pieno
    prima = esporta.confronto_canonico(a)
    dati = esporta.backup_json(a)
    assert "NON i file" in dati["avvertenza"] and "meta" not in dati["tabelle"]
    for t in ("profilo", "percorso", "compito", "attivita_oraria", "documento", "testo_pagina", "checklist",
              "punto_aperto", "proposta_ai"):
        assert dati["tabelle"][t], f"tabella {t} vuota nel backup"
    dati = json.loads(json.dumps(dati))  # passa davvero dal JSON
    b = Archivio(tmp_path / "b.sqlite3")
    try:
        assert esporta.confronto_canonico(b) != prima
        esporta.ripristina_json(b, dati)
        assert esporta.confronto_canonico(b) == prima
        # su archivio non vuoto: rifiutato, nulla cambia
        with pytest.raises(ErroreDominio, match="non è vuoto"):
            esporta.ripristina_json(b, dati)
        assert esporta.confronto_canonico(b) == prima
    finally:
        b.chiudi()


def test_confronto_canonico_sensibile(pieno):
    a, pid = pieno
    c0 = esporta.confronto_canonico(a)
    assert esporta.confronto_canonico(a) == c0
    a.esegui("UPDATE punto_aperto SET risposta = 'x'")
    assert esporta.confronto_canonico(a) != c0


def test_ripristino_schema_errato_e_transazione(pieno, tmp_path):
    a, pid = pieno
    dati = json.loads(json.dumps(esporta.backup_json(a)))
    b = Archivio(tmp_path / "c.sqlite3")
    try:
        errato = dict(dati, schema="tutorprova.backup/999")
        with pytest.raises(ErroreDominio, match="schema"):
            esporta.ripristina_json(b, errato)
        # backup danneggiato a metà: nessun dato parziale
        guasto = json.loads(json.dumps(dati))
        guasto["tabelle"]["compito"][5]["percorso_id"] = "inesistente"
        with pytest.raises(ErroreDominio, match="annullato"):
            esporta.ripristina_json(b, guasto)
        for t in esporta.TABELLE_BACKUP:
            assert b.riga(f"SELECT COUNT(*) AS n FROM {t}")["n"] == 0, t
        colonna_ignota = json.loads(json.dumps(dati))
        colonna_ignota["tabelle"]["profilo"][0]["x; DROP TABLE profilo"] = 1
        with pytest.raises(ErroreDominio, match="colonne sconosciute"):
            esporta.ripristina_json(b, colonna_ignota)
        with pytest.raises(ErroreDominio):
            esporta.ripristina_json(b, {"qualcosa": 1})
    finally:
        b.chiudi()


def test_backup_copre_tutte_le_tabelle_dello_schema(archivio):
    """C21 (aggiunto dal PM): l'elenco delle tabelle del backup è confrontato con lo schema reale,
    così una tabella aggiunta in futuro e dimenticata nel backup fa fallire il test."""
    from tutorprova import esporta
    reali = {r["name"] for r in archivio.righe(
        "SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%'")} - {"meta"}
    assert set(esporta.TABELLE_BACKUP) == reali
    assert set(esporta.backup_json(archivio)["tabelle"]) == reali


def test_ripristino_rifiuta_valori_e_percorsi_non_validi(pieno, tmp_path):
    """R08 (audit giro 1): un backup con colonne giuste ma valori fuori dominio, o con un percorso di file
    che esce dalla cartella dei documenti, è rifiutato e l'archivio resta vuoto."""
    import copy
    from tutorprova import dominio
    from tutorprova.db import Archivio
    a = pieno[0]
    b = esporta.backup_json(a)
    for nome, guasta in (
        ("stato", lambda d: d["tabelle"]["compito"][0].update(stato_tutor="boh")),
        ("fase", lambda d: d["tabelle"]["compito"][0].update(fase="inventata")),
        ("percorso", lambda d: d["tabelle"]["documento"][0].update(file_interno="documenti/../archivio.sqlite3")),
        ("assoluto", lambda d: d["tabelle"]["documento"][0].update(file_interno="/etc/passwd")),
    ):
        d = copy.deepcopy(b)
        guasta(d)
        vuoto = Archivio(tmp_path / f"vuoto_{nome}.sqlite3")
        with pytest.raises(dominio.ErroreDominio):
            esporta.ripristina_json(vuoto, d)
        assert vuoto.righe("SELECT * FROM compito") == [] and vuoto.righe("SELECT * FROM documento") == []
        vuoto.chiudi()


def test_xlsx_testi_come_formula_restano_testo(archivio, percorso_tutor, tmp_path):
    """R10 (audit giro 1): nessuna cella con un testo dell'utente diventa una formula."""
    import openpyxl
    pid = percorso_tutor["id"]
    for t in ('=HYPERLINK("http://esempio.invalid","clic")', "+1+1", "-2+3", "@SOMMA(A1)"):
        dominio.crea_compito(archivio, "tutor", pid, {"fase": "avvio", "titolo": t, "proprietario": "tutor"})
    dominio.crea_punto(archivio, "tutor", pid, {"domanda": "=1+1"})
    f = esporta.scadenzario_xlsx(archivio, "tutor", pid, tmp_path / "x.xlsx")
    wb = openpyxl.load_workbook(f)
    formule = [(ws.title, c.coordinate) for ws in wb.worksheets for r in ws.iter_rows() for c in r if c.data_type == "f"]
    assert formule == []
    valori = {c.value for ws in wb.worksheets for r in ws.iter_rows() for c in r}
    assert '=HYPERLINK("http://esempio.invalid","clic")' in valori and "=1+1" in valori


def test_g2_02_ripristino_anno_e_checklist_non_validi(pieno, tmp_path):
    """G2-02 (audit giro 2): anno 'xxxx' e obbligatori 'non pertinenti' senza nota non entrano da un backup."""
    import copy
    from tutorprova.db import Archivio
    a = pieno[0]
    b = esporta.backup_json(a)
    casi = {
        "anno": lambda d: d["tabelle"]["percorso"][0].update(anno_scolastico="xxxx"),
        "checklist": lambda d: d["tabelle"]["checklist"].append(
            {"percorso_id": d["tabelle"]["percorso"][0]["id"], "tipo": "registro_peer", "esito": "non_pertinente", "nota": ""}),
        "giorni": lambda d: d["tabelle"]["giorni_servizio"].append(
            {"id": "0f0f0f0f-0000-4000-8000-0000000000a1", "percorso_id": d["tabelle"]["percorso"][0]["id"],
             "mese": "2019-05", "giorni_servizio": 20, "giorni_didattici": 10, "rev": 1,
             "aggiornato_il": "2026-10-01T10:00:00+00:00"}),  # audit giro 5: solo il mese è sbagliato
        "avvio": lambda d: d["tabelle"]["percorso"][0].update(avvio_completato=1),
    }
    for nome, guasta in casi.items():
        d = copy.deepcopy(b)
        guasta(d)
        vuoto = Archivio(tmp_path / f"v_{nome}.sqlite3")
        with pytest.raises(dominio.ErroreDominio) as e:
            esporta.ripristina_json(vuoto, d)
        if nome == "giorni":  # audit giro 5: il rifiuto deve venire dal mese, non da un altro campo guasto
            assert "2019-05" in e.value.messaggio, e.value.messaggio
        assert vuoto.righe("SELECT * FROM percorso") == [], nome
        vuoto.chiudi()


def test_g3_04_ripristino_rifiuta_cio_che_il_programma_non_scriverebbe(pieno, tmp_path):
    """G3-04 (audit giro 3): due percorsi per un neoassunto, percentuale 50,5, data non valida, booleani al posto
    di interi, giorni oltre la durata del mese, id non UUID: niente entra, l'archivio resta vuoto."""
    import copy
    from tutorprova.db import Archivio
    a = pieno[0]
    b = esporta.backup_json(a)
    p0 = b["tabelle"]["percorso"][0]

    def secondo_percorso_neo(d):
        d["tabelle"]["profilo"][0]["ruolo"] = "neoassunto"
        altro = dict(d["tabelle"]["percorso"][0], id="7d0d1f4e-1c2b-4a3d-9e8f-0123456789ab")
        d["tabelle"]["percorso"].append(altro)

    def id_non_uuid(d):  # stesso id cambiato ovunque: nessun riferimento rotto, solo l'id non è un UUID4
        for g, righe in d["tabelle"].items():
            for x in righe:
                if x.get("percorso_id") == p0["id"]:
                    x["percorso_id"] = "../x"
        d["tabelle"]["percorso"][0]["id"] = "../x"

    casi = {
        "neoassunto con due percorsi": secondo_percorso_neo,
        "percentuale 50,5": lambda d: d["tabelle"]["percorso"][0].update(percentuale_orario=50.5),
        "data non valida": lambda d: d["tabelle"]["percorso"][0].update(data_presa_servizio="non-data"),
        "booleano": lambda d: d["tabelle"]["percorso"][0].update(avvio_completato=True),
        "id non uuid": id_non_uuid,
        "febbraio 30": lambda d: d["tabelle"]["giorni_servizio"].append(
            {"id": "0f0f0f0f-0000-4000-8000-0000000000a2", "percorso_id": p0["id"], "mese": "2027-02",
             "giorni_servizio": 30, "giorni_didattici": 10, "eliminato": 0, "rev": 1,
             "aggiornato_il": "2026-10-01T10:00:00+00:00"}),  # audit giro 5: solo i 30 giorni sono sbagliati
        "ore booleane": lambda d: d["tabelle"]["attivita_oraria"][0].update(ore=True),
    }
    for nome, guasta in casi.items():
        d = copy.deepcopy(b)
        guasta(d)
        vuoto = Archivio(tmp_path / f"v3_{len(nome)}_{nome[:4]}.sqlite3")
        with pytest.raises(dominio.ErroreDominio) as e:
            esporta.ripristina_json(vuoto, d)
        if nome == "febbraio 30":  # audit giro 5: il rifiuto deve venire dai giorni del mese
            assert "2027-02" in e.value.messaggio, e.value.messaggio
        assert vuoto.righe("SELECT * FROM percorso") == [], nome
        vuoto.chiudi()
