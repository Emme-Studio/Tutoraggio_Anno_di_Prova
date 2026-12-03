"""Regressioni dell'audit giro 50 e applicazione della decisione D-086.

- D-086 (decisione del committente): la risposta incollata si accetta in due sole forme: per intero un oggetto JSON,
  oppure un unico blocco di codice con testo intorno senza parentesi { o [. Ogni altra forma si rifiuta, e dal ponte
  non nasce nessuna proposta.
- G50-01: le voci del file delle impostazioni si controllano anche in lettura; un valore non ammesso vale il
  predefinito (l'assistente resta spento).
- G50-02: un oggetto JSON valido che contiene ``` nelle stringhe si accetta.
- G50-03 (interfaccia): in test_ui.py.

Eseguito sul commit congelato del giro 50 prima della correzione: lì falliva per la ragione descritta."""

import json

import pytest

from tutorprova import config
from tutorprova.ai import coordinatore, ponte, proposte, subagenti
from tutorprova.dominio import ErroreDominio

R = json.dumps({"risposta": "prima", "citazioni": [], "non_riscontrato": ""})
F = "```"

# Forme che il parser euristico dei giri 46–49 accettava e che D-086 rifiuta.
PROSA = [
    pytest.param('Ecco il JSON {non è questo} richiesto:\n' + R + '\nFine.', id="graffe-nella-prosa"),
    pytest.param('Vedi [1], [2, 3] e [pagina 3]: ' + R, id="rimandi-fra-quadre"),
    pytest.param(R + " (vedi {nota} e [cap. 2])", id="parentesi-dopo-la-risposta"),
    pytest.param("Ecco la risposta:\n" + R, id="frase-prima-senza-blocco"),
    pytest.param("Vedi [1]:\n" + F + "json\n" + R + "\n" + F, id="quadre-fuori-dal-blocco"),
    pytest.param(F + "json\n" + R + "\n" + F + "\nNota {x}.", id="graffe-fuori-dal-blocco"),
    pytest.param(F + "json " + R + F, id="blocco-su-una-riga"),
]


@pytest.mark.parametrize("testo", PROSA)
def test_d086_prosa_senza_blocco_rifiutata(testo):
    """Sul commit congelato tutte queste risposte si accettavano (tolleranza della prosa, ora tolta)."""
    with pytest.raises(ErroreDominio, match="Copia solo l'oggetto JSON richiesto|aperto e mai chiuso"):
        subagenti.estrai_json(testo)


@pytest.mark.parametrize("testo", PROSA)
def test_d086_ponte_nessuna_proposta(archivio, percorso_tutor, testo):
    pid = percorso_tutor["id"]
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte"})
    with pytest.raises(ErroreDominio):
        ponte.importa(archivio, "tutor", pid, "lettore_documenti", testo)
    assert proposte.elenco(archivio, pid) == []


@pytest.mark.parametrize("testo", [
    pytest.param(R, id="solo-json"),
    pytest.param("\n  " + R + "  \n", id="solo-json-con-spazi"),
    pytest.param(F + "json\n" + R + "\n" + F, id="solo-blocco"),
    pytest.param(F + "\n" + R + "\n" + F, id="blocco-senza-linguaggio"),
    pytest.param("Certo! Ecco il risultato:\n" + F + "json\n" + R + "\n" + F + "\nSpero sia utile.", id="frase-e-blocco"),
])
def test_d086_forme_ammesse(testo):
    assert subagenti.estrai_json(testo) == json.loads(R)


ACCENTI = {"risposta": "Il simbolo ``` delimita un blocco. Esempio: ```a``` e ```b```.", "citazioni": [],
           "non_riscontrato": ""}


@pytest.mark.parametrize("testo", [
    pytest.param(json.dumps(ACCENTI), id="solo-json"),
    pytest.param(F + "json\n" + json.dumps(ACCENTI) + "\n" + F, id="nel-blocco"),
    pytest.param("Ecco:\n" + F + "json\n" + json.dumps(ACCENTI) + "\n" + F, id="nel-blocco-con-frase"),
])
def test_g50_02_apici_nelle_stringhe_accettati(testo):
    """Sul commit congelato: «blocco di codice aperto e mai chiuso», benché il JSON fosse completo e valido."""
    assert subagenti.estrai_json(testo) == ACCENTI


def test_g50_02_ponte_crea_la_proposta(archivio, percorso_tutor):
    pid = percorso_tutor["id"]
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte"})
    r = ponte.importa(archivio, "tutor", pid, "lettore_documenti", json.dumps(ACCENTI))
    assert len(r["proposte"]) == 1


@pytest.mark.parametrize("testo,messaggio", [
    pytest.param(F + "json\n" + R + "\n" + F + "\n" + F + "json\n" + R + "\n" + F, "più di un blocco di codice",
                 id="due-blocchi"),
    pytest.param("Mi dispiace, non posso aiutarti.", "nessun oggetto JSON", id="nessun-json"),
    pytest.param("[" + R + "]", "non è un oggetto JSON", id="elenco"),
    pytest.param("", "vuota", id="vuota"),
])
def test_d086_il_messaggio_dice_perche(testo, messaggio):
    with pytest.raises(ErroreDominio, match=messaggio):
        subagenti.estrai_json(testo)


# ---------------------------------------------------------------- G50-01

def _scrivi_file_impostazioni(dati):
    p = config.percorso_impostazioni()
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(dati), encoding="utf-8")


@pytest.mark.parametrize("modelli", ["x", ["x"], 1, {"openai": 1}, {"openai": ["x"]}, {"openai": "a\x01b"}])
def test_g50_01_modelli_non_validi(cartella_dati, modelli):
    """Sul commit congelato _servizio_pronto sollevava AttributeError ('str' object has no attribute 'get'), o il
    numero arrivava fino alla chiamata del servizio."""
    _scrivi_file_impostazioni({"ai_attiva": True, "ai_servizio": "openai", "ai_modello": modelli})
    imp = config.leggi_impostazioni()
    assert imp["ai_modello"] == config.IMPOSTAZIONI_PREDEFINITE["ai_modello"]
    _, servizio, modello, _ = coordinatore._servizio_pronto()
    assert (servizio, modello) == ("openai", "gpt-6-luna")


@pytest.mark.parametrize("voce,valore", [
    ("ai_attiva", "true"), ("ai_attiva", 1), ("ai_servizio", "inventato"), ("ai_servizio", ["openai"]),
    ("ollama_url", 5), ("max_caratteri_documento", "molti"), ("max_caratteri_documento", True),
    ("max_caratteri_documento", -3), ("ai_privacy_ok", "si"),
])
def test_g50_01_voci_non_valide_valgono_il_predefinito(cartella_dati, voce, valore):
    _scrivi_file_impostazioni({voce: valore})
    imp = config.leggi_impostazioni()
    assert imp.get(voce) == config.IMPOSTAZIONI_PREDEFINITE.get(voce), imp.get(voce)


def test_g50_01_consensi_solo_booleani_di_servizi_esistenti(cartella_dati):
    _scrivi_file_impostazioni({"ai_privacy_ok": {"openai": True, "gemini": "true", "inventato": True}})
    assert config.leggi_impostazioni()["ai_privacy_ok"] == {"openai": True}


def test_g50_01_impostazioni_valide_invariate(cartella_dati):
    """Protettivo: i valori ammessi si leggono come sono."""
    _scrivi_file_impostazioni({"ai_attiva": True, "ai_servizio": "gemini", "ai_modello": {"gemini": " mio-modello "},
                               "ollama_url": "http://127.0.0.1:9999", "max_caratteri_documento": 1000,
                               "ai_privacy_ok": {"gemini": False}})
    imp = config.leggi_impostazioni()
    assert imp["ai_attiva"] is True and imp["ai_servizio"] == "gemini"
    assert imp["ai_modello"]["gemini"] == "mio-modello" and imp["ai_modello"]["openai"] == "gpt-6-luna"
    assert imp["ollama_url"] == "http://127.0.0.1:9999" and imp["max_caratteri_documento"] == 1000
    assert imp["ai_privacy_ok"] == {"gemini": False}


def test_g50_01_consenso_solo_booleano_anche_nella_rotta():
    """G3-08 isolato: la rotta accetta come consenso solo il booleano True. Dal giro 50 la lettura delle impostazioni
    scarta già i valori non booleani (G50-01), quindi il test end-to-end di G3-08 non distingue più se anche la rotta
    fa il suo controllo: questo sì."""
    from tutorprova import rotte
    assert rotte._consenso({"ai_privacy_ok": {"ponte": True}}, "ponte") is True
    for valore in ("true", 1, "sì", [True]):
        assert rotte._consenso({"ai_privacy_ok": {"ponte": valore}}, "ponte") is False
