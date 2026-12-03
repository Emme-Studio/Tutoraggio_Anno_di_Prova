"""Regressioni dell'audit giro 52.

- G52-01: la copertura che il coordinatore restituisce all'interfaccia è la stessa frase inviata all'assistente (D-039),
  anche quando il limite di caratteri non lascia passare testo leggibile.
- G52-02: il testo fornito non supera il limite di caratteri, separatori fra le pagine compresi.
- G52-03: l'indirizzo Ollama deve essere un indirizzo base locale valido (porta numerica e valida, niente query,
  frammento o credenziali); un indirizzo salvato vuoto non si sostituisce in silenzio con il predefinito.
- G52-04: la dichiarazione non chiede un'azione che l'interfaccia non permette.

Eseguito sul commit congelato del giro 52 prima della correzione: lì falliva per la ragione descritta."""

import json

import pytest

from tutorprova import config, dominio
from tutorprova.ai import coordinatore, servizi, subagenti
from tutorprova.dominio import ErroreDominio


def _documento(a, pid, pagine, nome="decreto.pdf"):
    did = dominio.nuovo_id()
    a.esegui("INSERT INTO documento (id, percorso_id, tipo, nome_originale, sha256, byte, pagine, file_interno, "
             "caricato_il, caricato_da) VALUES (?,?,?,?,?,?,?,?,?,?)",
             (did, pid, "decreto_nomina", nome, "0" * 64, 10, len(pagine), "documenti/x", dominio.adesso(), "tutor"))
    for i, t in enumerate(pagine, 1):
        a.esegui("INSERT INTO testo_pagina (documento_id, pagina, testo) VALUES (?,?,?)", (did, i, t))
    return did


def _scrivi_file_impostazioni(dati):
    p = config.percorso_impostazioni()
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(dati), encoding="utf-8")


# ---------------------------------------------------------------- G52-01

def test_g52_01_copertura_uguale_fra_assistente_e_interfaccia(archivio, percorso_tutor, monkeypatch):
    """Sul commit congelato il coordinatore ricalcolava la frase su una copertura senza «testo_estratto»: all'utente
    diceva «nessun testo disponibile (… una scansione o un file illeggibile)» mentre all'assistente aveva detto che il
    limite di caratteri non lasciava passare il testo."""
    pid = percorso_tutor["id"]
    did = _documento(archivio, pid, ["abc", "def"])
    _scrivi_file_impostazioni({"ai_attiva": True, "ai_servizio": "ollama", "ai_privacy_ok": {"ollama": True},
                               "max_caratteri_documento": 5})
    inviati = []
    risposte = [json.dumps({"passi": [{"subagente": "lettore_documenti", "documenti": [did], "istruzione": "x"}]}),
                json.dumps({"risposta": "nessuna", "citazioni": [], "non_riscontrato": "tutto"})]

    def chiama(servizio, sistema, utente, modello, chiave):
        inviati.append(sistema + "\n" + utente)
        return risposte.pop(0)

    monkeypatch.setattr(servizi, "chiama", chiama)
    r = coordinatore.esegui(archivio, "tutor", pid, "Che cosa dice il decreto?", [did])
    frase = r["copertura"][0]["dichiarazione"]
    assert "limite di caratteri" in frase and "illeggibile" not in frase
    assert any(frase in testo for testo in inviati)
    assert r["dichiarazioni"][0]["copertura"] == [frase]


# ---------------------------------------------------------------- G52-02

@pytest.mark.parametrize("limite,incluse", [(29, [1]), (30, [1]), (31, [1, 2]), (40, [1, 2])])
def test_g52_02_limite_rispettato_con_i_separatori(archivio, percorso_tutor, limite, incluse):
    """Due pagine da 15 caratteri ciascuna con l'intestazione: con il limite a 30 il commit congelato restituiva 31
    caratteri (il separatore non era contato) e diceva «non troncato»."""
    did = _documento(archivio, percorso_tutor["id"], ["abc", "def"])
    t = subagenti._testo_documento(archivio, did, limite)
    assert len(t["testo"]) <= limite, (len(t["testo"]), limite)
    assert t["pagine_incluse"] == incluse
    assert t["troncato"] is (incluse != [1, 2])


# ---------------------------------------------------------------- G52-03

@pytest.mark.parametrize("url", ["http://127.0.0.1:abc", "http://127.0.0.1:99999", "http://localhost:11434?x=1",
                                 "http://localhost:11434#x", "http://utente:segreto@127.0.0.1:11434",
                                 "http://127.0.0.1:", "http://127.0.0.1:0", "http://127.0.0.1 :11434", ""])
def test_g52_03_indirizzi_non_validi(url):
    """Sul commit congelato i primi quattro (porta non numerica o fuori intervallo, query, frammento) erano accettati."""
    assert servizi.url_locale(url) is False


@pytest.mark.parametrize("url", ["http://127.0.0.1:11434", "http://localhost:11434", "http://[::1]:11434",
                                 "http://localhost", "https://127.0.0.1:8443/ollama"])
def test_g52_03_indirizzi_validi(url):
    """Protettivo."""
    assert servizi.url_locale(url) is True


def test_g52_03_indirizzo_vuoto_non_sostituito(cartella_dati, monkeypatch):
    """Sul commit congelato un indirizzo salvato vuoto diventava in silenzio http://127.0.0.1:11434."""
    monkeypatch.setitem(servizi.URL_BASE, "ollama", None)
    _scrivi_file_impostazioni({"ai_attiva": True, "ai_servizio": "ollama", "ai_privacy_ok": {"ollama": True},
                               "ollama_url": ""})
    chiamate = []
    monkeypatch.setattr(servizi, "_apri", lambda *a, **k: chiamate.append(a))
    with pytest.raises(ErroreDominio, match="nessuna richiesta è stata inviata"):
        servizi.chiama("ollama", "s", "u", "m", None)
    assert chiamate == []


def test_g52_03_rotta_rifiuta_porta_non_valida(tmp_path, cartella_dati):
    from tutorprova.db import Archivio
    from tutorprova.server import create_app
    a = Archivio(tmp_path / "r.sqlite3")
    c = create_app(a).test_client()
    r = c.post("/api/impostazioni", headers={"X-TutorProva": "1"}, json={"ollama_url": "http://127.0.0.1:abc"})
    a.chiudi()
    assert r.status_code == 400


# ---------------------------------------------------------------- G52-04

def test_g52_04_nessuna_istruzione_impossibile(archivio, percorso_tutor):
    """Sul commit congelato: «Aumenta il limite nelle impostazioni», ma il limite non si può cambiare
    dall'interfaccia (non è fra le impostazioni pubbliche)."""
    did = _documento(archivio, percorso_tutor["id"], ["abc"])
    _, copertura = subagenti.blocco_documenti(archivio, percorso_tutor["id"], [did], 5)
    frase = copertura[0]["dichiarazione"]
    assert "Aumenta il limite nelle impostazioni" not in frase
    assert "max_caratteri_documento" in frase and "NON è stato fornito" in frase


# ---------------------------------------------------------------- trovato dall'autore: isolamento dei test

def test_g52_autore_impostazioni_dei_test_mai_nella_cartella_reale():
    """Ogni test scrive impostazioni e documenti in una cartella propria, anche senza chiedere la fixture
    `cartella_dati`. Prima un test che usava solo `archivio` scriveva nella cartella reale dell'utente, e il valore
    restava per i test e le esecuzioni successive."""
    import os
    from pathlib import Path
    from tutorprova import config
    forzata = os.environ.get("TUTORPROVA_DATI")
    assert forzata, "la cartella dei dati di un test non è isolata"
    assert Path(forzata).resolve() == config.cartella_dati().resolve()
    assert Path.home() not in config.cartella_dati().resolve().parents or "pytest" in str(config.cartella_dati())
