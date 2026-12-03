"""Regressioni dell'audit giro 47.

- G47-01: l'estrazione del JSON valida la risposta intera, non solo il frammento utile: un elenco al posto
  dell'oggetto, un elenco troncato, due oggetti, due recinti, un recinto mai chiuso o JSON anche fuori dal recinto
  si rifiutano, e dal ponte non nasce nessuna proposta.
- G47-02: gli adattatori dei quattro servizi usano il testo solo se il servizio dichiara di aver concluso
  regolarmente la risposta (finish_reason, stop_reason, finishReason, done e done_reason).

Eseguito sul commit congelato del giro 47 prima della correzione: lì falliva per la ragione descritta."""

import json

import pytest

from tutorprova import config
from tutorprova import modello_nazionale as mn
from tutorprova.ai import ponte, proposte, servizi, subagenti
from tutorprova.dominio import ErroreDominio

RISPOSTA = {"risposta": "Test 2", "citazioni": [], "non_riscontrato": ""}
R = json.dumps(RISPOSTA)

# Ingressi che sul commit congelato producevano una proposta (o restituivano il primo oggetto).
AMBIGUI = [
    pytest.param("[" + R + "]", id="elenco-con-oggetto"),
    pytest.param("[" + R, id="elenco-troncato"),
    pytest.param(R + " " + R.replace("Test 2", "Test 3"), id="due-oggetti"),
    pytest.param(R + ' {"risposta":', id="secondo-oggetto-troncato"),
    pytest.param("```json\n" + R + "\n```\n```json\n" + R + "\n```", id="due-recinti"),
    pytest.param("```json\n" + R + "\n", id="recinto-mai-chiuso"),
    pytest.param("```json\n" + R + "\n```\nOppure:\n" + R, id="json-anche-fuori-dal-recinto"),
    pytest.param("Ecco:\n[" + R + ",\n" + R, id="elenco-troncato-con-testo"),
    pytest.param(R + ' {"risposta": "x", "citazioni": [}', id="oggetto-valido-e-oggetto-malformato"),
]


@pytest.mark.parametrize("testo", AMBIGUI)
def test_g47_01_estrazione_rifiuta_le_risposte_incomplete_o_ambigue(testo):
    with pytest.raises(ErroreDominio):
        subagenti.estrai_json(testo)


@pytest.mark.parametrize("testo", AMBIGUI)
def test_g47_01_ponte_nessuna_proposta(archivio, percorso_tutor, testo):
    """Allo strato in cui l'utente incolla la risposta: rifiuto e nessuna proposta in attesa."""
    pid = percorso_tutor["id"]
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte"})
    with pytest.raises(ErroreDominio):
        ponte.importa(archivio, "tutor", pid, "lettore_documenti", testo)
    assert proposte.elenco(archivio, pid) == []


@pytest.mark.parametrize("testo,messaggio", [
    # D-086: messaggi delle due forme ammesse (solo JSON, oppure un unico blocco)
    pytest.param("[" + R + "]", "non è un oggetto JSON", id="elenco"),
    pytest.param("[" + R, "tagliata", id="troncato"),
    pytest.param(R + " " + R, "non è JSON valido da sola", id="due-oggetti"),
    pytest.param("```json\n" + R + "\n```\n```json\n" + R + "\n```", "più di un blocco di codice", id="due-recinti"),
    pytest.param("```json\n" + R + "\n", "aperto e mai chiuso", id="recinto-mai-chiuso"),
    pytest.param("```json\n" + R + "\n```\n" + R, "Fuori dal blocco di codice", id="json-fuori-dal-recinto"),
])
def test_g47_01_il_messaggio_dice_perche(testo, messaggio):
    """Un rifiuto spiega la ragione (§4.5): tagliata, più risposte, elenco al posto dell'oggetto."""
    with pytest.raises(ErroreDominio, match=messaggio):
        subagenti.estrai_json(testo)


@pytest.mark.parametrize("testo,atteso", [
    # D-086: le forme con prosa senza blocco ora si rifiutano (test_giro50); restano le due forme ammesse
    ('Ecco il JSON richiesto:\n```json\n{"a": 1}\n```\nFine.', {"a": 1}),
    ('{"a": "x } ] { ["}', {"a": "x } ] { ["}),
    ('```json\n{"a": {"b": [1, {"c": 2}]}}\n```\nFine (nota).', {"a": {"b": [1, {"c": 2}]}}),
    ('{"elenco": [{"x": 1}, {"x": 2}]}', {"elenco": [{"x": 1}, {"x": 2}]}),
])
def test_g47_01_risposte_regolari_restano_accettate(testo, atteso):
    """Protettivo: la prosa con parentesi, i rimandi fra quadre e gli oggetti annidati non si rifiutano."""
    assert subagenti.estrai_json(testo) == atteso


# ---------------------------------------------------------------- G47-02

TESTO_JSON = '{"a": 1}'


def _openai(motivo):
    scelta = {"message": {"content": TESTO_JSON}}
    if motivo is not None:
        scelta["finish_reason"] = motivo
    return {"choices": [scelta]}


def _anthropic(motivo):
    dati = {"content": [{"type": "text", "text": TESTO_JSON}]}
    if motivo is not None:
        dati["stop_reason"] = motivo
    return dati


def _gemini(motivo):
    cand = {"content": {"parts": [{"text": TESTO_JSON}]}}
    if motivo is not None:
        cand["finishReason"] = motivo
    return {"candidates": [cand]}


def _ollama(motivo, done=True):
    dati = {"message": {"content": TESTO_JSON}, "done": done}
    if motivo is not None:
        dati["done_reason"] = motivo
    return dati


COSTRUTTORI = {"openai": _openai, "anthropic": _anthropic, "gemini": _gemini, "ollama": _ollama}
REGOLARE = {"openai": "stop", "anthropic": "end_turn", "gemini": "STOP", "ollama": "stop"}
LUNGHEZZA = {"openai": "length", "anthropic": "max_tokens", "gemini": "MAX_TOKENS", "ollama": "length"}
ALTRI = {"openai": "content_filter", "anthropic": "refusal", "gemini": "SAFETY", "ollama": "unload"}


@pytest.fixture
def ai_tutti(cartella_dati):
    config.scrivi_impostazioni({"ai_attiva": True, "ai_privacy_ok": {s: True for s in COSTRUTTORI}})


def _chiama(monkeypatch, servizio, dati):
    monkeypatch.setattr(servizi, "_post", lambda *a, **k: dati)
    return servizi.chiama(servizio, "s", "u", "m", "chiave-segreta")


@pytest.mark.parametrize("servizio", sorted(COSTRUTTORI))
def test_g47_02_conclusione_regolare_accettata(ai_tutti, monkeypatch, servizio):
    assert _chiama(monkeypatch, servizio, COSTRUTTORI[servizio](REGOLARE[servizio])) == TESTO_JSON


@pytest.mark.parametrize("servizio", sorted(COSTRUTTORI))
def test_g47_02_risposta_interrotta_per_lunghezza_rifiutata(ai_tutti, monkeypatch, servizio):
    """Sul commit congelato il testo, JSON valido, si usava come se la risposta fosse completa."""
    with pytest.raises(ErroreDominio, match="limite di lunghezza"):
        _chiama(monkeypatch, servizio, COSTRUTTORI[servizio](LUNGHEZZA[servizio]))


@pytest.mark.parametrize("servizio", sorted(COSTRUTTORI))
def test_g47_02_altro_motivo_rifiutato_e_mostrato(ai_tutti, monkeypatch, servizio):
    with pytest.raises(ErroreDominio, match=f"non conclusa regolarmente: {ALTRI[servizio]}"):
        _chiama(monkeypatch, servizio, COSTRUTTORI[servizio](ALTRI[servizio]))


@pytest.mark.parametrize("servizio", sorted(COSTRUTTORI))
def test_g47_02_motivo_assente_rifiutato(ai_tutti, monkeypatch, servizio):
    with pytest.raises(ErroreDominio, match="manca il motivo di conclusione"):
        _chiama(monkeypatch, servizio, COSTRUTTORI[servizio](None))


@pytest.mark.parametrize("servizio", sorted(COSTRUTTORI))
def test_g47_02_motivo_in_forma_libera_non_mostrato(ai_tutti, monkeypatch, servizio):
    """Come per G22-03: un valore del servizio entra nel messaggio solo in forma chiusa e senza la chiave."""
    for motivo in ("motivo con spazi <b>", "chiave-segreta", 5):
        with pytest.raises(ErroreDominio) as e:
            _chiama(monkeypatch, servizio, COSTRUTTORI[servizio](motivo))
        assert str(e.value).endswith("(risposta non conclusa regolarmente).")
        assert "chiave-segreta" not in str(e.value)


def test_g47_02_ollama_done_falso_rifiutato(ai_tutti, monkeypatch):
    with pytest.raises(ErroreDominio, match="done diverso da true"):
        _chiama(monkeypatch, "ollama", _ollama("stop", done=False))


# ---------------------------------------------------------------- suggerimento del §11, priorità 3

def test_g47_natura_delle_soglie_orarie():
    """Il revisore ha mostrato che test_ore_nazionali non vede un cambio della natura della soglia: qui si controlla."""
    assert {k: v.get("tipo_soglia") for k, v in mn.ORE_NAZIONALI.items()} == {
        "incontri": "massimo", "laboratori": None, "peer_to_peer": None, "online": None}
