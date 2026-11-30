"""Chiavi API: portachiavi di sistema oppure sola memoria di sessione (C29, D-013). Mai su disco in chiaro."""

from __future__ import annotations

from .. import APP_SLUG
from ..dominio import ErroreDominio
from .servizi import ETICHETTE, SERVIZI_CON_CHIAVE

_SESSIONE: dict[str, str] = {}


def _controlla(servizio: str) -> bool:
    """True se il servizio usa una chiave."""
    if servizio in ("ollama", "ponte"):
        return False
    if servizio not in SERVIZI_CON_CHIAVE:
        raise ErroreDominio(f"Servizio AI sconosciuto: '{servizio}'.")
    return True


def _kr():
    try:
        import keyring
        return keyring
    except Exception:
        return None


def imposta_chiave(servizio: str, chiave: str) -> dict:
    if not _controlla(servizio):
        return {"persistente": False, "avviso": f"'{servizio}' non richiede una chiave: nessuna chiave salvata."}
    chiave = (chiave or "").strip()
    if not chiave:
        raise ErroreDominio("La chiave è vuota.")
    kr = _kr()
    if kr is not None:
        try:
            kr.set_password(APP_SLUG, servizio, chiave)
            _SESSIONE.pop(servizio, None)
            return {"persistente": True, "avviso": ""}
        except Exception:
            pass
    _SESSIONE[servizio] = chiave
    return {"persistente": False,
            "avviso": f"Il portachiavi di sistema non è disponibile: la chiave di {ETICHETTE[servizio]} "
                      "vale solo finché il programma resta aperto e andrà reinserita al prossimo avvio."}


def leggi_chiave(servizio: str) -> str | None:
    if not _controlla(servizio):
        return None
    if servizio in _SESSIONE:
        return _SESSIONE[servizio]
    kr = _kr()
    if kr is not None:
        try:
            return kr.get_password(APP_SLUG, servizio) or None
        except Exception:
            return None
    return None


def elimina_chiave(servizio: str) -> None:
    if not _controlla(servizio):
        return
    _SESSIONE.pop(servizio, None)
    kr = _kr()
    if kr is not None:
        try:
            kr.delete_password(APP_SLUG, servizio)
        except Exception:
            pass
