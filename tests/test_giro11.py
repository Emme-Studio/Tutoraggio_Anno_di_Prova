"""Regressioni dell'audit giro 11: chiusura dell'archivio rispetto alle operazioni dell'assistente (ogni archivio
prodotto da operazioni ammesse supera il controllo d'integrità e si ripristina identico), struttura delle proposte per
tipo, date limite nel calendario, campi del piano, esito veritiero della chiave.

Ogni test è stato eseguito sul commit 2d5fbbd (codice di c683050) prima della correzione e lì falliva per la ragione
descritta nel suo commento, salvo quelli dichiarati protettivi (vedi LAVORI/AUDIT/giro11/RIMEDIAZIONE.md)."""

import copy
import json

import pytest

from tutorprova import config, documenti, dominio, esporta
from tutorprova.ai import chiavi, coordinatore, ponte, proposte, servizi
from tutorprova.db import Archivio
from tutorprova.dominio import ErroreDominio
from tutorprova.server import create_app

H = {"X-TutorProva": "1"}


@pytest.fixture
def ai_ponte(cartella_dati):
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte", "ai_privacy_ok": {"ponte": True}})


def _vuoto(a):
    return all(not a.riga(f"SELECT 1 AS x FROM {t} LIMIT 1") for t in esporta.TABELLE_BACKUP)


def verifica_chiusura(a, tmp_path, nome="rt"):
    """Proprietà di chiusura (I10): archivio valido e backup che si ripristina identico."""
    assert dominio.valida_integrita(a) == []
    copia = Archivio(tmp_path / f"{nome}.sqlite3")
    try:
        esporta.ripristina_json(copia, json.loads(json.dumps(esporta.backup_json(a))))
        assert esporta.confronto_canonico(copia) == esporta.confronto_canonico(a)
    finally:
        copia.chiudi()


def _documento(a, pid, tmp_path):
    f = tmp_path / "ptof.txt"
    f.write_text("Il bilancio iniziale si consegna entro il 31 ottobre 2026 in segreteria.", encoding="utf-8")
    return documenti.carica_documento(a, "tutor", pid, "ptof", f)


def _importa_tutto(a, pid, did):
    """Una proposta per ogni forma: nuovo compito con citazione trovata, risposta documentale, punto aperto, piano."""
    cid = a.riga("SELECT id FROM compito WHERE percorso_id = ? AND creato_da = 'tutor' LIMIT 1", (pid,))["id"]
    cit = {"documento_id": did, "pagina": 1, "testo": "si consegna entro il 31 ottobre 2026"}
    ponte.importa(a, "tutor", pid, "estrattore_scadenze", json.dumps({"compiti": [
        {"titolo": "Consegnare il bilancio", "descrizione": "In segreteria", "proprietario": "neoassunto",
         "fase": "avvio", "scadenza": "2026-10-31", "consegna_a": "segreteria", "citazione": cit},
        {"titolo": "Leggere il PTOF", "descrizione": "", "proprietario": "neoassunto", "fase": "avvio",
         "scadenza": None, "consegna_a": "", "citazione": cit}],
        "non_trovato": [], "pagine_lette": [1]}))
    ponte.importa(a, "tutor", pid, "lettore_documenti", json.dumps(
        {"risposta": "Entro il 31 ottobre.", "citazioni": [cit], "non_riscontrato": ""}))
    ponte.importa(a, "tutor", pid, "pianificatore", json.dumps({
        "piano": [{"compito_id": cid, "nota": "Da fare subito"}],
        "punti_aperti": [{"domanda": "Chi firma?", "cosa_dicono_documenti": "", "a_chi_chiedere": "Segreteria"},
                         {"domanda": "Dove si consegna?", "cosa_dicono_documenti": "", "a_chi_chiedere": ""}]}))
    return {p["tipo"] + ("_piano" if "piano" in p["contenuto"] else ""): p for p in proposte.elenco(a, pid)} | {
        "tutte": proposte.elenco(a, pid)}


# ---------------------------------------------------------------- G11-01: chiusura dopo ogni operazione dell'assistente

def test_g11_01_chiusura_dopo_ogni_operazione_ammessa(ai_ponte, archivio, percorso_tutor, tmp_path, monkeypatch):
    """Composizione (I10): dopo importazioni dai tre subagenti, approvazioni con e senza modifiche di ogni tipo,
    un rifiuto e un'esecuzione del coordinatore, l'archivio è valido e il backup si ripristina identico."""
    pid = percorso_tutor["id"]
    did = _documento(archivio, pid, tmp_path)["id"]
    _importa_tutto(archivio, pid, did)
    verifica_chiusura(archivio, tmp_path, "dopo_importazione")
    tutte = proposte.elenco(archivio, pid, "in_attesa")
    compiti = [p for p in tutte if p["tipo"] == "nuovo_compito"]
    punti = [p for p in tutte if p["tipo"] == "punto_aperto"]
    risposte = [p for p in tutte if p["tipo"] == "risposta"]
    proposte.approva(archivio, "tutor", compiti[0]["id"], {"conferma_data_documentale": True})
    proposte.approva(archivio, "tutor", compiti[1]["id"], {"titolo": "Leggere il PTOF e il regolamento",
                                                          "descrizione": None, "scadenza": "2026-11-15"})
    proposte.approva(archivio, "tutor", punti[0]["id"], {"a_chi_chiedere": "Dirigente"})
    proposte.approva(archivio, "tutor", punti[1]["id"])
    proposte.approva(archivio, "tutor", risposte[0]["id"])
    proposte.rifiuta(archivio, risposte[1]["id"])
    verifica_chiusura(archivio, tmp_path, "dopo_decisioni")
    config.scrivi_impostazioni({"ai_servizio": "ollama", "ai_privacy_ok": {"ollama": True}})
    risposte_modello = iter([
        json.dumps({"passi": [{"subagente": "lettore_documenti", "istruzione": "Rispondi", "documenti": [did]}]}),
        json.dumps({"risposta": "Entro ottobre.", "citazioni": [{"documento_id": did, "pagina": 1,
                                                               "testo": "entro il 31 ottobre 2026"}],
                    "non_riscontrato": "", "extra": {"x": 1}})])
    monkeypatch.setattr(servizi, "chiama", lambda *a, **k: next(risposte_modello))
    ris = coordinatore.esegui(archivio, "tutor", pid, "Quando si consegna il bilancio?", [did])
    assert ris["errori"] == [] and len(ris["proposte"]) == 1
    verifica_chiusura(archivio, tmp_path, "dopo_coordinatore")


@pytest.mark.parametrize("tipo,modifiche", [
    ("nuovo_compito", {"estraneo": "\x01"}),
    ("nuovo_compito", {"estraneo": "valore qualunque"}),
    ("nuovo_compito", {"citazione_falsa": {"documento_id": []}}),
    ("punto_aperto", {"estraneo": 1}),
    ("risposta", {"risposta": "testo cambiato"}),
    ("risposta", {"piano": [None]}),
])
def test_g11_01_approvazione_con_campi_non_modificabili(ai_ponte, archivio, percorso_tutor, tmp_path, tipo, modifiche):
    """Sul commit 2d5fbbd l'approvazione con un campo estraneo era accettata, il campo entrava nel contenuto salvato
    e il backup successivo non si ripristinava più («proposta …: dati persistenti non validi")."""
    pid = percorso_tutor["id"]
    did = _documento(archivio, pid, tmp_path)["id"]
    _importa_tutto(archivio, pid, did)
    p = next(x for x in proposte.elenco(archivio, pid, "in_attesa") if x["tipo"] == tipo)
    prima = esporta.confronto_canonico(archivio)
    with pytest.raises(ErroreDominio):
        proposte.approva(archivio, "tutor", p["id"], modifiche)
    assert esporta.confronto_canonico(archivio) == prima
    verifica_chiusura(archivio, tmp_path)


# ---------------------------------------------------------------- G11-02: struttura delle proposte per tipo

@pytest.fixture
def backup_proposte(ai_ponte, archivio, percorso_tutor, tmp_path):
    pid = percorso_tutor["id"]
    did = _documento(archivio, pid, tmp_path)["id"]
    _importa_tutto(archivio, pid, did)
    return esporta.backup_json(archivio)


def _modifica(tipo_cerca, trasforma, campo="contenuto"):
    def f(b):
        for p in b["tabelle"]["proposta_ai"]:
            c = json.loads(p["contenuto"])
            if p["tipo"] == tipo_cerca[0] and (tipo_cerca[1] is None or tipo_cerca[1] in c):
                if campo == "contenuto":
                    trasforma(c)
                    p["contenuto"] = json.dumps(c)
                else:
                    trasforma(p)
                return
        raise AssertionError(f"proposta {tipo_cerca} assente")
    return f


def _casi_tipo():
    piano, nc, pa, ri = ("risposta", "piano"), ("nuovo_compito", None), ("punto_aperto", None), ("risposta",
                                                                                                 "citazioni")
    cid = "0f8fad5b-d9cb-469f-a165-70867728950e"
    casi = [
        ("piano [null]", _modifica(piano, lambda c: c.update(piano=[None]))),
        ("piano testo", _modifica(piano, lambda c: c.update(piano="x"))),
        ("piano senza compito", _modifica(piano, lambda c: c.update(piano=[{"nota": "x"}]))),
        ("piano compito numero", _modifica(piano, lambda c: c.update(piano=[{"compito_id": 5, "nota": "x"}]))),
        ("piano compito non uuid", _modifica(piano, lambda c: c.update(piano=[{"compito_id": "../x", "nota": "x"}]))),
        ("piano nota lista", _modifica(piano, lambda c: c.update(piano=[{"compito_id": cid, "nota": []}]))),
        ("piano campo estraneo", _modifica(piano, lambda c: c.update(
            piano=[{"compito_id": cid, "nota": "x", "extra": {"a": 1}}]))),
        ("risposta numero", _modifica(ri, lambda c: c.update(risposta=5))),
        ("non_riscontrato lista", _modifica(ri, lambda c: c.update(non_riscontrato=[]))),
        ("compito titolo numero", _modifica(nc, lambda c: c.update(titolo=5))),
        ("compito scadenza lista", _modifica(nc, lambda c: c.update(scadenza=[]))),
        ("compito campo estraneo", _modifica(nc, lambda c: c.update(estraneo="x"))),
        ("punto domanda oggetto", _modifica(pa, lambda c: c.update(domanda={"a": 1}))),
        ("punto campo estraneo", _modifica(pa, lambda c: c.update(segreto="x"))),
        ("nota_verifica lista", _modifica(nc, lambda c: c.update(nota_verifica=[1]))),
        ("trovata senza citazione", _modifica(nc, lambda p: p.update(citazione=None), campo="riga")),
        ("tipo e forma incoerenti", _modifica(pa, lambda c: c.update(piano=[]))),
    ]
    return casi


def test_g11_02_ripristino_rifiuta_proposte_che_l_interfaccia_non_sa_mostrare(backup_proposte, tmp_path):
    """Sul commit 2d5fbbd erano ripristinati (valida_integrita: []) un piano con elementi null (l'interfaccia legge
    x.nota), elementi senza compito o con tipi errati, risposte non testuali, campi estranei, una proposta «trovata»
    senza citazione (l'interfaccia la mostra come «Citazione trovata a pagina undefined»)."""
    difetti = []
    for i, (nome, guasta) in enumerate(_casi_tipo()):
        b = copy.deepcopy(backup_proposte)
        guasta(b)
        a = Archivio(tmp_path / f"r{i}.sqlite3")
        try:
            esporta.ripristina_json(a, b)
            esito = "accettato"
        except ErroreDominio:
            esito = "rifiutato"
        except Exception as e:  # noqa: BLE001
            esito = f"imprevisto {type(e).__name__}"
        if esito != "rifiutato" or not _vuoto(a):
            difetti.append((nome, esito))
        a.chiudi()
    assert difetti == [], difetti


def test_g11_02_backup_delle_proposte_valido_si_ripristina(backup_proposte, tmp_path):
    """Protettivo: le proposte di ogni forma prodotte dal programma si ripristinano."""
    a = Archivio(tmp_path / "ok.sqlite3")
    esporta.ripristina_json(a, copy.deepcopy(backup_proposte))
    assert dominio.valida_integrita(a) == []
    a.chiudi()


# ---------------------------------------------------------------- G11-03: calendario con una data limite

def test_g11_03_calendario_con_scadenza_al_31_12_9999(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Sul commit 2d5fbbd: OverflowError (date value out of range) nel calcolo di DTEND, e nessun calendario. Per
    la RFC 5545 (§3.6.1) un evento con DTSTART di tipo data senza DTEND dura un giorno."""
    pid = percorso_tutor["id"]
    dominio.crea_compito(archivio, "tutor", pid, {"fase": "avvio", "titolo": "Limite", "proprietario": "tutor",
                                                  "scadenza": "9999-12-31"})
    f = esporta.scadenze_ics(archivio, pid, tmp_path / "c.ics")
    testo = f.read_text(encoding="utf-8")
    blocco = next(e for e in testo.split("BEGIN:VEVENT") if "Limite" in e)
    assert "DTSTART;VALUE=DATE:99991231" in blocco and "DTEND" not in blocco


def test_g11_03_anni_sotto_il_mille_a_otto_cifre(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Stessa forma (§4.2), trovata cercando: strftime('%Y') non completa a quattro cifre gli anni sotto il 1000 su
    Linux («0001-01-01» → «10101»): data ICS non valida."""
    pid = percorso_tutor["id"]
    dominio.crea_compito(archivio, "tutor", pid, {"fase": "avvio", "titolo": "Antico", "proprietario": "tutor",
                                                  "scadenza": "0001-01-01"})
    testo = esporta.scadenze_ics(archivio, pid, tmp_path / "c.ics").read_text(encoding="utf-8")
    blocco = next(e for e in testo.split("BEGIN:VEVENT") if "Antico" in e)
    assert "DTSTART;VALUE=DATE:00010101" in blocco and "DTEND;VALUE=DATE:00010102" in blocco


def test_g11_03_eventi_ordinari_con_dtend(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Protettivo: per le altre date DTEND resta (giorno dopo, esclusivo)."""
    pid = percorso_tutor["id"]
    dominio.crea_compito(archivio, "tutor", pid, {"fase": "avvio", "titolo": "Ordinario", "proprietario": "tutor",
                                                  "scadenza": "2026-12-31"})
    testo = esporta.scadenze_ics(archivio, pid, tmp_path / "c.ics").read_text(encoding="utf-8")
    blocco = next(e for e in testo.split("BEGIN:VEVENT") if "Ordinario" in e)
    assert "DTSTART;VALUE=DATE:20261231" in blocco and "DTEND;VALUE=DATE:20270101" in blocco


# ---------------------------------------------------------------- G11-04: campi del piano

def test_g11_04_campi_estranei_del_piano_non_salvati(ai_ponte, archivio, percorso_tutor):
    """Sul commit 2d5fbbd l'elemento del piano conservava il campo «extra» inviato dal modello."""
    pid = percorso_tutor["id"]
    cid = archivio.riga("SELECT id FROM compito WHERE percorso_id = ? LIMIT 1", (pid,))["id"]
    ris = ponte.importa(archivio, "tutor", pid, "pianificatore", json.dumps(
        {"piano": [{"compito_id": cid, "nota": "Test", "extra": {"a": "persistente"}}], "punti_aperti": []}))
    assert ris["proposte"][0]["contenuto"]["piano"] == [{"compito_id": cid, "nota": "Test"}]


def test_g11_04_risposta_documentale_senza_campi_estranei(ai_ponte, archivio, percorso_tutor, tmp_path):
    """Stessa forma (§4.2): la risposta del lettore conserva solo risposta, citazioni e non riscontrato."""
    pid = percorso_tutor["id"]
    did = _documento(archivio, pid, tmp_path)["id"]
    ris = ponte.importa(archivio, "tutor", pid, "lettore_documenti", json.dumps(
        {"risposta": "Entro ottobre.", "citazioni": [{"documento_id": did, "pagina": 1, "testo": "entro il 31 ottobre",
                                                     "colore": "rosso"}], "non_riscontrato": "", "extra": 1}))
    c = ris["proposte"][0]["contenuto"]
    assert set(c) <= {"risposta", "citazioni", "non_riscontrato", "nota_verifica"}
    assert set(c["citazioni"][0]) == {"documento_id", "pagina", "testo"}


# ---------------------------------------------------------------- G11-05: esito veritiero della chiave

def test_g11_05_chiave_per_servizio_senza_chiave_non_dichiarata_presente(tmp_path, cartella_dati):
    """Sul commit 2d5fbbd POST /api/chiavi/ollama rispondeva presente=true, mentre nessuna chiave era salvata."""
    chiavi._SESSIONE.clear()
    a = Archivio(tmp_path / "a.sqlite3")
    c = create_app(a).test_client()
    c.post("/api/profilo", json={"ruolo": "tutor", "nome": "T"}, headers=H)
    r = c.post("/api/chiavi/ollama", json={"chiave": "k"}, headers=H)
    j = r.get_json()
    assert j["presente"] is (chiavi.leggi_chiave("ollama") is not None) and j["presente"] is False
    a.chiudi()


def test_g11_02_crea_rifiuta_campi_non_previsti(cartella_dati, archivio, percorso_tutor):
    """La stessa regola per tipo vale alla creazione: sul commit 2d5fbbd crea salvava un contenuto con campi non previsti
    (per esempio la citazione dentro il contenuto, o un campo qualunque)."""
    pid = percorso_tutor["id"]
    for contenuto in ({"titolo": "X", "proprietario": "tutor", "fase": "avvio", "scadenza": None, "extra": 1},
                      {"domanda": "Chi?", "piano": []}):
        tipo = "nuovo_compito" if "titolo" in contenuto else "punto_aperto"
        with pytest.raises(ErroreDominio, match="non previsti"):
            proposte.crea(archivio, pid, "pianificatore", tipo, contenuto, None)
    assert archivio.riga("SELECT 1 AS x FROM proposta_ai") is None
