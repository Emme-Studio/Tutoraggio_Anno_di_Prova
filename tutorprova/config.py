"""Percorsi e configurazione locale, per Windows, macOS e Linux."""

from __future__ import annotations

import json
import os
import sys
import threading
import time
import uuid
from pathlib import Path

from . import APP_SLUG
from . import dominio


def cartella_dati() -> Path:
    """Cartella dei dati del programma. Sovrascrivibile con TUTORPROVA_DATI (test)."""
    forzata = os.environ.get("TUTORPROVA_DATI")
    if forzata:
        p = Path(forzata)
    elif sys.platform == "win32":
        base = os.environ.get("APPDATA") or str(Path.home() / "AppData" / "Roaming")
        p = Path(base) / APP_SLUG
    elif sys.platform == "darwin":
        p = Path.home() / "Library" / "Application Support" / APP_SLUG
    else:
        base = os.environ.get("XDG_DATA_HOME") or str(Path.home() / ".local" / "share")
        p = Path(base) / APP_SLUG
    p.mkdir(parents=True, exist_ok=True)
    (p / "documenti").mkdir(exist_ok=True)
    return p


def percorso_archivio() -> Path:
    return cartella_dati() / "archivio.sqlite3"


def percorso_impostazioni() -> Path:
    return cartella_dati() / "impostazioni.json"


IMPOSTAZIONI_PREDEFINITE = {
    "ai_attiva": False,          # C28: spenta di default
    "ai_servizio": "ponte",      # ponte | openai | anthropic | gemini | ollama
    # D-014: valori proposti, modificabili dall'utente. Verificati sulle pagine ufficiali il 30/11/2026:
    # developers.openai.com/api/docs/models (gpt-6-luna: modello piccolo a basso costo, scelto come valore proposto; non un confronto con tutti i modelli), ai.google.dev pricing
    # (gemini-3.8-flash; G10-06: nel SEE solo servizi a pagamento per i termini Google); Anthropic: claude-haiku-5-5. Ollama: modello installato dall'utente.
    "ai_modello": {
        "openai": "gpt-6-luna",
        "anthropic": "claude-haiku-5-5",
        "gemini": "gemini-3.8-flash",
        "ollama": "llama3.1",
    },
    "ollama_url": "http://127.0.0.1:11434",
    "max_caratteri_documento": 60000,
}

# Chiavi che non devono mai finire nel file delle impostazioni (C29).
CHIAVI_VIETATE = {"chiave", "api_key", "key", "token", "password", "segreto"}


def leggi_impostazioni() -> dict:
    p = percorso_impostazioni()
    dati = json.loads(json.dumps(IMPOSTAZIONI_PREDEFINITE))
    if p.exists():
        try:
            salvate = dominio.carica_json(p.read_text(encoding="utf-8"))  # G48-03, stessa forma
        except (OSError, ValueError):
            salvate = {}
        if not isinstance(salvate, dict):  # G49-03 (audit giro 49): JSON valido ma non un oggetto
            salvate = {}
        for k, v in salvate.items():
            if k in CHIAVI_VIETATE:
                continue
            if isinstance(v, dict) and isinstance(dati.get(k), dict):
                dati[k].update(v)
            else:
                dati[k] = v
    return dati


# G6-02 (audit giro 6): lettura, unione e scrittura delle impostazioni sono una sola operazione: il server ha più
# thread, e una scrittura che ha letto prima di un'altra non deve annullarla (per esempio riaccendere l'assistente)
_BLOCCO_IMPOSTAZIONI = threading.RLock()


def scrivi_impostazioni(nuove: dict) -> dict:
    with _BLOCCO_IMPOSTAZIONI:
        return _scrivi_impostazioni(nuove)


def _scrivi_impostazioni(nuove: dict) -> dict:
    for k in nuove:
        if k.lower() in CHIAVI_VIETATE:
            raise ValueError(f"La voce '{k}' non può essere salvata nelle impostazioni: le chiavi vanno nel portachiavi.")
    dati = leggi_impostazioni()
    for k, v in nuove.items():
        if isinstance(v, dict) and isinstance(dati.get(k), dict):
            dati[k].update(v)
        else:
            dati[k] = v
    p = percorso_impostazioni()
    tmp = p.with_name(f".{p.name}.{uuid.uuid4().hex}.tmp")  # G6-02: nome diverso per ogni scrittura
    try:
        tmp.write_text(json.dumps(dati, ensure_ascii=False, indent=2), encoding="utf-8")
        for tentativo in range(5):
            try:
                os.replace(tmp, p)
                return dati
            except OSError:  # su Windows un antivirus o l'indicizzazione possono tenere il file aperto un istante
                time.sleep(0.2 * (tentativo + 1))
    finally:
        tmp.unlink(missing_ok=True)
    from .dominio import ErroreDominio  # import locale: dominio non dipende da config
    raise ErroreDominio("Non riesco a salvare le impostazioni: il file è bloccato da un altro programma. "
                        "Riprova tra qualche secondo.", 503)
