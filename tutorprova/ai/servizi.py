"""Chiamate HTTP ai servizi AI con la sola libreria standard (D-011).

Formati verificati sulle pagine ufficiali dei produttori (vedi LAVORI/W1C_ai/ESITO.md).
Nessuna chiamata parte se l'assistente è spento (C28). Nessun messaggio d'errore contiene la chiave.
"""

from __future__ import annotations

import http.client
import json
import re
import socket
import urllib.error
import urllib.request
from urllib.parse import urlsplit

from .. import APP_SLUG, APP_VERSION, config
from .. import dominio
from ..dominio import ErroreDominio

SERVIZI_CON_CHIAVE = ("openai", "anthropic", "gemini")
SERVIZI = SERVIZI_CON_CHIAVE + ("ollama",)
ETICHETTE = {"openai": "OpenAI", "anthropic": "Anthropic", "gemini": "Google Gemini", "ollama": "Ollama"}

# Sostituibile nei test con un server finto locale. Per ollama None = usa "ollama_url" delle impostazioni.
URL_BASE: dict[str, str | None] = {
    "openai": "https://api.openai.com/v1",
    "anthropic": "https://api.anthropic.com",
    "gemini": "https://generativelanguage.googleapis.com/v1beta",
    "ollama": None,
}
TIMEOUT = 120
# Collaudo C, riga G5 (8/12/2026; D-114). Ollama lavora di serie con una finestra di 4096 token e, se il messaggio è
# più lungo, ne taglia l'INIZIO in silenzio (registro di Ollama: «truncating input prompt … prompt=4802 … new=2050»):
# sparivano istruzioni e schema, e il modello leggeva metà del documento mentre il programma dichiarava la copertura
# intera. Ora la finestra si chiede per ogni messaggio, stimata per eccesso; un messaggio che non ci starebbe non parte.
# Il primo uso carica il modello dal disco nella scheda video: il tempo d'attesa di Ollama è più lungo.
TIMEOUT_OLLAMA = 300
OLLAMA_FINESTRA_MIN = 4096
OLLAMA_FINESTRA_MAX = 32768
OLLAMA_RISERVA_RISPOSTA = 4096   # token lasciati alla risposta, dentro la stessa finestra


def finestra_ollama(sistema: str, utente: str) -> int:
    """Token di finestra da chiedere a Ollama: messaggio stimato per eccesso (almeno 2 caratteri per token; in
    italiano e nel JSON sono di solito 3–4) più la riserva per la risposta, a multipli di 1024. Se non basta neppure il
    massimo, il messaggio non si invia: tagliarlo in silenzio è proprio il difetto da evitare."""
    stima = (len(sistema) + len(utente) + 1) // 2
    serve = -(-(stima + OLLAMA_RISERVA_RISPOSTA) // 1024) * 1024
    if serve > OLLAMA_FINESTRA_MAX:
        raise ErroreDominio(f"Ollama: il messaggio è troppo lungo per un modello sul tuo computer (circa {stima} token "
                            f"stimati, al massimo {OLLAMA_FINESTRA_MAX - OLLAMA_RISERVA_RISPOSTA}). Scegli meno documenti "
                            "o documenti più brevi e riprova.", 400)
    return max(OLLAMA_FINESTRA_MIN, serve)
ANTHROPIC_VERSION = "2023-06-01"
MAX_TOKEN_RISPOSTA = 8192


def ai_attiva() -> bool:
    return config.leggi_impostazioni().get("ai_attiva") is True


def richiedi_consenso(servizio: str, imp: dict) -> None:
    """G4-09 (audit giro 4): il consenso privacy si verifica nel punto in cui i dati partono e per il servizio che
    li riceve davvero, letto nello stesso momento: un cambio di servizio fra il controllo e l'invio non lo aggira.
    Tutti i servizi con chiamata diretta (OpenAI, Anthropic, Gemini, Ollama) richiedono l'avviso (G2-04)."""
    consensi = imp.get("ai_privacy_ok")
    if not isinstance(consensi, dict) or consensi.get(servizio) is not True:
        raise ErroreDominio(f"Prima del primo invio a {ETICHETTE.get(servizio, servizio)} conferma l'avviso sulla "
                            "privacy nella sezione Assistente AI.", 409)


def richiedi_ai_attiva() -> dict:
    """Restituisce le impostazioni se l'assistente è acceso, altrimenti rifiuta con messaggio (C28)."""
    imp = config.leggi_impostazioni()
    if imp.get("ai_attiva") is not True:
        raise ErroreDominio("L'assistente AI è spento. Accendilo nelle impostazioni se vuoi usarlo: "
                            "il programma funziona pienamente anche senza.", 409)
    return imp


def _pulisci(testo: str, chiave: str | None) -> str:
    testo = str(testo)
    if chiave:
        testo = testo.replace(chiave, "***")
    return " ".join(testo.split())[:300]


class _RifiutaRedirect(urllib.request.HTTPRedirectHandler):
    """G8-02 (audit giro 8): le API dei servizi non si seguono fuori dall'indirizzo chiamato: un redirect porterebbe
    altrove la richiesta con la chiave nelle intestazioni. Il 3xx diventa un errore."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _apri(req: urllib.request.Request, timeout: float):
    """Apre la richiesta senza seguire redirect. Per indirizzi locali ignora i proxy di sistema (Ollama in locale)."""
    host = urlsplit(req.full_url).hostname or ""
    gestori = [_RifiutaRedirect()]
    if host in ("127.0.0.1", "localhost", "::1"):
        gestori.append(urllib.request.ProxyHandler({}))
    return urllib.request.build_opener(*gestori).open(req, timeout=timeout)


HOST_LOCALI = {"127.0.0.1", "localhost", "::1"}


def url_locale(url: str) -> bool:
    """R09 (audit giro 1): nella v1 Ollama è ammesso solo sul computer stesso (indirizzo di loopback)."""
    from urllib.parse import urlsplit
    if not isinstance(url, str) or dominio.RE_CONTROLLO.search(url):  # G10-04, §4.2: solo testo ammesso
        return False
    # G52-03 (audit giro 52): un indirizzo base completo e valido: niente spazi, query, frammento o credenziali; la
    # porta, se c'è, è un numero valido (urlsplit da solo non lo controlla: lo fa l'accesso a .port)
    if not url or any(ch.isspace() for ch in url) or "?" in url or "#" in url:
        return False
    try:
        parti = urlsplit(url)
        porta = parti.port
        return (parti.scheme in ("http", "https") and (parti.hostname or "") in HOST_LOCALI
                and porta != 0 and not parti.netloc.endswith(":")
                and parti.username is None and parti.password is None
                # G53-01 (audit giro 53): anche il percorso deve essere valido (RFC 3986: solo caratteri ammessi, quindi
                # ASCII, e sequenze %HH complete); prima passava il controllo e falliva solo al momento della richiesta
                and _PERCORSO_URI.fullmatch(parti.path) is not None)
    except ValueError:
        return False


_PERCORSO_URI = re.compile(r"(?:[A-Za-z0-9._~!$&'()*+,;=:@/-]|%[0-9A-Fa-f]{2})*")  # G53-01: RFC 3986, §3.3


def _base(servizio: str) -> str:
    base = URL_BASE.get(servizio)
    if servizio == "ollama" and not base:
        # G52-03: l'indirizzo salvato, anche vuoto, non si sostituisce in silenzio (il predefinito vale solo se manca,
        # e lo mette già leggi_impostazioni)
        base = config.leggi_impostazioni()["ollama_url"]
        if not url_locale(base):
            raise ErroreDominio("Ollama si può usare solo sul tuo computer, con un indirizzo valido (per esempio "
                                "http://127.0.0.1:11434): un indirizzo di rete invierebbe i documenti fuori dal "
                                "computer. Controlla indirizzo e porta nelle impostazioni; nessuna richiesta è stata "
                                "inviata.")
    return base.rstrip("/")


def _dettaglio_errore(corpo: bytes, chiave: str | None) -> str:
    try:
        dati = dominio.carica_json(corpo.decode("utf-8", "replace"))  # G48-03, stessa forma: niente RecursionError
        err = dati.get("error") if isinstance(dati, dict) else None
        if isinstance(err, dict):
            err = err.get("message")
        if isinstance(err, str) and err.strip():
            return _pulisci(err, chiave)
    except (ValueError, AttributeError):
        pass
    return ""


def chiave_ammessa(chiave: str) -> bool:
    """G7-03 (audit giro 7): una chiave API è fatta solo di caratteri ASCII stampabili senza spazi; altrimenti finisce
    in un'intestazione HTTP non valida, e la libreria la riporta nel testo dell'errore."""
    return isinstance(chiave, str) and all(ch.isascii() and ch.isprintable() and not ch.isspace() for ch in chiave)


def _post(servizio: str, url: str, intestazioni: dict, corpo: dict, chiave: str | None, timeout: float | None = None) -> dict:
    nome = ETICHETTE[servizio]
    if chiave is not None and not chiave_ammessa(chiave):
        # G7-03 (audit giro 7): una chiave salvata prima del controllo, con caratteri non ammessi, non parte
        raise ErroreDominio(f"{nome}: la chiave salvata contiene caratteri non ammessi. Inseriscila di nuovo nelle "
                            "impostazioni dell'assistente.", 400)
    testata = {"Content-Type": "application/json", "User-Agent": f"{APP_SLUG}/{APP_VERSION}"}
    testata.update(intestazioni)
    try:
        req = urllib.request.Request(url, data=json.dumps(corpo).encode("utf-8"), headers=testata, method="POST")
        with _apri(req, timeout or TIMEOUT) as r:
            grezzo = r.read()
    except (ValueError, UnicodeError):
        # G7-03: la libreria HTTP mette nel testo dell'errore il valore dell'intestazione (cioè la chiave): non si
        # propaga, né si scrive
        raise ErroreDominio(f"{nome}: la richiesta non si può costruire (intestazioni o indirizzo non validi). "
                            "Controlla la chiave e le impostazioni dell'assistente.", 400) from None
    except urllib.error.HTTPError as e:
        try:
            detto = _dettaglio_errore(e.read(), chiave)
        except Exception:
            detto = ""
        extra = f" Dettaglio: {detto}" if detto else ""
        if 300 <= e.code < 400:
            raise ErroreDominio(f"{nome}: il servizio ha risposto con una redirezione (errore {e.code}), che il programma "
                                "non segue per non inviare la chiave a un altro indirizzo. Controlla l'indirizzo del "
                                "servizio.", 502)
        if e.code in (401, 403):
            raise ErroreDominio(f"{nome}: chiave non valida o senza permessi (errore {e.code}). "
                                f"Controlla la chiave nelle impostazioni dell'assistente.{extra}", 502)
        if e.code == 429:
            raise ErroreDominio(f"{nome}: quota esaurita o limite di richieste raggiunto (errore 429). "
                                f"Riprova fra qualche minuto o controlla il piano del servizio.{extra}", 502)
        if e.code == 404:
            if servizio == "ollama":
                # G54-03 (audit giro 54): un 404 dice che la risorsa non c'è, non quale: può mancare il modello, ma
                # anche essere sbagliato l'indirizzo (è ammesso un prefisso di percorso)
                raise ErroreDominio(f"Ollama: risorsa non trovata (errore 404) all'indirizzo {url}. Controlla "
                                    "l'indirizzo del servizio e il nome del modello nelle impostazioni; se il modello "
                                    f"non è installato, scaricalo con 'ollama pull <nome del modello>'.{extra}", 502)
            raise ErroreDominio(f"{nome}: modello o indirizzo non trovato (errore 404). "
                                f"Controlla il nome del modello nelle impostazioni.{extra}", 502)
        raise ErroreDominio(f"{nome}: il servizio ha risposto con errore {e.code}.{extra}", 502)
    except (TimeoutError, socket.timeout):
        raise ErroreDominio(f"{nome}: tempo scaduto ({timeout or TIMEOUT} secondi) senza risposta. Riprova.", 504)
    except urllib.error.URLError as e:
        if isinstance(e.reason, (TimeoutError, socket.timeout)):
            raise ErroreDominio(f"{nome}: tempo scaduto ({timeout or TIMEOUT} secondi) senza risposta. Riprova.", 504)
        _non_raggiungibile(servizio, url)
    except http.client.HTTPException:
        # G51-02 (audit giro 51): risposta interrotta o malformata a livello HTTP (IncompleteRead, BadStatusLine):
        # non si usa, e il testo dell'eccezione (che può contenere parte della risposta) non entra nel messaggio
        raise ErroreDominio(f"{nome}: risposta HTTP incompleta o non valida: non è stata usata. Riprova.", 502) from None
    except OSError:
        _non_raggiungibile(servizio, url)
    try:
        dati = dominio.carica_json(grezzo.decode("utf-8"))  # G48-02, G48-03, stessa forma
    except (ValueError, UnicodeDecodeError):
        raise ErroreDominio(f"{nome}: la risposta del servizio non è in un formato leggibile.", 502)
    if not isinstance(dati, dict):
        raise ErroreDominio(f"{nome}: la risposta del servizio non è in un formato atteso.", 502)
    return dati


def _non_raggiungibile(servizio: str, url: str):
    if servizio == "ollama":
        # G53-02 (audit giro 53): l'indirizzo è quello della richiesta fallita (non si rileggono le impostazioni, che
        # nel frattempo possono essere cambiate); un errore di connessione non prova che Ollama sia spento
        parti = urlsplit(url)
        base = f"{parti.scheme}://{parti.netloc}"
        raise ErroreDominio(f"Ollama non è raggiungibile all'indirizzo {base}. Controlla che sia avviato e che "
                            "indirizzo e porta nelle impostazioni siano corretti.", 502)
    raise ErroreDominio(f"{ETICHETTE[servizio]}: servizio non raggiungibile. Controlla la connessione a internet.", 502)


_CODICE_BLOCCO = re.compile(r"[A-Z][A-Z_]{0,39}")  # G22-03: forma chiusa dei codici di blocco mostrati


def _inatteso(servizio: str, cosa: str):
    raise ErroreDominio(f"{ETICHETTE[servizio]}: risposta inattesa ({cosa}).", 502)


# G47-02 (audit giro 47): il motivo per cui il servizio ha concluso la risposta, nei campi documentati di ciascuna API
# (OpenAI finish_reason, Anthropic stop_reason, Gemini finishReason, Ollama done_reason). Solo la conclusione regolare
# rende la risposta utilizzabile: un testo interrotto può essere JSON valido e passare lo schema pur essendo incompleto.
_CONCLUSIONE_REGOLARE = {"openai": "stop", "anthropic": "end_turn", "gemini": "STOP", "ollama": "stop"}
_CONCLUSIONE_PER_LUNGHEZZA = {"openai": "length", "anthropic": "max_tokens", "gemini": "MAX_TOKENS", "ollama": "length"}
_CODICE_CONCLUSIONE = re.compile(r"[A-Za-z][A-Za-z_]{0,39}")


def _richiedi_conclusione(servizio: str, motivo, chiave: str | None):
    """G47-02: nessun testo si usa se il servizio non dichiara di aver concluso regolarmente la risposta. Un motivo
    ricevuto entra nel messaggio solo in forma chiusa e senza la chiave, come per G22-03."""
    if motivo == _CONCLUSIONE_REGOLARE[servizio]:
        return
    if motivo == _CONCLUSIONE_PER_LUNGHEZZA[servizio]:
        raise ErroreDominio(f"{ETICHETTE[servizio]}: la risposta è stata interrotta perché ha raggiunto il limite di "
                            "lunghezza, quindi non è stata usata. Riprova con meno documenti o con documenti più brevi.",
                            502)
    if motivo is None:
        _inatteso(servizio, "manca il motivo di conclusione della risposta"
                  + ("; se usi una versione vecchia di Ollama, aggiornala" if servizio == "ollama" else ""))
    if isinstance(motivo, str) and _CODICE_CONCLUSIONE.fullmatch(motivo) and not (chiave and chiave in motivo):
        _inatteso(servizio, f"risposta non conclusa regolarmente: {motivo}")
    _inatteso(servizio, "risposta non conclusa regolarmente")


# ------------------------------------------------------------------ adattatori

def _unisci_testi(servizio: str, elementi, includi) -> str:
    """G10-07 (audit giro 10): testo di una risposta da un elenco di blocchi: l'elenco deve essere un elenco, ogni
    blocco scelto deve avere un testo di tipo testo; qualunque altra forma è una «risposta inattesa», mai un errore
    imprevisto."""
    if not isinstance(elementi, list):
        _inatteso(servizio, "elenco dei blocchi di testo non valido")
    testi = []
    for b in elementi:
        if not isinstance(b, dict):  # G20-02 (audit giro 20): nessun elemento saltato in silenzio
            _inatteso(servizio, "blocco della risposta non valido")
        if includi(b):
            t = b.get("text")
            if not isinstance(t, str):  # G20-02: un blocco scelto senza testo non è un testo vuoto
                _inatteso(servizio, "blocco di testo non valido")
            testi.append(t)
    return "".join(testi)


def _openai(sistema, utente, modello, chiave):
    dati = _post("openai", _base("openai") + "/chat/completions",
                 {"Authorization": f"Bearer {chiave}"},
                 {"model": modello,
                  "messages": [{"role": "system", "content": sistema}, {"role": "user", "content": utente}],
                  "response_format": {"type": "json_object"}}, chiave)
    try:
        scelta = dati["choices"][0]
    except (KeyError, IndexError, TypeError):
        _inatteso("openai", "manca choices[0].message.content")
    if not isinstance(scelta, dict):
        _inatteso("openai", "manca choices[0].message.content")
    _richiedi_conclusione("openai", scelta.get("finish_reason"), chiave)  # G47-02
    try:
        testo = scelta["message"]["content"]
    except (KeyError, TypeError):
        _inatteso("openai", "manca choices[0].message.content")
    if not isinstance(testo, str) or not testo.strip():
        _inatteso("openai", "testo vuoto")
    return testo


def _anthropic(sistema, utente, modello, chiave):
    dati = _post("anthropic", _base("anthropic") + "/v1/messages",
                 {"x-api-key": chiave, "anthropic-version": ANTHROPIC_VERSION},
                 {"model": modello, "max_tokens": MAX_TOKEN_RISPOSTA, "system": sistema,
                  "messages": [{"role": "user", "content": utente}]}, chiave)
    if not isinstance(dati, dict):
        _inatteso("anthropic", "manca content")
    _richiedi_conclusione("anthropic", dati.get("stop_reason"), chiave)  # G47-02
    blocchi = dati.get("content")
    if not isinstance(blocchi, list):
        _inatteso("anthropic", "manca content")
    testo = _unisci_testi("anthropic", blocchi, lambda b: b.get("type") == "text")
    if not testo.strip():
        _inatteso("anthropic", "nessun blocco di testo")
    return testo


def _gemini(sistema, utente, modello, chiave):
    dati = _post("gemini", f"{_base('gemini')}/models/{modello}:generateContent",
                 {"x-goog-api-key": chiave},
                 {"systemInstruction": {"parts": [{"text": sistema}]},
                  "contents": [{"role": "user", "parts": [{"text": utente}]}],
                  "generationConfig": {"responseMimeType": "application/json"}}, chiave)
    try:
        candidato = dati["candidates"][0]
    except (KeyError, IndexError, TypeError):
        feedback = dati.get("promptFeedback") if isinstance(dati, dict) else None
        blocco = feedback.get("blockReason") if isinstance(feedback, dict) else None
        if blocco is not None and blocco != "":
            # G22-03 (audit giro 22): un valore ricevuto dal servizio entra nel messaggio solo se è un codice in forma
            # chiusa (come quelli documentati, per esempio SAFETY) e non contiene la chiave; altrimenti non si mostra
            if isinstance(blocco, str) and _CODICE_BLOCCO.fullmatch(blocco) and not (chiave and chiave in blocco):
                _inatteso("gemini", f"richiesta bloccata: {blocco}")
            _inatteso("gemini", "richiesta bloccata dal servizio")
        _inatteso("gemini", "mancano candidates[0].content.parts")
    if not isinstance(candidato, dict):
        _inatteso("gemini", "mancano candidates[0].content.parts")
    _richiedi_conclusione("gemini", candidato.get("finishReason"), chiave)  # G47-02
    try:
        parti = candidato["content"]["parts"]
    except (KeyError, TypeError):
        _inatteso("gemini", "mancano candidates[0].content.parts")
    testo = _unisci_testi("gemini", parti, lambda p: not p.get("thought"))
    if not testo.strip():
        _inatteso("gemini", "testo vuoto")
    return testo


def _ollama(sistema, utente, modello, chiave):
    finestra = finestra_ollama(sistema, utente)  # D-114: prima di qualunque rete
    dati = _post("ollama", _base("ollama") + "/api/chat", {},
                 {"model": modello, "stream": False, "format": "json", "options": {"num_ctx": finestra},
                  "messages": [{"role": "system", "content": sistema}, {"role": "user", "content": utente}]}, None,
                 timeout=TIMEOUT_OLLAMA)
    if not isinstance(dati, dict) or dati.get("done") is not True:  # G47-02: con stream=False arriva una risposta finita
        _inatteso("ollama", "risposta non conclusa (done diverso da true)")
    _richiedi_conclusione("ollama", dati.get("done_reason"), chiave)  # G47-02
    try:
        testo = dati["message"]["content"]
    except (KeyError, TypeError):
        _inatteso("ollama", "manca message.content")
    if not isinstance(testo, str) or not testo.strip():
        _inatteso("ollama", "testo vuoto")
    return testo


_ADATTATORI = {"openai": _openai, "anthropic": _anthropic, "gemini": _gemini, "ollama": _ollama}


def chiama(servizio: str, sistema: str, utente: str, modello: str, chiave: str | None) -> str:
    """Una richiesta al servizio; restituisce il testo della risposta."""
    if servizio == "ponte":
        raise ErroreDominio("Con il ponte copia-incolla non ci sono chiamate dirette: usa ponte.prepara.")
    if servizio not in _ADATTATORI:
        raise ErroreDominio(f"Servizio AI sconosciuto: '{servizio}'. Valori ammessi: {', '.join(SERVIZI)}, ponte.")
    imp = richiedi_ai_attiva()
    richiedi_consenso(servizio, imp)
    if servizio in SERVIZI_CON_CHIAVE and not (chiave or "").strip():
        raise ErroreDominio(f"Manca la chiave per {ETICHETTE[servizio]}: inseriscila nelle impostazioni dell'assistente.")
    if not (modello or "").strip():
        raise ErroreDominio("Manca il nome del modello: impostalo nelle impostazioni dell'assistente.")
    return _ADATTATORI[servizio](sistema, utente, modello.strip(), chiave)
