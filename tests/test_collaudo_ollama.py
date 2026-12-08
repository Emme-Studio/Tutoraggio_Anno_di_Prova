"""Collaudo C, riga G5 (8/12/2026; D-114): con Ollama il programma non chiedeva una finestra di contesto e Ollama
tagliava in silenzio l'inizio dei messaggi più lunghi di 4096 token (istruzioni e schema); il primo caricamento del
modello superava il tempo d'attesa di 120 secondi."""
import socket

import pytest

from tutorprova.ai import servizi
from tutorprova.dominio import ErroreDominio
from test_ai import accesa, finto, _isola  # noqa: F401  (fixture condivise)


def _risposta_ok(finto):
    finto.coda.append({"message": {"role": "assistant", "content": '{"o": 1}'}, "done": True, "done_reason": "stop"})


def test_ollama_chiede_una_finestra_che_contiene_il_messaggio_e_la_risposta(accesa):
    sistema, utente = "S" * 3000, "U" * 13000          # come il messaggio con il Patto: circa 16.000 caratteri
    _risposta_ok(accesa)
    servizi.chiama("ollama", sistema, utente, "llama3.1", None)
    finestra = accesa.richieste[0]["corpo"]["options"]["num_ctx"]
    # stima per eccesso (2 caratteri per token) più la riserva per la risposta: mai la finestra di serie di 4096
    assert finestra >= (len(sistema) + len(utente)) // 2 + servizi.OLLAMA_RISERVA_RISPOSTA
    assert finestra > 4096 and finestra % 1024 == 0


def test_ollama_messaggio_breve_finestra_piccola(accesa):
    _risposta_ok(accesa)
    servizi.chiama("ollama", "SISTEMA", "UTENTE", "llama3.1", None)
    # messaggio minimo: la riserva per la risposta arrotondata al multiplo di 1024 successivo
    assert servizi.OLLAMA_FINESTRA_MIN < accesa.richieste[0]["corpo"]["options"]["num_ctx"] <= servizi.OLLAMA_RISERVA_RISPOSTA + 1024


def test_ollama_messaggio_troppo_lungo_non_parte(accesa):
    utente = "U" * (2 * servizi.OLLAMA_FINESTRA_MAX)
    with pytest.raises(ErroreDominio) as e:
        servizi.chiama("ollama", "SISTEMA", utente, "llama3.1", None)
    assert "troppo lungo" in str(e.value) and "Scegli meno documenti" in str(e.value)
    assert accesa.richieste == []                        # nessun invio: niente taglio silenzioso


def test_ollama_tempo_d_attesa_piu_lungo_e_dichiarato(accesa, monkeypatch):
    visti = []

    def scaduto(req, timeout):
        visti.append(timeout)
        raise socket.timeout()
    monkeypatch.setattr(servizi, "_apri", scaduto)
    with pytest.raises(ErroreDominio) as e:
        servizi.chiama("ollama", "SISTEMA", "UTENTE", "llama3.1", None)
    assert visti == [servizi.TIMEOUT_OLLAMA] and servizi.TIMEOUT_OLLAMA > servizi.TIMEOUT
    assert f"tempo scaduto ({servizi.TIMEOUT_OLLAMA} secondi)" in str(e.value)


def test_servizi_in_rete_conservano_il_loro_tempo_d_attesa(monkeypatch):
    visti = []

    def scaduto(req, timeout):
        visti.append(timeout)
        raise socket.timeout()
    monkeypatch.setattr(servizi, "_apri", scaduto)
    with pytest.raises(ErroreDominio) as e:
        servizi._post("openai", "http://127.0.0.1:9/v1/chat/completions", {}, {}, None)
    assert visti == [servizi.TIMEOUT] and f"({servizi.TIMEOUT} secondi)" in str(e.value)
