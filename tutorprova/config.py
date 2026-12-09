"""Percorsi e configurazione locale, per Windows, macOS e Linux."""

from __future__ import annotations

import errno
import json
import os
import sys
import threading
import time
import uuid
from pathlib import Path

from . import APP_SLUG
from . import dominio


# D-116 (prova di fattibilità MSIX, 8/12/2026). Dentro un pacchetto del Microsoft Store Windows reindirizza in una
# cartella privata del pacchetto i file NUOVI di %APPDATA%, ma modifica sul posto quelli che esistono già: con lo stesso
# nome della versione non impacchettata i dati finirebbero divisi fra due posti. Il pacchetto usa quindi una cartella
# con un nome suo (parte vuota; chi passa dalla versione normale usa backup e ripristino), e il programma mostra il
# percorso REALE, perché quello che vede (…\AppData\Roaming\…) sul disco non esiste.
APP_SLUG_PACCHETTO = APP_SLUG + "Store"
_ERRORE_BUFFER_INSUFFICIENTE = 122  # ERROR_INSUFFICIENT_BUFFER: c'è un pacchetto (15700 = nessun pacchetto)


def pacchetto_windows() -> str | None:
    """Nome di famiglia del pacchetto MSIX in cui gira il programma, oppure None (programma non impacchettato o
    sistema diverso da Windows). Qualunque errore vale «nessun pacchetto»: la cartella resta quella normale."""
    if sys.platform != "win32":
        return None
    try:
        import ctypes
        k = ctypes.windll.kernel32
        n = ctypes.c_uint32(0)
        if k.GetCurrentPackageFamilyName(ctypes.byref(n), None) != _ERRORE_BUFFER_INSUFFICIENTE:
            return None
        buf = ctypes.create_unicode_buffer(n.value)
        if k.GetCurrentPackageFamilyName(ctypes.byref(n), buf) != 0:
            return None
        return buf.value or None
    except Exception:  # noqa: BLE001 - in dubbio, programma non impacchettato
        return None


def percorso_reale(p: Path) -> Path:
    """Dove sta davvero sul disco la cartella `p`: fuori dal pacchetto è `p`; dentro, se `p` è sotto %APPDATA%, è la
    cartella privata del pacchetto (%LOCALAPPDATA%/Packages/<famiglia>/LocalCache/Roaming/…). Vale per cartelle
    create dal pacchetto, come quella con il nome suo (D-116)."""
    famiglia = pacchetto_windows()
    appdata, locale = os.environ.get("APPDATA"), os.environ.get("LOCALAPPDATA")
    if not famiglia or not appdata or not locale:
        return p
    try:
        relativo = Path(p).relative_to(appdata)
    except ValueError:
        return p
    return Path(locale) / "Packages" / famiglia / "LocalCache" / "Roaming" / relativo


def cartella_dati() -> Path:
    """Cartella dei dati del programma. Sovrascrivibile con TUTORPROVA_DATI (test)."""
    forzata = os.environ.get("TUTORPROVA_DATI")
    if forzata:
        p = Path(forzata)
    elif sys.platform == "win32":
        base = os.environ.get("APPDATA") or str(Path.home() / "AppData" / "Roaming")
        p = Path(base) / (APP_SLUG_PACCHETTO if pacchetto_windows() else APP_SLUG)
    elif sys.platform == "darwin":
        p = Path.home() / "Library" / "Application Support" / APP_SLUG
    else:
        base = os.environ.get("XDG_DATA_HOME") or str(Path.home() / ".local" / "share")
        p = Path(base) / APP_SLUG
    # G69-02 (audit giro 69): un errore nel preparare la cartella (un file al posto della cartella, permessi) diventa
    # un errore che spiega, per le impostazioni come per l'archivio e i documenti
    try:
        p.mkdir(parents=True, exist_ok=True)
        (p / "documenti").mkdir(exist_ok=True)
    except OSError as e:
        # G71-02 (CI Windows del giro 71): il codice d'errore per «un file nel percorso» cambia col sistema (EEXIST su
        # Windows, ENOTDIR altrove): si cerca l'elemento che è un file, e la spiegazione nomina quello
        ostacolo = _elemento_file(p)
        if ostacolo is not None:
            dove = ("al posto della sottocartella «documenti» c'è un file" if ostacolo == p / "documenti"
                    else "al posto della cartella c'è un file" if ostacolo == p
                    else f"l'elemento «{ostacolo}» del percorso è un file e non una cartella")
            raise dominio.ErroreDominio(f"Non riesco a preparare la cartella dei dati del programma ({percorso_reale(p)}): {dove}. "
                                        "Controlla la cartella, poi riprova.", 503) from None
        # G70-01 (audit giro 70): la spiegazione segue la causa; per una causa non riconosciuta, un testo neutro
        causa = {errno.EEXIST: "al posto della cartella o della sua sottocartella «documenti» c'è un file",
                 # G71-02 (audit giro 71): ENOTDIR può venire da una cartella più a monte del percorso
                 errno.ENOTDIR: "uno degli elementi del percorso è un file e non una cartella",
                 errno.EACCES: "mancano i permessi per scriverci",
                 errno.EPERM: "mancano i permessi per scriverci",
                 errno.EROFS: "il disco è di sola lettura",
                 errno.ENOSPC: "il disco è pieno"}.get(e.errno, f"il sistema ha risposto: {e.strerror or 'errore'}")
        raise dominio.ErroreDominio(f"Non riesco a preparare la cartella dei dati del programma ({percorso_reale(p)}): {causa}. "
                                    "Controlla la cartella e il disco, poi riprova.", 503) from None
    return p


def _elemento_file(p: Path) -> Path | None:
    """Il primo elemento esistente che non è una cartella fra le cartelle del percorso, la cartella dei dati e
    «documenti»; None se non ce n'è (allora la causa è un'altra: permessi, disco)."""
    for elemento in [*reversed(p.parents), p, p / "documenti"]:
        try:
            if elemento.exists() and not elemento.is_dir():
                return elemento
        except OSError:
            return None
    return None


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


_SERVIZI_AI = ("ponte",) + tuple(IMPOSTAZIONI_PREDEFINITE["ai_modello"])


def _valore_salvato(chiave: str, valore, predefinito):
    """G50-01 (audit giro 50): ogni voce letta dal file delle impostazioni si controlla con le stesse regole della
    scrittura (rotta /api/impostazioni), perché il file può essere stato modificato a mano o da un'altra versione.
    Restituisce il valore da usare, oppure None se non è ammesso: allora vale il predefinito, che per l'interruttore
    dell'assistente è «spento». Le voci che il programma non conosce si conservano come sono."""
    if chiave == "ai_attiva":
        return valore if type(valore) is bool else None
    if chiave == "ai_servizio":
        return valore if isinstance(valore, str) and valore in _SERVIZI_AI else None
    if chiave == "ai_modello":
        if not isinstance(valore, dict):
            return None
        modelli = dict(predefinito)
        for servizio, nome in valore.items():
            if servizio in modelli and isinstance(nome, str):
                try:
                    # G51-01 (audit giro 51): non vuoto, come nella scrittura
                    modelli[servizio] = dominio.valida_testo(nome, "nome del modello", "Il nome del modello è vuoto.")
                except dominio.ErroreDominio:
                    pass
        return modelli
    if chiave == "ai_privacy_ok":
        if not isinstance(valore, dict):
            return None
        return {s: v for s, v in valore.items() if s in _SERVIZI_AI and type(v) is bool}
    if chiave == "ollama_url":
        return valore if isinstance(valore, str) else None
    if chiave == "max_caratteri_documento":
        return valore if type(valore) is int and valore > 0 else None
    return valore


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
            ammesso = _valore_salvato(k, v, dati.get(k))  # G50-01
            if ammesso is not None:
                dati[k] = ammesso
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
    from .dominio import ErroreDominio  # import locale: dominio non dipende da config
    try:
        # G68-02 (audit giro 68): anche la scrittura del file temporaneo può fallire (cartella non scrivibile, disco
        # pieno): diventa un errore che spiega, non un'eccezione grezza
        try:
            tmp.write_text(json.dumps(dati, ensure_ascii=False, indent=2), encoding="utf-8")
        except OSError:
            raise ErroreDominio("Non riesco a salvare le impostazioni: la cartella dei dati non è scrivibile o il "
                                "disco è pieno. Controlla lo spazio libero e i permessi della cartella, poi "
                                "riprova.", 503) from None
        # G71-01 (audit giro 71): al posto del file c'è una cartella: riprovare non serve, lo si dice subito
        if p.is_dir():
            raise ErroreDominio(f"Non riesco a salvare le impostazioni: al posto del file {p.name} c'è una cartella. "
                                "Spostala o rinominala, poi riprova.", 503)
        for tentativo in range(5):
            try:
                os.replace(tmp, p)
                return dati
            except OSError:  # su Windows un antivirus o l'indicizzazione possono tenere il file aperto un istante
                time.sleep(0.2 * (tentativo + 1))
    finally:
        try:
            tmp.unlink(missing_ok=True)
        except OSError:
            pass   # un file temporaneo rimasto non cambia l'esito; ha un nome che non si confonde con le impostazioni
    raise ErroreDominio("Non riesco a salvare le impostazioni: il file è bloccato da un altro programma. "
                        "Riprova tra qualche secondo.", 503)
