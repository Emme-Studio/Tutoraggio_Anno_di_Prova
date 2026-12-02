"""Regressioni dell'audit giro 49.

- G49-01: un tratto fra parentesi che non si decodifica ed è fatto solo della sintassi del JSON («[[1,]]», «[1,]»),
  una virgoletta mai chiusa e un intero con troppe cifre fanno rifiutare la risposta.
- G49-02: le richieste HTTP usano la stessa decodifica rigorosa degli altri ingressi (niente chiavi ripetute, NaN,
  numeri infiniti, annidamento eccessivo).
- G49-03: un file delle impostazioni con JSON valido ma non un oggetto non ferma il programma.

Eseguito sul commit congelato del giro 49 prima della correzione: lì falliva per la ragione descritta."""

import json

import pytest

from tutorprova import config
from tutorprova.ai import ponte, proposte, subagenti
from tutorprova.db import Archivio
from tutorprova.dominio import ErroreDominio
from tutorprova.server import create_app

R = json.dumps({"risposta": "prima", "citazioni": [], "non_riscontrato": ""})
H = {"X-TutorProva": "1"}

RIFIUTATI = [
    pytest.param(R + " [[1,]]", id="elenco-annidato-malformato"),
    pytest.param(R + " [1,]", id="elenco-malformato"),
    pytest.param(R + " {,}", id="oggetto-malformato-senza-chiavi"),
    pytest.param(R + ' "{"x":', id="virgoletta-prima-del-contenitore"),
    pytest.param(R + ' "testo non chiuso', id="virgoletta-mai-chiusa"),
    pytest.param(R + " [" + "9" * 4500 + "]", id="intero-troppo-lungo"),
    pytest.param(R + " [1e5,]", id="elenco-malformato-con-esponente"),
    pytest.param(R + " [true, null,]", id="elenco-malformato-con-letterali"),
    pytest.param(R + ' ["testo",]', id="elenco-malformato-con-stringhe"),
    pytest.param(R + " [NaN, nota]", id="valore-non-ammesso-poi-prosa"),
]


def test_g49_01_intero_troppo_lungo_messaggio():
    with pytest.raises(ErroreDominio, match="più cifre"):
        subagenti.estrai_json('{"a": ' + "9" * 4500 + "}")


@pytest.mark.parametrize("testo", RIFIUTATI)
def test_g49_01_estrazione_rifiuta(testo):
    """Sul commit congelato tutte queste risposte si accettavano: il tratto in più era trattato come prosa."""
    with pytest.raises(ErroreDominio):
        subagenti.estrai_json(testo)


@pytest.mark.parametrize("testo", RIFIUTATI)
def test_g49_01_ponte_nessuna_proposta(archivio, percorso_tutor, testo):
    pid = percorso_tutor["id"]
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte"})
    with pytest.raises(ErroreDominio):
        ponte.importa(archivio, "tutor", pid, "lettore_documenti", testo)
    assert proposte.elenco(archivio, pid) == []


@pytest.mark.parametrize("testo,atteso", [
    ('Vedi [1], [2, 3] e [pagina 3]: {"a": 1}', {"a": 1}),
    ('Ecco il JSON {non è questo} richiesto:\n{"a": 1}\nFine.', {"a": 1}),
    (R + " (vedi {nota} e [cap. 2])", json.loads(R)),
    ('{"a": [1e5, -2.5E-3, true, null]}', {"a": [100000.0, -0.0025, True, None]}),
])
def test_g49_01_prosa_e_numeri_restano_accettati(testo, atteso):
    """Protettivo: la prosa fra parentesi (con lettere) non è JSON; gli esponenti dei numeri non sono lettere."""
    assert subagenti.estrai_json(testo) == atteso


# ---------------------------------------------------------------- G49-02

@pytest.fixture
def cliente(tmp_path, cartella_dati):
    a = Archivio(tmp_path / "http.sqlite3")
    yield create_app(a).test_client()
    a.chiudi()


@pytest.mark.parametrize("contenuto", [
    pytest.param('{"ruolo":"neoassunto","ruolo":"tutor","nome":"Mario"}', id="chiave-ripetuta"),
    pytest.param('{"ruolo":"tutor","nome":"Mario","extra":NaN}', id="nan"),
    pytest.param('{"ruolo":"tutor","nome":"Mario","extra":1e400}', id="numero-infinito"),
    pytest.param('{"ruolo":"tutor","nome":"Mario","extra":' + "[" * 100000 + "]" * 100000 + "}", id="annidamento"),
])
def test_g49_02_richiesta_http_non_univoca_rifiutata(cliente, contenuto):
    """Sul commit congelato Flask decodificava a modo suo: con la chiave ripetuta valeva l'ultimo ruolo e il profilo
    veniva creato."""
    r = cliente.post("/api/profilo", headers=H, content_type="application/json", data=contenuto)
    assert r.status_code == 400, (r.status_code, r.get_data(as_text=True)[:200])
    assert "JSON" in r.get_json()["errore"]
    assert cliente.get("/api/stato", headers=H).get_json()["profilo"] is None


def test_g49_02_richieste_regolari_invariate(cliente):
    """Protettivo: un oggetto JSON si accetta; un corpo vuoto vale un oggetto vuoto; un corpo non JSON si rifiuta."""
    assert cliente.post("/api/profilo", headers=H, json={"ruolo": "tutor", "nome": "Mario"}).status_code == 200
    r = cliente.post("/api/profilo", headers=H, content_type="text/plain", data='{"ruolo": "tutor"}')
    assert r.status_code == 400 and "oggetto JSON" in r.get_json()["errore"]
    r = cliente.post("/api/profilo", headers=H, content_type="application/json", data="[1, 2]")
    assert r.status_code == 400 and "oggetto JSON" in r.get_json()["errore"]
    r = cliente.post("/api/profilo", headers=H, content_type="application/json", data="")
    assert r.status_code == 400  # corpo vuoto = {}: il dominio chiede il ruolo
    assert "JSON" not in r.get_json()["errore"]


# ---------------------------------------------------------------- G49-03

@pytest.mark.parametrize("contenuto", ["[]", "null", '"testo"', "42", "true"])
def test_g49_03_impostazioni_non_oggetto(cartella_dati, contenuto):
    """Sul commit congelato: AttributeError ('list' object has no attribute 'items') e così via."""
    p = config.percorso_impostazioni()
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(contenuto, encoding="utf-8")
    assert config.leggi_impostazioni() == config.IMPOSTAZIONI_PREDEFINITE


def test_g49_03_stato_risponde_con_impostazioni_non_oggetto(cliente):
    p = config.percorso_impostazioni()
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("[]", encoding="utf-8")
    r = cliente.get("/api/stato", headers=H)
    assert r.status_code == 200
    assert r.get_json()["impostazioni"]["ai_attiva"] is False
