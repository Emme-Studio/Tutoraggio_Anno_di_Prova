"""Regressioni dell'audit giro 25 (parte API e dominio; G25-01 e G25-02 sono in tests/test_ui.py).

- G25-03: la richiesta all'assistente porta il servizio che l'utente ha visto (`servizio_atteso`); se nelle
  impostazioni il servizio è cambiato non parte nessuna chiamata.
- G25-04: il documento di una citazione si cerca solo nel percorso della proposta: il nome di un documento di un altro
  percorso non compare nella proposta, nell'elenco dell'API né nella fonte del compito approvato.

Eseguiti sul commit a7889c0 (codice di c75e5d0, rev31) prima della correzione: lì fallivano per la ragione descritta
nel commento, salvo quelli dichiarati protettivi (vedi LAVORI/AUDIT/giro25/RIMEDIAZIONE.md)."""

import io

import pytest

from tutorprova import config, documenti, dominio
from tutorprova.ai import coordinatore, proposte, servizi
from tutorprova.db import Archivio
from tutorprova.server import create_app

H = {"X-TutorProva": "1"}


@pytest.fixture
def client(tmp_path, cartella_dati):
    a = Archivio(tmp_path / "api.sqlite3")
    c = create_app(a).test_client()
    assert c.post("/api/profilo", json={"ruolo": "tutor", "nome": "Tutor"}, headers=H).status_code == 200
    pid = c.post("/api/percorsi", json={"anno_scolastico": "2026/27", "tipo_posto": "comune", "nome_tutor": "T",
                                        "nome_neoassunto": "N"}, headers=H).get_json()["id"]
    yield c, a, pid
    a.chiudi()


# ---------------------------------------------------------------- G25-03

def _due_servizi_con_consenso(monkeypatch, attuale):
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": attuale,
                                "ai_privacy_ok": {"openai": True, "anthropic": True}})
    chiamati = []
    monkeypatch.setattr(servizi, "chiama", lambda servizio, *a, **k: chiamati.append(servizio) or "{}")
    monkeypatch.setattr(coordinatore.chiavi, "leggi_chiave", lambda s: "chiave-finta")
    return chiamati


def test_g25_03_servizio_cambiato_nessun_invio(client, monkeypatch):
    """Sul commit a7889c0 la scheda mostrava OpenAI, le impostazioni (cambiate da un'altra scheda) dicevano Anthropic,
    e la richiesta partiva verso Anthropic. Ora: 409 e nessuna chiamata."""
    c, _, pid = client
    chiamati = _due_servizi_con_consenso(monkeypatch, "anthropic")
    r = c.post(f"/api/percorsi/{pid}/ai/esegui", json={"richiesta": "Domanda", "servizio_atteso": "openai"},
               headers=H)
    assert r.status_code == 409 and "è cambiato" in r.get_json()["errore"], r.get_json()
    assert chiamati == []


@pytest.mark.parametrize("corpo", [{"richiesta": "Domanda"}, {"richiesta": "Domanda", "servizio_atteso": 5},
                                   {"richiesta": "Domanda", "servizio_atteso": "altro"}])
def test_g25_03_servizio_atteso_obbligatorio(client, monkeypatch, corpo):
    """Senza il servizio atteso (o con uno non valido) la richiesta si rifiuta: l'interfaccia lo manda sempre."""
    c, _, pid = client
    chiamati = _due_servizi_con_consenso(monkeypatch, "openai")
    r = c.post(f"/api/percorsi/{pid}/ai/esegui", json=corpo, headers=H)
    assert r.status_code == 400 and "servizio di destinazione" in r.get_json()["errore"], r.get_json()
    assert chiamati == []


def test_g25_03_coordinatore_controlla_il_servizio(archivio, percorso_tutor, cartella_dati, monkeypatch):
    """La stessa regola nel coordinatore, dove si leggono le impostazioni usate per la chiamata."""
    chiamati = _due_servizi_con_consenso(monkeypatch, "anthropic")
    with pytest.raises(dominio.ErroreDominio, match="è cambiato"):
        coordinatore.esegui(archivio, "tutor", percorso_tutor["id"], "Domanda", servizio_atteso="openai")
    assert chiamati == []


def test_g25_03_servizio_uguale_procede(client, monkeypatch):
    """Protettivo: con il servizio atteso uguale a quello delle impostazioni la chiamata parte."""
    c, _, pid = client
    chiamati = _due_servizi_con_consenso(monkeypatch, "openai")
    c.post(f"/api/percorsi/{pid}/ai/esegui", json={"richiesta": "Domanda", "servizio_atteso": "openai"}, headers=H)
    assert chiamati == ["openai"]


# ---------------------------------------------------------------- G25-04

def test_g25_04_documento_di_un_altro_percorso(client, monkeypatch, tmp_path):
    """Sul commit a7889c0 una proposta del percorso A che citava un documento del percorso B era «non verificata», ma
    il nome del documento di B compariva nella proposta, nell'elenco dell'API e nella fonte del compito di A."""
    c, a, pid_a = client
    pid_b = c.post("/api/percorsi", json={"anno_scolastico": "2026/27", "tipo_posto": "comune", "nome_tutor": "T",
                                          "nome_neoassunto": "Altro"}, headers=H).get_json()["id"]
    f = tmp_path / "RISERVATO-B.txt"
    f.write_text("testo di prova riservato del percorso B", encoding="utf-8")
    doc_b = documenti.carica_documento(a, "tutor", pid_b, "ptof", f)
    q = proposte.crea(a, pid_a, "estrattore_scadenze", "nuovo_compito",
                      {"fase": "avvio", "titolo": "Compito", "proprietario": "tutor", "scadenza": None},
                      {"documento_id": doc_b["id"], "pagina": 1, "testo": "testo di prova riservato"})
    assert q["verifica_citazione"] == "non_trovata"
    assert "RISERVATO" not in str(proposte.leggi(a, q["id"]))
    elenco = c.get(f"/api/percorsi/{pid_a}/ai/proposte?stato=in_attesa").get_json()
    assert "RISERVATO" not in str(elenco)
    creato = proposte.approva(a, "tutor", q["id"], {})["creato"]
    assert "RISERVATO" not in creato["fonte"] and "documento non identificato" in creato["fonte"]


def test_g25_04_documento_dello_stesso_percorso(client, tmp_path):
    """Protettivo: un documento del percorso della proposta resta nominato nella fonte."""
    c, a, pid = client
    f = tmp_path / "circolare.txt"
    f.write_text("Il patto si firma entro il 30 novembre 2026.", encoding="utf-8")
    d = documenti.carica_documento(a, "tutor", pid, "ptof", f)
    q = proposte.crea(a, pid, "estrattore_scadenze", "nuovo_compito",
                      {"fase": "avvio", "titolo": "Patto", "proprietario": "tutor", "scadenza": None},
                      {"documento_id": d["id"], "pagina": 1, "testo": "Il patto si firma entro il 30 novembre 2026"})
    assert proposte.approva(a, "tutor", q["id"], {})["creato"]["fonte"].startswith("circolare.txt testo unico")
