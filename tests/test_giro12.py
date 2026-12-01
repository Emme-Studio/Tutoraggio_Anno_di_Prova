"""Regressioni dell'audit giro 12: esito della verifica della citazione aggiornato quando si presenta una proposta in
attesa, numeri troppo grandi, natura della scadenza di tipo non valido, date con anni sotto il 1000 nell'interfaccia.

Ogni test è stato eseguito sul commit b90d4bf (codice di 650e938) prima della correzione e lì falliva per la ragione
descritta nel suo commento, salvo quelli dichiarati protettivi (vedi LAVORI/AUDIT/giro12/RIMEDIAZIONE.md).
Il test dell'interfaccia (G12-04) è in tests/test_ui.py."""

import copy
import io

import pytest

from tutorprova import config, documenti, dominio, esporta
from tutorprova.ai import proposte
from tutorprova.db import Archivio
from tutorprova.dominio import ErroreDominio
from tutorprova.server import create_app

H = {"X-TutorProva": "1"}


@pytest.fixture
def proposta_con_documento(cartella_dati, archivio, percorso_tutor, tmp_path):
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte", "ai_privacy_ok": {"ponte": True}})
    pid = percorso_tutor["id"]
    f = tmp_path / "ptof.txt"
    f.write_text("Il bilancio iniziale si consegna entro il 31 ottobre 2026 in segreteria.", encoding="utf-8")
    d = documenti.carica_documento(archivio, "tutor", pid, "ptof", f)
    p = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito",
                      {"fase": "avvio", "titolo": "Consegnare il bilancio", "proprietario": "neoassunto",
                       "scadenza": "2026-10-31", "descrizione": "", "consegna_a": "segreteria"},
                      {"documento_id": d["id"], "pagina": 1, "testo": "si consegna entro il 31 ottobre 2026"})
    assert p["verifica_citazione"] == "trovata"
    return archivio, pid, d, p


# ---------------------------------------------------------------- G12-01

def test_g12_01_proposta_in_attesa_riverificata_quando_si_presenta(proposta_con_documento):
    """Sul commit b90d4bf, dopo l'eliminazione del documento citato, l'elenco delle proposte diceva ancora «trovata»
    (l'interfaccia mostrava «Citazione trovata») mentre la verifica diretta dava «non_trovata»."""
    a, pid, d, p = proposta_con_documento
    documenti.elimina_documento(a, "tutor", d["id"])
    corrente = next(x for x in proposte.elenco(a, pid, "in_attesa") if x["id"] == p["id"])
    assert corrente["verifica_citazione"] == "non_trovata"
    assert proposte.leggi(a, p["id"])["verifica_citazione"] == "non_trovata"


def test_g12_01_anche_dopo_il_ripristino(proposta_con_documento, tmp_path):
    """Stessa proprietà dopo backup e ripristino (il documento non c'è più nell'archivio ripristinato)."""
    a, pid, d, p = proposta_con_documento
    documenti.elimina_documento(a, "tutor", d["id"])
    b = Archivio(tmp_path / "b.sqlite3")
    esporta.ripristina_json(b, copy.deepcopy(esporta.backup_json(a)))
    assert proposte.elenco(b, pid, "in_attesa")[0]["verifica_citazione"] == "non_trovata"
    b.chiudi()


def test_g12_01_la_lettura_non_scrive(proposta_con_documento):
    """Protettivo: la riverifica alla lettura non modifica l'archivio (l'esito salvato resta quello della creazione,
    aggiornato solo alla decisione); le proposte già decise mostrano l'esito della decisione."""
    a, pid, d, p = proposta_con_documento
    documenti.elimina_documento(a, "tutor", d["id"])
    prima = esporta.confronto_canonico(a)
    proposte.elenco(a, pid)
    assert esporta.confronto_canonico(a) == prima
    r = proposte.approva(a, "tutor", p["id"], None)
    assert r["proposta"]["verifica_citazione"] == "non_trovata"


def test_g12_01_rotta_dell_elenco(proposta_con_documento):
    """Allo strato in cui vive il difetto (§4.1): la rotta usata dall'interfaccia."""
    a, pid, d, p = proposta_con_documento
    documenti.elimina_documento(a, "tutor", d["id"])
    c = create_app(a).test_client()
    elenco = c.get(f"/api/percorsi/{pid}/ai/proposte?stato=in_attesa").get_json()
    assert elenco[0]["verifica_citazione"] == "non_trovata"


# ---------------------------------------------------------------- G12-02

@pytest.mark.parametrize("valore", [10 ** 400, -(10 ** 400)], ids=["enorme", "enorme_negativo"])
def test_g12_02_numero_troppo_grande(valore):
    """Sul commit b90d4bf: OverflowError (int too large to convert to float), errore imprevisto."""
    with pytest.raises(ErroreDominio):
        dominio._numero(valore, "Le ore devono essere un numero.")


def test_g12_02_api_ore_e_compiti(tmp_path, cartella_dati):
    """Allo strato API, con un corpo altrimenti valido: 400 e archivio invariato (JSON ammette interi di qualunque
    lunghezza)."""
    a = Archivio(tmp_path / "a.sqlite3")
    c = create_app(a).test_client()
    c.post("/api/profilo", json={"ruolo": "tutor", "nome": "T"}, headers=H)
    pid = c.post("/api/percorsi", json={"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                        "data_presa_servizio": "2026-09-01", "nome_tutor": "T",
                                        "nome_neoassunto": "N"}, headers=H).get_json()["id"]
    enorme = "1" + "0" * 400
    prima = esporta.confronto_canonico(a)
    for url, corpo in ((f"/api/percorsi/{pid}/ore",
                        '{"categoria": "peer_to_peer", "data": "2026-10-05", "ore": %s}' % enorme),
                       (f"/api/percorsi/{pid}/compiti",
                        '{"fase": "avvio", "titolo": "X", "proprietario": "tutor", "ore": %s}' % enorme)):
        r = c.post(url, data=corpo, content_type="application/json", headers=H)
        assert r.status_code == 400 and r.get_json()["errore"], (url, r.status_code, r.get_json())
    assert esporta.confronto_canonico(a) == prima
    a.chiudi()


# ---------------------------------------------------------------- G12-03

BASE = {"titolo": "Compito di prova", "fase": "avvio", "proprietario": "tutor", "fonte": "inserito a mano",
        "scadenza": "2026-12-01"}


@pytest.mark.parametrize("natura", [False, 0, [], {}, True, 1, ["utente"], 0.0])
def test_g12_03_natura_di_tipo_non_valido(natura):
    """Sul commit b90d4bf False, 0, [] e {} diventavano «utente» (conversione per verità prima del controllo)."""
    with pytest.raises(ErroreDominio, match="Natura"):
        dominio.valida_definizione({**BASE, "natura_scadenza": natura})


@pytest.mark.parametrize("natura,attesa", [(None, "utente"), ("", "utente"), ("utente", "utente"),
                                           ("stimata", "stimata")])
def test_g12_03_valori_ammessi_e_campo_assente(natura, attesa):
    """Protettivo: assente o vuoto vale il predefinito; i valori dell'elenco restano."""
    assert dominio.valida_definizione({**BASE, "natura_scadenza": natura})["natura_scadenza"] == attesa
    d = dict(BASE)
    assert dominio.valida_definizione(d)["natura_scadenza"] == "utente"
