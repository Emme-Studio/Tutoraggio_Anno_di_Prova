"""Rotte HTTP con il client di test Flask: C05, C06, C09, C13, C30 e le rotte di contorno."""

import io
import json
import time

import pytest

from tutorprova import dominio
from tutorprova.ai import chiavi
from tutorprova.db import Archivio
from tutorprova.server import create_app

H = {"X-TutorProva": "1"}


@pytest.fixture(autouse=True)
def _senza_chiavi_di_sessione():
    chiavi._SESSIONE.clear()
    yield
    chiavi._SESSIONE.clear()


def _nuova_app(tmp_path, nome="a"):
    a = Archivio(tmp_path / f"{nome}.sqlite3")
    return create_app(a), a


@pytest.fixture
def ctx(tmp_path, cartella_dati):
    app, a = _nuova_app(tmp_path)
    yield app.test_client(), a, app
    a.chiudi()


def _avvia(c, ruolo, **extra):
    """Profilo + percorso tramite HTTP. Ritorna l'id del percorso."""
    r = c.post("/api/profilo", json={"ruolo": ruolo, "nome": "Prova " + ruolo}, headers=H)
    assert r.status_code == 200, r.get_json()
    dati = {"anno_scolastico": "2026/27", "tipo_posto": "comune", "data_presa_servizio": "2026-09-01",
            "nome_tutor": "T", "nome_neoassunto": "N", **extra}
    r = c.post("/api/percorsi", json=dati, headers=H)
    assert r.status_code == 201, r.get_json()
    return r.get_json()["id"]


def _compiti(c, pid):
    return c.get(f"/api/percorsi/{pid}/compiti").get_json()


# ---------------------------------------------------------------- stato e profilo

def test_stato_iniziale_e_profilo(ctx):
    c, _, _ = ctx
    s = c.get("/api/stato").get_json()
    assert s["profilo"] is None and s["percorsi"] == [] and s["app"] and s["versione"]
    assert s["impostazioni"]["ai_attiva"] is False  # C28: spento di default
    pid = _avvia(c, "tutor")
    s = c.get("/api/stato").get_json()
    assert s["profilo"]["ruolo"] == "tutor" and s["percorsi"][0]["id"] == pid
    r = c.post("/api/profilo", json={"ruolo": "neoassunto", "nome": "X"}, headers=H)
    assert r.status_code == 409 and "non si può cambiare" in r.get_json()["errore"]


def test_senza_profilo_messaggio_chiaro(ctx):
    c, _, _ = ctx
    r = c.get("/api/percorsi")
    assert r.status_code == 409 and "primo avvio" in r.get_json()["errore"]


# ---------------------------------------------------------------- C05

def test_stato_non_consentito(ctx):
    """C05 (I3): un cambio di stato non consentito è rifiutato con messaggio, a livello HTTP."""
    c, _, _ = ctx
    pid = _avvia(c, "neoassunto")
    altrui = next(t for t in _compiti(c, pid) if t["proprietario"] == "tutor")
    assert altrui["puo_cambiare_stato"] is False and altrui["motivo_stato"]
    r = c.post(f"/api/compiti/{altrui['id']}/stato", json={"stato": "fatto"}, headers=H)
    assert r.status_code == 403
    assert "spetta al tutor" in r.get_json()["errore"]
    dopo = next(t for t in _compiti(c, pid) if t["id"] == altrui["id"])
    assert dopo["stato_tutor"] == "da_fare" and dopo["stato_neoassunto"] == "da_fare"
    # un compito proprio invece passa
    proprio = next(t for t in _compiti(c, pid) if t["proprietario"] == "neoassunto")
    r = c.post(f"/api/compiti/{proprio['id']}/stato", json={"stato": "in_corso"}, headers=H)
    assert r.status_code == 200 and r.get_json()["stato_neoassunto"] == "in_corso"


# ---------------------------------------------------------------- C06

def test_definizione_altrui(ctx):
    """C06 (I4): la definizione di un compito creato dall'altro ruolo non si modifica."""
    c, a, _ = ctx
    pid = _avvia(c, "neoassunto")
    t = _compiti(c, pid)[0]
    a.esegui("UPDATE compito SET creato_da = 'tutor' WHERE id = ?", (t["id"],))  # come se arrivasse dal collega
    r = c.patch(f"/api/compiti/{t['id']}", json={"titolo": "Titolo cambiato"}, headers=H)
    assert r.status_code == 403
    assert "definito dal tutor" in r.get_json()["errore"]
    assert next(x for x in _compiti(c, pid) if x["id"] == t["id"])["titolo"] == t["titolo"]
    # e il compito proprio si modifica
    nuovo = c.post(f"/api/percorsi/{pid}/compiti", json={"titolo": "Mio", "fase": "avvio",
                                                         "proprietario": "neoassunto"}, headers=H)
    assert nuovo.status_code == 201
    r = c.patch(f"/api/compiti/{nuovo.get_json()['id']}", json={"titolo": "Mio 2"}, headers=H)
    assert r.status_code == 200 and r.get_json()["titolo"] == "Mio 2"


def test_validazione_compito_in_chiaro(ctx):
    c, _, _ = ctx
    pid = _avvia(c, "tutor")
    r = c.post(f"/api/percorsi/{pid}/compiti", json={"titolo": " ", "fase": "avvio", "proprietario": "tutor"},
               headers=H)
    assert r.status_code == 400 and "titolo" in r.get_json()["errore"]


# ---------------------------------------------------------------- C09

def test_ore_altrui(ctx):
    """C09 (I5): attività oraria di categoria altrui rifiutata."""
    c, _, _ = ctx
    pid = _avvia(c, "neoassunto")
    r = c.post(f"/api/percorsi/{pid}/ore", json={"categoria": "peer_to_peer", "data": "2026-10-10", "ore": 2},
               headers=H)
    assert r.status_code == 403 and "registra il tutor" in r.get_json()["errore"]
    assert c.get(f"/api/percorsi/{pid}/ore").get_json()["contatore"]["totale"] == 0
    r = c.post(f"/api/percorsi/{pid}/ore", json={"categoria": "online", "data": "2026-10-10", "ore": 2}, headers=H)
    assert r.status_code == 201
    g = c.get(f"/api/percorsi/{pid}/ore").get_json()
    assert g["contatore"]["totale"] == 2 and g["categorie_del_ruolo"] == ["incontri", "laboratori", "online"]


def test_ore_altrui_lato_tutor(tmp_path, cartella_dati):
    app, a = _nuova_app(tmp_path, "t")
    c = app.test_client()
    pid = _avvia(c, "tutor")
    r = c.post(f"/api/percorsi/{pid}/ore", json={"categoria": "incontri", "data": "2026-10-10", "ore": 1}, headers=H)
    assert r.status_code == 403 and "neoassunto" in r.get_json()["errore"]
    r = c.post(f"/api/percorsi/{pid}/ore", json={"categoria": "peer_to_peer", "data": "2026-10-10", "ore": 1},
               headers=H)
    assert r.status_code == 201
    aid = r.get_json()["id"]
    assert c.delete(f"/api/ore/{aid}", headers=H).status_code == 200
    assert c.get(f"/api/percorsi/{pid}/ore").get_json()["attivita"] == []
    a.chiudi()


# ---------------------------------------------------------------- giorni, punti

def test_giorni_e_punti(ctx):
    c, _, _ = ctx
    pid = _avvia(c, "neoassunto", percentuale_orario=50)
    r = c.put(f"/api/percorsi/{pid}/giorni/2026-09", json={"giorni_servizio": 20, "giorni_didattici": 18},
              headers=H)
    assert r.status_code == 200
    g = c.get(f"/api/percorsi/{pid}/giorni").get_json()
    assert g["servizio"] == 20 and g["soglia_servizio"] == 90 and g["puo_modificare"] is True
    r = c.put(f"/api/percorsi/{pid}/giorni/2026-09", json={"giorni_servizio": 5, "giorni_didattici": 9}, headers=H)
    assert r.status_code == 400 and "non possono superare" in r.get_json()["errore"]
    r = c.post(f"/api/percorsi/{pid}/punti", json={"domanda": "Quando?", "a_chi_chiedere": "DS"}, headers=H)
    assert r.status_code == 201
    pu = r.get_json()
    r = c.patch(f"/api/punti/{pu['id']}", json={"risposta": "Entro ottobre", "stato": "chiuso"}, headers=H)
    assert r.status_code == 200 and r.get_json()["stato"] == "chiuso"
    elenco = c.get(f"/api/percorsi/{pid}/punti").get_json()
    assert elenco[0]["puo_modificare"] is True


def test_giorni_non_del_tutor(tmp_path, cartella_dati):
    app, a = _nuova_app(tmp_path, "t")
    c = app.test_client()
    pid = _avvia(c, "tutor")
    assert c.get(f"/api/percorsi/{pid}/giorni").get_json()["puo_modificare"] is False
    r = c.put(f"/api/percorsi/{pid}/giorni/2026-09", json={"giorni_servizio": 1, "giorni_didattici": 1}, headers=H)
    assert r.status_code == 403 and "neoassunto" in r.get_json()["errore"]
    a.chiudi()


# ---------------------------------------------------------------- C13 e documenti

def _carica(c, pid, tipo, nome="doc.txt", contenuto=b"Contenuto di prova.\n"):
    return c.post(f"/api/percorsi/{pid}/documenti", headers=H, content_type="multipart/form-data",
                  data={"tipo": tipo, "file": (io.BytesIO(contenuto), nome)})


def test_checklist_bloccante(ctx):
    """C13: il primo avvio non si chiude con voci obbligatorie non risolte."""
    c, _, _ = ctx
    pid = _avvia(c, "tutor")
    cl = c.get(f"/api/percorsi/{pid}/checklist").get_json()
    obbligatori = [v for v in cl["voci"] if v["obbligatorio"]]
    assert obbligatori and not cl["completo"] and len(cl["mancanti"]) == len(obbligatori)
    r = c.post(f"/api/percorsi/{pid}/avvio-completato", headers=H)
    assert r.status_code == 409
    assert "Mancano" in r.get_json()["errore"] and obbligatori[0]["nome"] in r.get_json()["errore"]
    # "non disponibile" senza a chi chiederlo: rifiutato in chiaro
    r = c.post(f"/api/percorsi/{pid}/checklist", json={"tipo": obbligatori[0]["tipo"], "esito": "non_disponibile"},
               headers=H)
    assert r.status_code == 400 and "a chi va richiesto" in r.get_json()["errore"]
    # risolvo: la prima con un file, la seconda "non disponibile da richiedere a", le altre non pertinenti
    assert _carica(c, pid, obbligatori[0]["tipo"]).status_code == 201
    r = c.post(f"/api/percorsi/{pid}/checklist",
               json={"tipo": obbligatori[1]["tipo"], "esito": "non_disponibile", "nota": "segreteria"}, headers=H)
    assert r.status_code == 200
    for v in obbligatori[2:]:
        # prima di risolvere l'ultima, il primo avvio resta bloccato
        assert c.post(f"/api/percorsi/{pid}/avvio-completato", headers=H).status_code == 409
        # R05/R06 (audit giro 1): un obbligatorio "non pertinente" senza motivo è rifiutato
        r = c.post(f"/api/percorsi/{pid}/checklist", json={"tipo": v["tipo"], "esito": "non_pertinente"}, headers=H)
        assert r.status_code == 400 and "scrivi il motivo" in r.get_json()["errore"]
        c.post(f"/api/percorsi/{pid}/checklist",
               json={"tipo": v["tipo"], "esito": "non_pertinente", "nota": "la scuola non lo usa"}, headers=H)
    r = c.post(f"/api/percorsi/{pid}/avvio-completato", headers=H)
    assert r.status_code == 200 and r.get_json()["avvio_completato"] == 1
    assert c.get(f"/api/percorsi/{pid}/checklist").get_json()["completo"] is True


def test_documenti_upload_download_elimina(ctx):
    c, _, _ = ctx
    pid = _avvia(c, "tutor")
    contenuto = "Il bilancio va consegnato entro il 31 ottobre.\n".encode()
    r = _carica(c, pid, "decreto_nomina", "decreto.txt", contenuto)
    assert r.status_code == 201
    d = r.get_json()
    assert "file_interno" not in d  # il percorso interno non esce dal server
    assert d["copertura_testo"] == "testo estratto per intero (file di testo senza numeri di pagina)" and d["nome_originale"] == "decreto.txt"
    elenco = c.get(f"/api/percorsi/{pid}/documenti").get_json()
    assert len(elenco) == 1 and elenco[0]["puo_eliminare"] is True
    f = c.get(f"/api/documenti/{d['id']}/file")
    assert f.status_code == 200 and f.data == contenuto
    assert "attachment" in f.headers["Content-Disposition"] and "decreto.txt" in f.headers["Content-Disposition"]
    f.close()  # come fa il browser a download finito; un file ancora aperto su Windows non si può spostare
    # errori leggibili
    assert _carica(c, pid, "tipo_inventato").status_code == 400
    r = _carica(c, pid, "ptof", "malware.exe")
    assert r.status_code == 400 and "non ammesso" in r.get_json()["errore"]
    r = c.post(f"/api/percorsi/{pid}/documenti", headers=H, data={"tipo": "ptof"}, content_type="multipart/form-data")
    assert r.status_code == 400 and "Scegli il file" in r.get_json()["errore"]
    assert c.delete(f"/api/documenti/{d['id']}", headers=H).status_code == 200
    assert c.get(f"/api/percorsi/{pid}/documenti").get_json() == []


# ---------------------------------------------------------------- C30

def test_host_origin(ctx):
    """C30: Host o Origin estranei e POST senza intestazione di sicurezza sono rifiutati."""
    c, _, _ = ctx
    assert c.get("/api/salute").status_code == 200
    r = c.get("/api/stato", base_url="http://evil.example")
    assert r.status_code == 403 and "Host" in r.get_json()["errore"]
    r = c.get("/api/stato", headers={"Origin": "http://evil.example"})
    assert r.status_code == 403 and "Origine" in r.get_json()["errore"]
    r = c.post("/api/profilo", json={"ruolo": "tutor", "nome": "X"}, headers={"Origin": "http://evil.example", **H})
    assert r.status_code == 403
    r = c.post("/api/profilo", json={"ruolo": "tutor", "nome": "X"})  # niente X-TutorProva
    assert r.status_code == 403 and "sicurezza" in r.get_json()["errore"]
    assert c.get("/api/stato").get_json()["profilo"] is None  # nulla è stato scritto dai rifiutati
    # con porta nota: l'origine corretta passa, quella di un altro sito no
    a2 = Archivio(":memory:")
    app2 = create_app(a2, porta=5555)
    c2 = app2.test_client()
    assert c2.get("/api/stato", headers={"Origin": "http://127.0.0.1:5555"}).status_code == 200
    assert c2.get("/api/stato", headers={"Origin": "http://127.0.0.1:6666"}).status_code == 403
    a2.chiudi()


# ---------------------------------------------------------------- esportazioni e backup

def test_download_xlsx_ics_backup_ripristino(tmp_path, cartella_dati):
    app, a = _nuova_app(tmp_path, "x")
    c = app.test_client()
    pid = _avvia(c, "tutor")
    c.post(f"/api/percorsi/{pid}/punti", json={"domanda": "Domanda"}, headers=H)

    r = c.get(f"/api/percorsi/{pid}/esporta/xlsx")
    assert r.status_code == 200
    assert r.headers["Content-Disposition"].startswith("attachment") and ".xlsx" in r.headers["Content-Disposition"]
    assert "spreadsheetml" in r.mimetype
    from openpyxl import load_workbook
    wb = load_workbook(io.BytesIO(r.data))
    assert "Scadenzario" in wb.sheetnames and wb["Scadenzario"].max_row > 5

    r = c.get(f"/api/percorsi/{pid}/esporta/ics")
    assert r.status_code == 200 and r.mimetype == "text/calendar"
    assert ".ics" in r.headers["Content-Disposition"] and r.data.startswith(b"BEGIN:VCALENDAR")

    r = c.get("/api/backup")
    assert r.status_code == 200 and "attachment" in r.headers["Content-Disposition"]
    backup = r.data
    assert json.loads(backup)["schema"].startswith("tutorprova.backup/")

    # ripristino su archivio vuoto (altra installazione)
    app2, a2 = _nuova_app(tmp_path, "y")
    c2 = app2.test_client()
    r = c2.post("/api/ripristina", headers=H, content_type="multipart/form-data",
                data={"file": (io.BytesIO(backup), "b.json")})
    assert r.status_code == 200, r.get_json()
    assert c2.get("/api/stato").get_json()["percorsi"][0]["id"] == pid
    # ripristino su archivio pieno: rifiutato con messaggio
    r = c2.post("/api/ripristina", headers=H, content_type="multipart/form-data",
                data={"file": (io.BytesIO(backup), "b.json")})
    assert r.status_code == 409 and "non è vuoto" in r.get_json()["errore"]
    r = c2.post("/api/ripristina", headers=H, content_type="multipart/form-data",
                data={"file": (io.BytesIO(b"non json"), "b.json")})
    assert r.status_code == 400 and "JSON" in r.get_json()["errore"]
    a.chiudi()
    a2.chiudi()


# ---------------------------------------------------------------- impostazioni e chiavi

def test_chiavi_mai_restituite(ctx):
    c, _, _ = ctx
    segreto = "sk-SEGRETISSIMA-1234567890"
    r = c.post("/api/chiavi/openai", json={"chiave": segreto}, headers=H)
    assert r.status_code == 200 and segreto not in r.get_data(as_text=True)
    g = c.get("/api/chiavi")
    assert g.get_json()["openai"] is True and g.get_json()["anthropic"] is False
    assert segreto not in g.get_data(as_text=True)
    for url in ("/api/stato", "/api/impostazioni"):
        assert segreto not in c.get(url).get_data(as_text=True)
    assert c.post("/api/chiavi/openai", json={"chiave": " "}, headers=H).status_code == 400
    assert c.delete("/api/chiavi/openai", headers=H).get_json()["presente"] is False
    assert c.get("/api/chiavi").get_json()["openai"] is False
    r = c.post("/api/chiavi/inesistente", json={"chiave": "x"}, headers=H)
    assert r.status_code == 400


def test_impostazioni(ctx, cartella_dati):
    c, _, _ = ctx
    assert c.get("/api/impostazioni").get_json()["ai_attiva"] is False
    r = c.post("/api/impostazioni", json={"ai_attiva": True, "ai_servizio": "ollama"}, headers=H)
    assert r.status_code == 200 and r.get_json()["ai_attiva"] is True
    assert c.get("/api/stato").get_json()["impostazioni"]["ai_servizio"] == "ollama"
    for brutto in ({"chiave": "x"}, {"ai_attiva": "si"}, {"ai_servizio": "boh"}, {"ollama_url": "ftp://x"}):
        r = c.post("/api/impostazioni", json=brutto, headers=H)
        assert r.status_code == 400 and r.get_json()["errore"], brutto
    # nessuna chiave su disco in chiaro (C29)
    assert "chiave" not in (cartella_dati / "impostazioni.json").read_text(encoding="utf-8").lower()


# ---------------------------------------------------------------- verifica cartella e scambio

def test_verifica_cartella(ctx, tmp_path):
    c, _, _ = ctx
    ok = c.post("/api/verifica-cartella", json={"cartella": str(tmp_path)}, headers=H).get_json()
    assert ok["ok"] is True and not list(tmp_path.glob(".tutorprova_prova_*"))  # file temporaneo rimosso
    no = c.post("/api/verifica-cartella", json={"cartella": str(tmp_path / "manca")}, headers=H).get_json()
    assert no["ok"] is False and "non esiste" in no["messaggio"]
    f = tmp_path / "file.txt"
    f.write_text("x")
    assert "non è una cartella" in c.post("/api/verifica-cartella", json={"cartella": str(f)}, headers=H).get_json()["messaggio"]
    assert c.post("/api/verifica-cartella", json={"cartella": ""}, headers=H).get_json()["ok"] is False


def test_scambio_sincronizza_e_importa(tmp_path, cartella_dati):
    cart = tmp_path / "condivisa"
    cart.mkdir()
    appt, at = _nuova_app(tmp_path, "t")
    appn, an = _nuova_app(tmp_path, "n")
    ct, cn = appt.test_client(), appn.test_client()
    pid = _avvia(ct, "tutor", cartella_scambio=str(cart))
    # il neoassunto non trova ancora nulla: messaggio chiaro
    cn.post("/api/profilo", json={"ruolo": "neoassunto", "nome": "Neo"}, headers=H)
    r = cn.post("/api/scambio/importa", json={"cartella": str(cart)}, headers=H)
    assert r.status_code == 404 and "non ci sono file" in r.get_json()["errore"]
    # il tutor sincronizza (scrive il suo file)
    r = ct.post(f"/api/percorsi/{pid}/sincronizza", headers=H)
    assert r.status_code == 200 and r.get_json()["ultima"]["ok"] is True
    co = ct.get(f"/api/percorsi/{pid}/condivisione").get_json()
    assert co["attiva"] and co["ultima_scrittura"] and co["ultima_sincronizzazione"]["ok"] is True
    # il neoassunto importa il percorso
    r = cn.post("/api/scambio/importa", json={"cartella": str(cart)}, headers=H)
    assert r.status_code == 201, r.get_json()
    assert r.get_json()["percorso_id"] == pid
    s = cn.get("/api/stato").get_json()
    assert s["percorsi"][0]["id"] == pid and s["percorsi"][0]["puo_modificare_dati"] is False
    assert len(cn.get(f"/api/percorsi/{pid}/compiti").get_json()) == len(ct.get(f"/api/percorsi/{pid}/compiti").get_json())
    # sincronizzazione senza cartella: errore leggibile e registrato
    pid2 = _avvia_secondo(ct)
    r = ct.post(f"/api/percorsi/{pid2}/sincronizza", headers=H)
    assert r.status_code == 409 and "spenta" in r.get_json()["errore"]
    co2 = ct.get(f"/api/percorsi/{pid2}/condivisione").get_json()
    assert co2["attiva"] is False and "spenta" in co2["messaggio"]
    assert co2["ultima_sincronizzazione"]["ok"] is False
    at.chiudi()
    an.chiudi()


def _avvia_secondo(c):
    r = c.post("/api/percorsi", json={"anno_scolastico": "2026/27", "tipo_posto": "sostegno"}, headers=H)
    assert r.status_code == 201
    return r.get_json()["id"]


# ---------------------------------------------------------------- assistente

def test_ai_spento_e_ponte(ctx):
    c, a, _ = ctx
    pid = _avvia(c, "tutor")
    r = c.post(f"/api/percorsi/{pid}/ai/ponte/prepara", json={"subagente": "pianificatore"}, headers=H)
    assert r.status_code == 409 and "spento" in r.get_json()["errore"]
    r = c.post(f"/api/percorsi/{pid}/ai/esegui", json={"richiesta": "ciao", "servizio_atteso": "openai"}, headers=H)
    assert r.status_code == 409 and "spento" in r.get_json()["errore"]
    c.post("/api/impostazioni", json={"ai_attiva": True, "ai_servizio": "ponte"}, headers=H)
    # G3-08 (audit giro 3): anche il ponte chiede prima la conferma dell'avviso privacy, solo come booleano
    r = c.post(f"/api/percorsi/{pid}/ai/ponte/prepara", json={"subagente": "pianificatore"}, headers=H)
    assert r.status_code == 409 and "privacy" in r.get_json()["errore"]
    for cattivo in ("false", "true", 1, None):
        r = c.post("/api/impostazioni", json={"ai_privacy_ok": {"ponte": cattivo}}, headers=H)
        assert r.status_code == 400, cattivo
    r = c.post("/api/impostazioni", json={"ai_privacy_ok": {"servizio_inventato": True}}, headers=H)
    assert r.status_code == 400
    c.post("/api/impostazioni", json={"ai_privacy_ok": {"ponte": True}}, headers=H)
    r = c.post(f"/api/percorsi/{pid}/ai/ponte/prepara", json={"subagente": "pianificatore"}, headers=H)
    assert r.status_code == 200 and "SCHEMA JSON" in r.get_json()["messaggio"]
    r = c.post(f"/api/percorsi/{pid}/ai/ponte/importa", json={"subagente": "pianificatore", "testo": "{rotto"},
               headers=H)
    assert r.status_code == 400 and r.get_json()["errore"]
    risposta = {"piano": [], "punti_aperti": [{"domanda": "Entro quando il registro?",
                                               "cosa_dicono_documenti": "Non letto", "a_chi_chiedere": "DS"}]}
    r = c.post(f"/api/percorsi/{pid}/ai/ponte/importa",
               json={"subagente": "pianificatore", "testo": "```json\n" + json.dumps(risposta) + "\n```"}, headers=H)
    assert r.status_code == 200 and len(r.get_json()["proposte"]) == 1
    # C22: nulla è dato finché non si approva
    assert c.get(f"/api/percorsi/{pid}/punti").get_json() == []
    prop = c.get(f"/api/percorsi/{pid}/ai/proposte?stato=in_attesa").get_json()
    assert len(prop) == 1 and prop[0]["tipo"] == "punto_aperto"
    r = c.post(f"/api/proposte/{prop[0]['id']}/approva", json={"modifiche": {"domanda": "Domanda corretta?"}},
               headers=H)
    assert r.status_code == 200 and r.get_json()["creato"]["domanda"] == "Domanda corretta?"
    assert len(c.get(f"/api/percorsi/{pid}/punti").get_json()) == 1
    r = c.post(f"/api/proposte/{prop[0]['id']}/rifiuta", headers=H)
    assert r.status_code == 409 and "una volta sola" in r.get_json()["errore"]


def test_ai_proposta_con_citazione_verificata(ctx):
    c, _, _ = ctx
    pid = _avvia(c, "tutor")
    c.post("/api/impostazioni", json={"ai_attiva": True, "ai_servizio": "ponte"}, headers=H)
    doc = _carica(c, pid, "decreto_nomina", "decreto.txt", b"Il bilancio iniziale va consegnato entro il 31 ottobre 2026.").get_json()
    cit = {"documento_id": doc["id"], "pagina": 1, "testo": "va consegnato entro il 31 ottobre 2026"}
    sbagliata = {"documento_id": doc["id"], "pagina": 1, "testo": "frase che nel documento non compare affatto"}

    def compito(titolo, citazione):
        return {"titolo": titolo, "descrizione": "", "proprietario": "neoassunto", "fase": "bilancio_patto",
                "scadenza": "2026-10-31", "consegna_a": "", "citazione": citazione}
    risposta = {"compiti": [compito("Bilancio", cit), compito("Inventato", sbagliata)], "non_trovato": [],
                "pagine_lette": [1]}
    r = c.post(f"/api/percorsi/{pid}/ai/ponte/importa",
               json={"subagente": "estrattore_scadenze", "testo": json.dumps(risposta)}, headers=H)
    assert r.status_code == 200, r.get_json()
    prop = c.get(f"/api/percorsi/{pid}/ai/proposte").get_json()
    esiti = {p["contenuto"]["titolo"]: p["verifica_citazione"] for p in prop}
    assert esiti == {"Bilancio": "trovata", "Inventato": "non_trovata"}
    assert prop[0]["citazione"]["documento_nome"] == "decreto.txt"


# ---------------------------------------------------------------- uscita ed errori

def test_esci(ctx):
    c, _, app = ctx
    r = c.post("/api/esci", headers=H)
    assert r.status_code == 501 and "chiudi" in r.get_json()["errore"]
    chiamate = []
    app.config["ARRESTO"] = lambda: chiamate.append(1)
    r = c.post("/api/esci", headers=H)
    assert r.status_code == 200 and chiamate == [1]


def test_errore_imprevisto_senza_stack(ctx, monkeypatch, cartella_dati):
    c, _, _ = ctx

    def rotto(a):
        raise RuntimeError("DETTAGLIO-INTERNO-SEGRETO")
    monkeypatch.setattr(dominio, "elenco_percorsi", rotto)
    r = c.get("/api/stato")
    assert r.status_code == 500
    testo = r.get_data(as_text=True)
    assert "DETTAGLIO-INTERNO-SEGRETO" not in testo and "Traceback" not in testo and "imprevisto" in testo
    registro = (cartella_dati / "registro.log").read_text(encoding="utf-8")
    # G7-03 (audit giro 7, D-039): nel registro il tipo dell'errore e i punti del codice, non il testo dell'eccezione
    # (che può contenere una chiave API); prima questo test esigeva il testo nel registro
    assert "DETTAGLIO-INTERNO-SEGRETO" not in registro
    assert "RuntimeError" in registro and "in rotto" in registro and "/api/stato" in registro


def test_g7_03_chiave_mai_nel_registro_ne_nella_risposta(ctx, monkeypatch, cartella_dati):
    """G7-03 (audit giro 7): un'eccezione imprevista il cui testo contiene un'intestazione con la chiave (come quella
    della libreria HTTP) non porta la chiave né nel registro né nella risposta. Sul commit beec6d5 il gestore degli
    errori scriveva «{type}: {testo}» e il traceback completo nel registro."""
    c, _, _ = ctx
    pid = _avvia(c, "tutor")

    def rotto(*a, **k):
        raise ValueError("Invalid header value b'Bearer CHIAVE_FITTIZIA_RICONOSCIBILE'")
    monkeypatch.setattr(dominio, "elenco_compiti", rotto)
    r = c.get(f"/api/percorsi/{pid}/compiti")
    assert r.status_code == 500 and "CHIAVE_FITTIZIA_RICONOSCIBILE" not in r.get_data(as_text=True)
    registro = (cartella_dati / "registro.log").read_text(encoding="utf-8")
    assert "CHIAVE_FITTIZIA_RICONOSCIBILE" not in registro and "ValueError" in registro


def test_g7_05_tipi_json_inattesi_mai_errore_imprevisto(ctx):
    """G7-05 (audit giro 7), esteso a tutti gli ingressi: per ogni rotta che riceve dati e per ogni campo che il
    programma legge, valori di tipo inatteso (lista, oggetto, null, booleano, numero) danno un errore leggibile,
    mai un errore imprevisto (500). Sul commit beec6d5 ne davano uno: tipo della checklist, nome del subagente, testi
    del compito, fase e tipo di documento, anno scolastico, cartella di scambio, domanda di un punto aperto.
    G8-03 (audit giro 8): ogni rotta riceve identificativi veri del suo tipo (una proposta nuova per ogni richiesta
    di approvazione o rifiuto), i campi anche dentro «modifiche», e alla fine si verifica la proprietà, non solo il
    sintomo: l'archivio supera valida_integrita (nessun dato non valido accettato con un 200)."""
    import re as _re
    from pathlib import Path as _P
    from tutorprova.ai import proposte as _prop
    c, a, app = ctx
    pid = _avvia(c, "tutor")
    c.post("/api/impostazioni", json={"ai_attiva": True, "ai_privacy_ok": {"openai": True, "gemini": True,
                                                                           "anthropic": True, "ollama": True}},
           headers=H)
    cid = _compiti(c, pid)[0]["id"]
    aid = c.post(f"/api/percorsi/{pid}/ore", json={"categoria": "peer_to_peer", "data": "2026-10-05", "ore": 1},
                 headers=H).get_json()["id"]
    punto = c.post(f"/api/percorsi/{pid}/punti", json={"domanda": "Chi firma?"}, headers=H).get_json()["id"]
    did = _carica(c, pid, "ptof", "ptof.txt", b"Testo del PTOF per la prova dei tipi.").get_json()["id"]

    def proposta_nuova():
        return _prop.crea(a, pid, "estrattore_scadenze", "nuovo_compito",
                          {"fase": "avvio", "titolo": "Proposta di prova", "proprietario": "tutor",
                           "scadenza": "2026-11-30"}, None)["id"]

    radice = _P(__file__).resolve().parents[1] / "tutorprova"
    rotte_src = (radice / "rotte.py").read_text(encoding="utf-8")
    altri = "".join((radice / f).read_text(encoding="utf-8") for f in ("dominio.py", "scambio.py", "ai/proposte.py"))
    campi = (set(_re.findall(r'd(?:\.get\(|\[)"(\w+)"', rotte_src))
             | set(_re.findall(r'(?:dati|d|out|nuovi|modifiche|contenuto)(?:\.get\(|\[)"(\w+)"', altri))
             | set(_re.findall(r'"(\w+)"', "".join(_re.findall(r'CAMPI\w* = \(([^)]*)\)', altri)))))
    assert len(campi) > 50 and "scadenza" in campi
    valori = ([], {}, None, True, 1.5, ["a"], "2026-13-01")
    errori = []
    for regola in app.url_map.iter_rules():
        metodi = regola.methods & {"POST", "PUT", "PATCH", "DELETE"}
        if not metodi or regola.rule in ("/api/esci", "/api/ripristina"):
            continue
        for m in metodi:
            corpi = [{campo: v} for campo in sorted(campi) for v in valori]
            if regola.rule.endswith("/approva"):
                corpi += [{"modifiche": {campo: v}} for campo in sorted(campi) for v in valori]
            for corpo in corpi + [[], "x", 1]:
                ids = {"pid": pid, "mese": "2026-10", "cid": cid, "aid": aid, "punto_id": punto, "did": did,
                       "servizio": "openai"}
                url = regola.rule
                for arg in regola.arguments:
                    url = url.replace(f"<{arg}>", proposta_nuova() if arg == "prop_id" else ids[arg])
                r = c.open(url, method=m, json=corpo, headers=H)
                if r.status_code >= 500:
                    errori.append((m, regola.rule, corpo, r.status_code))
    assert errori == [], errori[:10]
    assert dominio.valida_integrita(a) == []


def test_percorso_inesistente_e_404_json(ctx):
    c, _, _ = ctx
    _avvia(c, "tutor")
    r = c.get("/api/percorsi/non-esiste/compiti")
    assert r.status_code == 404 and "non trovato" in r.get_json()["errore"]
    r = c.get("/api/non-esiste")
    assert r.status_code == 404 and r.is_json and r.get_json()["errore"]
    r = c.get("/api/stato", headers={"Accept": "application/json"})
    assert r.status_code == 200


def test_pagina_iniziale_servita(ctx):
    c, _, _ = ctx
    r = c.get("/")
    assert r.status_code == 200 and b"<html" in r.data.lower()
    assert c.get("/static/app.js").status_code == 200
    assert c.get("/static/stile.css").status_code == 200



def test_elimina_documento_con_file_aperto(ctx, monkeypatch):
    """Trovato dalla CI su Windows (rev03): file aperto da un altro programma -> errore leggibile, nessun 500,
    documento NON eliminato."""
    c, _, _ = ctx
    pid = _avvia(c, "tutor")
    d = _carica(c, pid, "decreto_nomina").get_json()
    from tutorprova import documenti

    def bloccato(*a, **k):
        raise PermissionError(32, "The process cannot access the file because it is being used by another process")
    monkeypatch.setattr(documenti.shutil, "move", bloccato)
    r = c.delete(f"/api/documenti/{d['id']}", headers=H)
    assert r.status_code == 409 and "aperto in un altro programma" in r.get_json()["errore"]
    assert [x["id"] for x in c.get(f"/api/percorsi/{pid}/documenti").get_json()] == [d["id"]]


def test_ollama_solo_locale_e_privacy_lato_server(ctx, monkeypatch):
    """R09 (audit giro 1): Ollama ammesso solo su loopback; e l'avviso privacy dei servizi in rete è
    controllato anche dal server, non solo dall'interfaccia."""
    c, _, _ = ctx
    pid = _avvia(c, "tutor")
    for url in ("http://192.168.1.10:11434", "https://ollama.esempio.invalid", "http://127.0.0.1.esempio.invalid"):
        r = c.post("/api/impostazioni", json={"ollama_url": url}, headers=H)
        assert r.status_code == 400 and "sul tuo computer" in r.get_json()["errore"], url
    for url in ("http://127.0.0.1:11434", "http://localhost:11434", "http://[::1]:11434"):
        assert c.post("/api/impostazioni", json={"ollama_url": url}, headers=H).status_code == 200, url
    from tutorprova import config
    from tutorprova.ai import servizi
    config.scrivi_impostazioni({"ollama_url": "http://10.0.0.5:11434", "ai_attiva": True})  # file manomesso
    monkeypatch.setitem(servizi.URL_BASE, "ollama", None)
    with pytest.raises(dominio.ErroreDominio, match="solo sul tuo computer"):
        servizi._base("ollama")
    c.post("/api/impostazioni", json={"ai_attiva": True, "ai_servizio": "openai"}, headers=H)
    r = c.post(f"/api/percorsi/{pid}/ai/esegui", json={"richiesta": "x", "servizio_atteso": "openai"}, headers=H)
    assert r.status_code == 409 and "privacy" in r.get_json()["errore"]


def test_copertura_testo_pdf_e_word(ctx):
    """R14 (audit giro 1): pagine contate solo dove esistono (PDF); per i formati senza pagine fisse niente
    "1 pagina su 1"."""
    from tests.test_documenti import pdf_minimo
    c, _, _ = ctx
    pid = _avvia(c, "tutor")
    d = _carica(c, pid, "ptof", "ptof.pdf", pdf_minimo(["uno", "due", "tre"])).get_json()
    assert d["copertura_testo"] == "testo estratto da 3 pagine su 3"
    d = _carica(c, pid, "decreto_nomina", "decreto.txt", b"testo").get_json()
    assert d["copertura_testo"] == "testo estratto per intero (file di testo senza numeri di pagina)"
    # G6-04 (audit giro 6): per il Word si dice che cosa si legge, non «per intero» (note e commenti non si leggono)
    import io
    import docx
    buf = io.BytesIO()
    w = docx.Document()
    w.add_paragraph("Il patto si firma entro novembre.")
    w.save(buf)
    d = _carica(c, pid, "regolamento_istituto", "regolamento.docx", buf.getvalue()).get_json()
    assert "per intero" not in d["copertura_testo"], d["copertura_testo"]
    from tutorprova import documenti as _doc
    assert d["copertura_testo"] == f"documento Word senza numeri di pagina: {_doc.AMBITO_WORD}"  # G8-01: un solo testo
    # G7-02, stessa forma (audit giro 7): un PDF illeggibile non è un «formato senza estrazione»
    d = _carica(c, pid, "circolare_altro", "rotto.pdf", b"%PDF-1.4 non davvero un pdf").get_json()
    assert d["copertura_testo"] == "nessun testo estratto (file illeggibile, protetto o senza testo)", d
    d = _carica(c, pid, "curriculum", "foto.png", b"\x89PNG finto").get_json()
    assert d["copertura_testo"] == "testo non estratto (formato senza estrazione)"


def test_r17_rotte_non_importabili_fermano_l_avvio(tmp_path, cartella_dati, monkeypatch):
    """R17 (audit giro 1): niente server "vuoto" che risponde a /api/salute senza le funzioni."""
    import sys
    from tutorprova import server
    monkeypatch.setitem(sys.modules, "tutorprova.rotte", None)  # import -> ImportError
    a = Archivio(tmp_path / "x.sqlite3")
    with pytest.raises(ImportError):
        server.create_app(a)
    a.chiudi()


def test_g2_04_ollama_richiede_l_avviso_privacy(ctx):
    """G2-04 (audit giro 2): l'API locale di Ollama può usare modelli cloud: anche per Ollama serve l'avviso."""
    c, _, _ = ctx
    pid = _avvia(c, "tutor")
    serv = {s["id"]: s for s in c.get("/api/stato").get_json()["servizi"]}
    assert serv["ollama"]["in_rete"] is True
    c.post("/api/impostazioni", json={"ai_attiva": True, "ai_servizio": "ollama"}, headers=H)
    r = c.post(f"/api/percorsi/{pid}/ai/esegui", json={"richiesta": "x", "servizio_atteso": "ollama"}, headers=H)
    assert r.status_code == 409 and "privacy" in r.get_json()["errore"]
    # G3-08: un consenso scritto a mano come stringa nel file delle impostazioni non vale
    from tutorprova import config
    imp = config.leggi_impostazioni()
    imp["ai_privacy_ok"] = {"ollama": "false"}
    config.percorso_impostazioni().write_text(json.dumps(imp), encoding="utf-8")
    r = c.post(f"/api/percorsi/{pid}/ai/esegui", json={"richiesta": "x", "servizio_atteso": "ollama"}, headers=H)
    assert r.status_code == 409 and "privacy" in r.get_json()["errore"]


def test_g2_05_importa_quarto_percorso_con_motivazione(ctx, tmp_path):
    """G2-05 (audit giro 2): l'importazione del quarto percorso dello stesso anno chiede la motivazione."""
    from tutorprova import scambio
    from tutorprova.db import Archivio as A
    c, a, _ = ctx
    _avvia(c, "tutor")
    for _ in range(2):
        dominio.crea_percorso(a, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune"})
    cart = tmp_path / "scambio"
    cart.mkdir()
    neo = A(tmp_path / "neo.sqlite3")
    dominio.imposta_profilo(neo, "neoassunto", "N")
    p = dominio.crea_percorso(neo, "neoassunto", {"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                                  "cartella_scambio": str(cart)})
    scambio.scrivi(neo, p["id"])
    r = c.post("/api/scambio/importa", json={"cartella": str(cart)}, headers=H)
    assert r.status_code == 409 and "Motivazione della deroga" in r.get_json()["errore"]
    r = c.post("/api/scambio/importa", json={"cartella": str(cart), "motivazione_deroga": "unico docente A020"},
               headers=H)
    assert r.status_code == 201
    neo.chiudi()


def test_g3_08_consenso_scritto_come_testo_non_vale_per_il_ponte(ctx):
    """G3-08 (audit giro 3): un consenso scritto a mano come stringa nel file delle impostazioni non vale; per il
    ponte questo controllo della rotta è l'unico (non c'è una chiamata diretta a un servizio)."""
    from tutorprova import config
    c, _, _ = ctx
    pid = _avvia(c, "tutor")
    c.post("/api/impostazioni", json={"ai_attiva": True, "ai_servizio": "ponte"}, headers=H)
    imp = config.leggi_impostazioni()
    imp["ai_privacy_ok"] = {"ponte": "false"}
    config.percorso_impostazioni().write_text(json.dumps(imp), encoding="utf-8")
    r = c.post(f"/api/percorsi/{pid}/ai/ponte/prepara", json={"subagente": "pianificatore"}, headers=H)
    assert r.status_code == 409 and "privacy" in r.get_json()["errore"]


def test_collaudo_h9_attivita_da_una_scheda_ferma_dopo_il_cambio_d_anno(ctx):
    """Collaudo, riga H9 riscritta (D-110): una seconda scheda non ricaricata dopo il cambio d'anno non può registrare
    un'attività con una data del vecchio anno; il controllo è sul server, contro l'anno attuale del percorso."""
    c, _, _ = ctx
    pid = _avvia(c, "tutor")
    r = c.patch(f"/api/percorsi/{pid}", json={"anno_scolastico": "2027/28"}, headers=H)
    assert r.status_code == 200 and r.get_json()["anno_scolastico"] == "2027/28"
    r = c.post(f"/api/percorsi/{pid}/ore", json={"categoria": "peer_to_peer", "data": "2026-10-15", "ore": 1}, headers=H)
    assert r.status_code == 400
    assert "deve essere nell'anno scolastico 2027/28" in r.get_json()["errore"]
    r = c.post(f"/api/percorsi/{pid}/ore", json={"categoria": "peer_to_peer", "data": "2027-10-15", "ore": 1}, headers=H)
    assert r.status_code == 201
