"""Chiavi API: portachiavi di sistema oppure sola memoria di sessione (C29, D-013). Mai su disco in chiaro."""

from __future__ import annotations

import threading

from .. import APP_SLUG
from ..dominio import ErroreDominio
from .servizi import ETICHETTE, SERVIZI_CON_CHIAVE, chiave_ammessa

_SESSIONE: dict[str, str] = {}
# G31-01 (audit giro 31): salvataggio, lettura ed eliminazione di una chiave sono serializzati: un'eliminazione non
# può essere seguita, a metà, dal completamento di un salvataggio iniziato prima
_BLOCCO_CHIAVI = threading.RLock()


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
    if chiave is not None and not isinstance(chiave, str):
        raise ErroreDominio("La chiave API deve essere un testo.")
    chiave = (chiave or "").strip()
    if not chiave:
        raise ErroreDominio("La chiave è vuota.")
    if not chiave_ammessa(chiave):
        raise ErroreDominio("La chiave API contiene caratteri non ammessi (spazi, a capo, lettere accentate o "
                            "caratteri invisibili): copiala di nuovo dalla pagina del servizio.")
    with _BLOCCO_CHIAVI:
        kr = _kr()
        precedente_rimasta = False
        if kr is not None:
            try:
                kr.set_password(APP_SLUG, servizio, chiave)
                _SESSIONE.pop(servizio, None)
                return {"persistente": True, "avviso": ""}
            except Exception:  # noqa: BLE001
                # G58-02 (audit giro 58): la nuova chiave non è stata salvata; una chiave precedente rimasta nel
                # portachiavi tornerebbe attiva al prossimo avvio: si prova a toglierla e si dice com'è andata
                precedente_rimasta = _togli_precedente(kr, servizio)
        _SESSIONE[servizio] = chiave
    etichetta = ETICHETTE[servizio]
    if precedente_rimasta:
        return {"persistente": False, "precedente_rimasta": True,
                "avviso": f"Il portachiavi di sistema non ha accettato la nuova chiave di {etichetta}, e la chiave "
                          "precedente è ancora salvata: in questa sessione si usa la nuova, ma al prossimo avvio "
                          "tornerebbe la precedente. Rimuovila da Gestione credenziali (Windows) o Accesso "
                          "Portachiavi (Mac), oppure reinserisci la nuova chiave al prossimo avvio."}
    return {"persistente": False,
            "avviso": f"Il portachiavi di sistema non è disponibile: la chiave di {etichetta} "
                      "vale solo finché il programma resta aperto e andrà reinserita al prossimo avvio."}


def _togli_precedente(kr, servizio: str) -> bool:
    """Dopo un salvataggio fallito: toglie dal portachiavi la chiave precedente, se c'è. Restituisce True se una chiave
    precedente risulta ancora salvata (o non si può verificare che non lo sia)."""
    try:
        if not kr.get_password(APP_SLUG, servizio):
            return False
        kr.delete_password(APP_SLUG, servizio)
        return bool(kr.get_password(APP_SLUG, servizio))
    except Exception as e:  # noqa: BLE001
        return not _senza_portachiavi(e)


def leggi_chiave(servizio: str) -> str | None:
    if not _controlla(servizio):
        return None
    with _BLOCCO_CHIAVI:
        if servizio in _SESSIONE:
            return _SESSIONE[servizio]
        kr = _kr()
        if kr is not None:
            try:
                return kr.get_password(APP_SLUG, servizio) or None
            except Exception:
                return None
        return None


def _senza_portachiavi(e: Exception) -> bool:
    try:
        from keyring.errors import NoKeyringError
        return isinstance(e, NoKeyringError)
    except Exception:
        return False


def elimina_chiave(servizio: str) -> None:
    """G2-10 (audit giro 2): l'eliminazione si dichiara riuscita solo se la chiave non è più leggibile."""
    if not _controlla(servizio):
        return
    with _BLOCCO_CHIAVI:
        _elimina(servizio)


def _elimina(servizio: str) -> None:
    _SESSIONE.pop(servizio, None)
    kr = _kr()
    if kr is None:
        return
    try:
        if kr.get_password(APP_SLUG, servizio):
            kr.delete_password(APP_SLUG, servizio)
        ancora = kr.get_password(APP_SLUG, servizio)
    except Exception as e:  # noqa: BLE001
        if _senza_portachiavi(e):
            return  # nessun portachiavi: la chiave era solo in memoria ed è già stata tolta
        raise ErroreDominio("Non riesco a confermare l'eliminazione della chiave dal portachiavi del sistema "
                            f"({type(e).__name__}). La chiave potrebbe essere ancora salvata: riprova o "
                            "rimuovila da Gestione credenziali (Windows) o Accesso Portachiavi (Mac).", 503)
    if ancora:
        raise ErroreDominio("La chiave risulta ancora nel portachiavi del sistema dopo l'eliminazione: rimuovila da "
                            "Gestione credenziali (Windows) o Accesso Portachiavi (Mac).", 503)
