"""Regressioni dell'audit giro 22 (verifica dopo D-054).

- G22-01: l'estensione del nome originale e quella del file interno seguono la stessa regola: un nome la cui
  estensione la sanificazione cambierebbe («.téxt» → «.txt») si rifiuta, così che ogni caricamento accettato lasci un
  archivio valido e un backup ripristinabile (I10).
- G22-02: D-054 vale per tutti i canali: creando o modificando un compito non si assegna una natura che il programma
  riserva a sé («documento», «norma», «stimata»); una natura storica si conserva solo se la scadenza (e per
  «documento» la fonte) resta quella.
- G22-03: un valore ricevuto da Gemini non entra nel messaggio d'errore se non è un codice documentato in forma chiusa;
  la chiave non compare mai.
- G22-04: i riferimenti normativi del modello nazionale sono confrontati con una matrice scritta a parte nei test.

Ogni test è stato eseguito sul commit 9129961 (codice di fb3c64a, rev27) prima della correzione e lì falliva per la
ragione descritta nel suo commento, salvo quelli dichiarati protettivi (vedi LAVORI/AUDIT/giro22/RIMEDIAZIONE.md)."""

import json

import pytest

from tutorprova import documenti, dominio, esporta
from tutorprova import modello_nazionale as mn
from tutorprova.ai import servizi
from tutorprova.db import Archivio
from tutorprova.dominio import ErroreDominio

TESTO = b"Consegna il 2 dicembre 2026"


# ---------------------------------------------------------------- G22-01

@pytest.mark.parametrize("nome", ["verbale.téxt", "verbale.t!xt", "verbale.pèdf", "verbale.doçx", "verbale.TÈXT",
                                  "verbale. txt", "verbale.m~d"])
def test_g22_01_estensione_che_la_sanificazione_cambierebbe(cartella_dati, archivio, percorso_tutor, nome):
    """Sul commit 9129961 «verbale.téxt» era accettato come testo (file interno «.txt», una riga di testo), ma il
    controllo d'integrità leggeva l'estensione del nome originale («.téxt»): «pagina 1 fuori dalle pagine del
    documento (massimo 0)», backup non ripristinabile. Ora il caricamento si rifiuta e l'archivio resta valido
    («.doçx» diventerebbe «.dox», formato non ammesso: si rifiuta già per il formato)."""
    with pytest.raises(ErroreDominio, match="estensione|Formato '.dox'"):
        documenti.carica_da_bytes(archivio, "tutor", percorso_tutor["id"], "ptof", nome, TESTO)
    assert archivio.righe("SELECT id FROM documento") == []
    assert dominio.valida_integrita(archivio) == []


def test_g22_01_nome_originale_diverso_dal_file(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Stessa forma (§4.2) su `carica_documento`, chiamabile anche da sola: un file «.txt» con un nome originale di
    altra estensione non si accetta (il controllo d'integrità userebbe quella del nome originale)."""
    f = tmp_path / "verbale.txt"
    f.write_bytes(TESTO)
    with pytest.raises(ErroreDominio, match="estensione"):
        documenti.carica_documento(archivio, "tutor", percorso_tutor["id"], "ptof", f, nome_originale="verbale.pdf")
    assert dominio.valida_integrita(archivio) == []


@pytest.mark.parametrize("nome", ["verbale.TXT", "Verbale finale (copia).txt", "relazione.MD", "àccento.txt"])
def test_g22_01_nomi_ammessi_restano_ammessi(cartella_dati, archivio, percorso_tutor, tmp_path, nome):
    """Protettivo: maiuscole nell'estensione e caratteri speciali nel nome (non nell'estensione) restano ammessi;
    l'archivio è valido e il backup si ripristina identico."""
    d = documenti.carica_da_bytes(archivio, "tutor", percorso_tutor["id"], "ptof", nome, TESTO)
    assert d["nome_originale"] == nome and d["pagine_totali"] == 1
    assert dominio.valida_integrita(archivio) == []
    nuovo = Archivio(tmp_path / "nuovo.sqlite3")
    esporta.ripristina_json(nuovo, json.loads(json.dumps(esporta.backup_json(archivio))))
    assert esporta.confronto_canonico(nuovo) == esporta.confronto_canonico(archivio)
    nuovo.chiudi()


def test_g22_01_regola_unica_dell_estensione():
    """La regola dell'estensione del nome originale è una sola, usata dal caricamento e dal controllo d'integrità."""
    e = dominio.estensione_originale
    assert e("verbale.TXT") == ".txt" and e("a.b.pdf") == ".pdf" and e("senza") == "" and e("x.téxt") == ".téxt"
    assert dominio.limite_pagine_testo(None, "verbale.TXT") == 1
    assert dominio.limite_pagine_testo(None, "verbale.téxt") == 0


# ---------------------------------------------------------------- G22-02

def _compito(**kw):
    d = {"titolo": "Data falsa", "fase": "avvio", "proprietario": "tutor", "scadenza": "2026-12-03"}
    d.update(kw)
    return d


@pytest.mark.parametrize("natura", ["documento", "norma", "stimata"])
def test_g22_02_creazione_con_natura_riservata(archivio, percorso_tutor, natura):
    """Sul commit 9129961 `crea_compito` (e quindi POST /api/percorsi/<pid>/compiti) accettava natura «documento» con
    fonte «inserito a mano dal tutor»: l'interfaccia la mostrava come «letta in un documento». Stessa forma (§4.2) per
    «norma» e «stimata» su un compito fuori dal modello (nessun controllo di coerenza lo riguarda)."""
    with pytest.raises(ErroreDominio, match="natura"):
        dominio.crea_compito(archivio, "tutor", percorso_tutor["id"], _compito(natura_scadenza=natura))
    assert dominio.valida_integrita(archivio) == []


def test_g22_02_creazione_dall_api(cartella_dati, archivio, percorso_tutor):
    """Lo stesso rifiuto arriva dalla rotta HTTP (il canale del revisore)."""
    from tutorprova.server import create_app
    cli = create_app(archivio).test_client()
    r = cli.post(f"/api/percorsi/{percorso_tutor['id']}/compiti", json=_compito(natura_scadenza="documento"),
                 headers={"X-TutorProva": "1"})
    assert r.status_code == 400, r.get_data(as_text=True)


def _compito_manuale(archivio, pid):
    return dominio.crea_compito(archivio, "tutor", pid, _compito(natura_scadenza="utente"))


@pytest.mark.parametrize("natura", ["documento", "norma", "stimata"])
def test_g22_02_modifica_verso_natura_riservata(archivio, percorso_tutor, natura):
    """Sul commit 9129961 `modifica_compito` portava un compito «utente» a natura «documento» (o «norma», «stimata»
    fuori dal modello)."""
    c = _compito_manuale(archivio, percorso_tutor["id"])
    with pytest.raises(ErroreDominio, match="natura"):
        dominio.modifica_compito(archivio, "tutor", c["id"], {"natura_scadenza": natura})
    assert dominio.leggi_compito(archivio, c["id"])["natura_scadenza"] == "utente"


def _storico_documento(archivio, pid):
    """Un compito di natura «documento» come lo lasciava una versione precedente alla v21 (o un backup di allora)."""
    c = _compito_manuale(archivio, pid)
    archivio.esegui("UPDATE compito SET natura_scadenza='documento', fonte=? WHERE id=?",
                    ("Circolare.pdf p. 2: «entro il 3 dicembre 2026»", c["id"]))
    return dominio.leggi_compito(archivio, c["id"])


def test_g22_02_natura_storica_conservata_se_invariata(archivio, percorso_tutor):
    """Protettivo: un compito storico di natura «documento» si modifica nel titolo o nelle note senza perdere la
    natura (D-054 non riscrive gli archivi esistenti)."""
    c = _storico_documento(archivio, percorso_tutor["id"])
    m = dominio.modifica_compito(archivio, "tutor", c["id"], {"titolo": "Nuovo titolo", "note": "x"})
    assert m["natura_scadenza"] == "documento" and m["fonte"] == c["fonte"]
    assert dominio.valida_integrita(archivio) == []


@pytest.mark.parametrize("modifica", [{"scadenza": "2026-12-04", "natura_scadenza": "documento"},
                                      {"fonte": "Altro.pdf p. 1: «x»"}])
def test_g22_02_natura_storica_non_si_sposta(archivio, percorso_tutor, modifica):
    """Sul commit 9129961 la natura «documento» restava cambiando la data o la fonte: la provenienza si trasferiva a
    una data o a un brano che nessuno aveva letto."""
    c = _storico_documento(archivio, percorso_tutor["id"])
    with pytest.raises(ErroreDominio, match="natura"):
        dominio.modifica_compito(archivio, "tutor", c["id"], modifica)


def test_g22_02_cambio_data_dello_storico_diventa_utente(archivio, percorso_tutor):
    """Protettivo: cambiando solo la data di un compito storico, la natura diventa «utente» (regola già esistente)."""
    c = _storico_documento(archivio, percorso_tutor["id"])
    m = dominio.modifica_compito(archivio, "tutor", c["id"], {"scadenza": "2026-12-04"})
    assert m["natura_scadenza"] == "utente"


def test_g22_02_compiti_del_modello_invariati(archivio, percorso_tutor):
    """Protettivo: i compiti del modello nazionale (natura «norma» e «stimata» calcolate dal programma) si modificano
    nel titolo senza perdere la natura."""
    norma = next(c for c in dominio.elenco_compiti(archivio, "tutor", percorso_tutor["id"]) if c["natura_scadenza"] == "norma")
    m = dominio.modifica_compito(archivio, "tutor", norma["id"], {"titolo": "Titolo mio"})
    assert m["natura_scadenza"] == "norma"


# ---------------------------------------------------------------- G22-03

CHIAVE = "KEY-TEST-123"


@pytest.mark.parametrize("motivo", [CHIAVE, f"SAFETY {CHIAVE}", "sicurezza", "SAFETY\n", "X" * 41, 7])
def test_g22_03_motivo_del_blocco_non_documentato(monkeypatch, motivo):
    """Sul commit 9129961 il valore di promptFeedback.blockReason finiva tale e quale nel messaggio: con
    «KEY-TEST-123» il messaggio conteneva la chiave. Ora un valore che non è un codice in forma chiusa non si mostra."""
    monkeypatch.setattr(servizi, "_post", lambda *a, **k: {"promptFeedback": {"blockReason": motivo}})
    with pytest.raises(ErroreDominio) as e:
        servizi._gemini("sistema", "utente", "modello", CHIAVE)
    assert CHIAVE not in str(e.value) and "richiesta bloccata" in str(e.value)
    assert str(motivo) not in str(e.value) or motivo == 7


def test_g22_03_codice_documentato_mostrato(monkeypatch):
    """Protettivo: un codice in forma chiusa (lettere maiuscole e trattini bassi) resta nel messaggio."""
    monkeypatch.setattr(servizi, "_post", lambda *a, **k: {"promptFeedback": {"blockReason": "SAFETY"}})
    with pytest.raises(ErroreDominio, match=r"richiesta bloccata: SAFETY"):
        servizi._gemini("sistema", "utente", "modello", CHIAVE)


def test_g22_03_chiave_maiuscola_mai_mostrata(monkeypatch):
    """Anche una chiave fatta solo di maiuscole e trattini bassi (forma chiusa) non compare."""
    chiave = "ABC_DEF_GHI"
    monkeypatch.setattr(servizi, "_post", lambda *a, **k: {"promptFeedback": {"blockReason": chiave}})
    with pytest.raises(ErroreDominio) as e:
        servizi._gemini("sistema", "utente", "modello", chiave)
    assert chiave not in str(e.value)


# ---------------------------------------------------------------- G22-04

# Matrice scritta a parte dal codice di produzione: i riferimenti attesi per ciascun compito del modello. Il riscontro
# di questi riferimenti sul testo del DM 226/2022 è quello dei revisori (A1, verificato dal vivo nei giri di audit),
# non dell'autore; questa matrice impedisce che un riferimento cambi senza che i test se ne accorgano.
RIFERIMENTI_ATTESI = {
    "N01": "art. 12 c. 1", "N02": "art. 12 c. 4", "N03": "art. 4 c. 3", "N04": "art. 4 c. 3",
    "N05": "art. 4 c. 1 lett. d", "N06": "art. 5 c. 1-2", "N07": "art. 5 c. 1-2", "N08": "art. 4 c. 3",
    "N09": "art. 5 c. 3", "N10": "art. 5 c. 3", "N11": "art. 9 c. 1-2", "N12": "art. 9 c. 2",
    "N13": "art. 9 c. 1-2", "N14": "art. 15 c. 5", "N15": "art. 7", "N16": "art. 8 c. 2-3", "N17": "art. 10 c. 2",
    "N18": "art. 11 c. 1", "N19": "art. 5 c. 4", "N20": "art. 13 c. 3", "N21": "art. 13 c. 2", "N22": "art. 3",
    "N23": "art. 13 c. 1-3", "N24": "art. 14 c. 6",
}


def test_g22_04_riferimenti_normativi_del_modello():
    """Sul commit 9129961 `test_fonti` verificava solo la forma «DM 226/2022 art. N»: «art. 12» → «art. 99» passava.
    Ora ogni fonte deve finire con il riferimento atteso, e i compiti sono esattamente quelli della matrice."""
    assert {c["codice_modello"] for c in mn.COMPITI} == set(RIFERIMENTI_ATTESI)
    for c in mn.COMPITI:
        assert c["fonte"].endswith(f"DM 226/2022 {RIFERIMENTI_ATTESI[c['codice_modello']]}"), c["fonte"]
