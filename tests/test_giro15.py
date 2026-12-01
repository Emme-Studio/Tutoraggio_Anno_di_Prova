"""Regressioni dell'audit giro 15: confini della citazione espressi come regola (un numero non è un'unità intera se è
legato a un altro numero da un qualunque connettore, con o senza spazi), file di scambio scritto solo sul proprio nome
(mai seguendo un collegamento simbolico, né per il file finale né per il temporaneo).

Ogni test è stato eseguito sul commit 13facb0 (codice di 3068759) prima della correzione e lì falliva per la ragione
descritta nel suo commento, salvo quelli dichiarati protettivi (vedi LAVORI/AUDIT/giro15/RIMEDIAZIONE.md)."""

import os
import uuid

import pytest

from tutorprova import config, documenti, dominio, scambio
from tutorprova.ai import proposte
from tutorprova.db import Archivio
from tutorprova.dominio import ErroreDominio

# Ogni carattere che lega due numeri in un'espressione numerica, con o senza spazi intorno.
CONNETTORI = ["/", "⁄", "∕", "-", "–", "−", "+", "×", "÷", "~", "|", "*", "^", "\\"]
# La punteggiatura di frase lega due numeri solo se non ci sono spazi («1.2», «1,5», «10:30»).
PUNTEGGIATURA = [".", ",", ":", ";"]
SPAZI = [("", ""), (" ", ""), ("", " "), (" ", " ")]


def _composti():
    for sep in CONNETTORI:
        for sx, dx in SPAZI:
            yield sx + sep + dx
    for sep in PUNTEGGIATURA:
        yield sep


@pytest.mark.parametrize("legame", list(_composti()))
def test_g15_01_numero_legato_prima(legame):
    """Sul commit 13facb0 i confini riconoscevano solo «+ - −» (con spazi) e «. , /» (senza): «1 / 2 dicembre»,
    «1⁄2», «1∕2», «1 × 2», «1~2»… lasciavano «2 dicembre 2026» «trovato» e la data «nella citazione»."""
    originale = f"Scadenza 1{legame}2 dicembre 2026"
    assert not proposte._contiene(originale, "2 dicembre 2026")
    assert not proposte.data_nella_citazione("2026-12-02", originale)


@pytest.mark.parametrize("legame", list(_composti()))
def test_g15_01_numero_legato_dopo(legame):
    """Stessa regola dopo il numero: «2 dicembre 2026 / 2027» non contiene l'unità intera «2 dicembre 2026»."""
    originale = f"Consegna entro il 2 dicembre 2026{legame}2027 in segreteria"
    assert not proposte._contiene(originale, "entro il 2 dicembre 2026")
    assert not proposte.data_nella_citazione("2026-12-02", originale)


@pytest.mark.parametrize("originale,citato", [
    ("Il valore è 12% del totale", "Il valore è 12"),
    ("La temperatura è 12° in aula", "La temperatura è 12"),
    ("Il costo è €12 a persona", "12 a persona"),
])
def test_g15_01_simboli_attaccati_al_numero(originale, citato):
    """Stessa forma trovata dall'autore (§4.2): sul commit 13facb0 solo lettere, cifre e «+ - −» accanto a un estremo
    impedivano il confine; «12%», «12°», «€12» lasciavano «12» come unità intera (un altro valore)."""
    assert not proposte._contiene(originale, citato)


@pytest.mark.parametrize("originale,citato", [
    ("Punto 1. 2 dicembre 2026: consegna del bilancio", "2 dicembre 2026: consegna del bilancio"),
    ("entro il 31 ottobre 2026. 2. Il patto si firma dopo", "entro il 31 ottobre 2026"),
    ("entro il 31 ottobre 2026, 2 copie in segreteria", "entro il 31 ottobre 2026"),
    ("Si consegna l'8 dicembre 2026 in segreteria", "8 dicembre 2026 in segreteria"),
    ("Anno 2026/27 (2 dicembre 2026) consegna", "2 dicembre 2026"),
    ("Consegna — 2 dicembre 2026", "2 dicembre 2026"),
    ("- 12 dicembre: consegna del bilancio", "12 dicembre: consegna del bilancio"),
    ("«2 dicembre 2026»", "2 dicembre 2026"),
])
def test_g15_01_separatori_di_frase_restano_trovati(originale, citato):
    """Protettivo: punteggiatura di frase seguita da spazio, apostrofo, parentesi, virgolette, trattino d'elenco o
    lineetta fra parole non legano due numeri: la citazione intera resta «trovata»."""
    assert proposte._contiene(originale, citato)


def test_g15_01_approvazione_non_attribuisce_al_documento_una_data_falsa(cartella_dati, archivio, percorso_tutor,
                                                                         tmp_path):
    """Sul commit 13facb0, con il documento «1 / 2 dicembre 2026», la proposta con citazione «2 dicembre 2026»
    risultava «trovata» e, approvata con conferma, il compito aveva natura «documento»."""
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte", "ai_privacy_ok": {"ponte": True}})
    pid = percorso_tutor["id"]
    f = tmp_path / "circolare.txt"
    f.write_text("Scadenza del bilancio: 1 / 2 dicembre 2026", encoding="utf-8")
    d = documenti.carica_documento(archivio, "tutor", pid, "ptof", f)
    q = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito",
                      {"fase": "avvio", "titolo": "Bilancio", "proprietario": "neoassunto", "scadenza": "2026-12-02"},
                      {"documento_id": d["id"], "pagina": 1, "testo": "2 dicembre 2026"})
    assert q["verifica_citazione"] == "non_trovata"
    c = proposte.approva(archivio, "tutor", q["id"], {"conferma_data_documentale": True})["creato"]
    assert c["natura_scadenza"] == "utente" and c["fonte"].endswith(proposte.MARCATORE_NON_VERIFICATA)


# ---------------------------------------------------------------- G15-02

@pytest.fixture
def coppia(tmp_path):
    """Due archivi (tutor e neoassunto) e una cartella condivisa, come in test_scambio."""
    cart = tmp_path / "condivisa"
    cart.mkdir()
    t, n = Archivio(tmp_path / "t.sqlite3"), Archivio(tmp_path / "n.sqlite3")
    dominio.imposta_profilo(t, "tutor", "T")
    dominio.imposta_profilo(n, "neoassunto", "N")
    p = dominio.crea_percorso(t, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                           "data_presa_servizio": "2026-09-01", "nome_tutor": "T",
                                           "nome_neoassunto": "N", "cartella_scambio": str(cart)})
    scambio.scrivi(t, p["id"])
    scambio.importa_percorso(n, cart, f"{p['id']}__tutor.tpx.json")
    yield {"t": t, "n": n, "pid": p["id"], "cart": cart}
    t.chiudi()
    n.chiudi()


def _symlink(collegamento, bersaglio):
    try:
        collegamento.symlink_to(bersaglio.name)
    except (OSError, NotImplementedError):
        pytest.skip("collegamenti simbolici non disponibili su questo sistema")


def test_g15_02_proprio_file_collegato_a_quello_del_collega(coppia):
    """Sul commit 13facb0 _dentro risolveva anche il nome finale: con il file del tutor sostituito da un
    collegamento simbolico al file del neoassunto, la pubblicazione del tutor sovrascriveva il file del collega."""
    t, n, pid, cart = coppia["t"], coppia["n"], coppia["pid"], coppia["cart"]
    scambio.scrivi(n, pid)
    del_tutor, del_neo = cart / scambio.nome_file(pid, "tutor"), cart / scambio.nome_file(pid, "neoassunto")
    prima = del_neo.read_bytes()
    del_tutor.unlink()
    _symlink(del_tutor, del_neo)
    with pytest.raises(ErroreDominio) as e:
        scambio.scrivi(t, pid)
    assert e.value.codice == 409
    assert del_neo.read_bytes() == prima
    assert del_tutor.is_symlink()


def test_g15_02_temporaneo_collegato_a_quello_del_collega(coppia, monkeypatch):
    """Stessa forma trovata dall'autore (§4.2): sul commit 13facb0 il file temporaneo si apriva con open(…, "wb"),
    che segue un collegamento simbolico già presente con quel nome: il contenuto del tutor finiva nel file del
    collega (e os.replace spostava poi il collegamento sul nome del tutor)."""
    t, n, pid, cart = coppia["t"], coppia["n"], coppia["pid"], coppia["cart"]
    scambio.scrivi(n, pid)
    del_neo = cart / scambio.nome_file(pid, "neoassunto")
    prima = del_neo.read_bytes()
    fisso = uuid.UUID("00000000-0000-4000-8000-000000000000")
    monkeypatch.setattr(scambio.uuid, "uuid4", lambda: fisso)
    temporaneo = cart / f".{scambio.nome_file(pid, 'tutor')}.{fisso.hex}.tmp"
    _symlink(temporaneo, del_neo)
    with pytest.raises(ErroreDominio) as e:
        scambio.scrivi(t, pid)
    assert e.value.codice == 409
    assert del_neo.read_bytes() == prima
    assert not (cart / scambio.nome_file(pid, "tutor")).is_symlink()


def test_g15_02_pubblicazione_ordinaria_invariata(coppia):
    """Protettivo: con due file normali la pubblicazione sostituisce il proprio file e lascia identico quello del
    collega; nessun file temporaneo resta nella cartella."""
    t, n, pid, cart = coppia["t"], coppia["n"], coppia["pid"], coppia["cart"]
    scambio.scrivi(n, pid)
    del_neo = cart / scambio.nome_file(pid, "neoassunto")
    prima = del_neo.read_bytes()
    scritto = scambio.scrivi(t, pid)
    assert scritto.name == scambio.nome_file(pid, "tutor") and not scritto.is_symlink()
    assert del_neo.read_bytes() == prima
    assert not [p for p in os.listdir(cart) if p.endswith(".tmp")]
