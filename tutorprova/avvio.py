"""Avvio del programma: istanza unica, server locale su 127.0.0.1, browser, registro, autotest."""

from __future__ import annotations

import argparse
import json
import os
import socket
import sys
import threading
import time
import traceback
import urllib.request
import webbrowser
from datetime import datetime
from pathlib import Path

from . import APP_NAME, APP_VERSION
from .dominio import ErroreDominio

HOST = "127.0.0.1"  # C30: l'unico indirizzo ammesso
NOME_BLOCCO = "istanza.lock"
NOME_REGISTRO = "registro.log"
MAX_REGISTRO = 1024 * 1024  # 1 MB


# ----------------------------------------------------------------------------- registro

def percorso_registro() -> Path:
    from . import config
    return config.cartella_dati() / NOME_REGISTRO


def scrivi_registro(riga: str) -> bool:
    """Aggiunge una riga a registro.log; oltre 1 MB il file vecchio diventa registro.log.1.

    G58-03 (audit giro 58): restituisce se la riga è stata scritta, così un messaggio non dice «dettagli nel
    registro» quando la scrittura è fallita."""
    try:
        p = percorso_registro()
        if p.exists() and p.stat().st_size > MAX_REGISTRO:
            vecchio = p.with_name(p.name + ".1")
            os.replace(p, vecchio)
        with open(p, "a", encoding="utf-8") as f:
            f.write(f"{datetime.now().isoformat(timespec='seconds')} {riga}\n")
        return True
    except (OSError, ErroreDominio):
        # il registro non deve mai far fallire l'avvio. G69-02 (§4.2, trovato dall'autore): ora anche la cartella dei
        # dati non preparabile arriva qui come ErroreDominio, e il messaggio d'errore d'avvio deve comunque uscire
        return False


def _stampa(riga: str) -> None:
    if sys.stdout is not None:  # con console=False su Windows stdout può essere None
        try:
            print(riga, flush=True)
        except (OSError, ValueError):
            pass


def mostra_errore(messaggio: str) -> None:
    """Finestra di messaggio tkinter se disponibile (nell'eseguibile senza console)."""
    try:
        import tkinter
        from tkinter import messagebox
        radice = tkinter.Tk()
        radice.withdraw()
        messagebox.showerror(APP_NAME, messaggio)
        radice.destroy()
    except Exception:
        if sys.stderr is not None:
            try:
                print(messaggio, file=sys.stderr)
            except (OSError, ValueError):
                pass


# ----------------------------------------------------------------------------- porta e blocco

def scegli_porta(preferita: int | None = None, host: str = HOST) -> int:
    """Porta libera su 127.0.0.1. Con `preferita` la usa se libera, altrimenti ne sceglie un'altra."""
    _controlla_host(host)
    if preferita:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind((host, preferita))
                return preferita
            except OSError:
                pass
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((host, 0))
        return s.getsockname()[1]


def _controlla_host(host: str) -> None:
    if host != HOST:
        raise ErroreDominio(
            f"Indirizzo '{host}' non consentito: il programma ascolta solo su {HOST}.", 400)


def percorso_blocco() -> Path:
    from . import config
    return config.cartella_dati() / NOME_BLOCCO


class _SenzaRedirezioni(urllib.request.HTTPRedirectHandler):
    """G53-04: il controllo dell'istanza non segue redirezioni (risponde chi è su quella porta, o nessuno)."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def leggi_salute(porta: int, timeout: float = 2.0) -> dict | None:
    """Risposta di /api/salute su 127.0.0.1:porta, solo se viene da questo programma; altrimenti None.

    G53-04 (audit giro 53): prima bastava {"ok": true}, quindi un altro servizio locale sulla porta di un blocco
    orfano veniva preso per un'istanza del programma (si apriva il suo indirizzo e il programma non partiva). Ora
    servono anche il nome dell'applicazione e una versione; la richiesta va diretta a 127.0.0.1 (senza proxy) e non
    segue redirezioni. Non è un'autenticazione contro un processo locale deliberatamente ostile."""
    from .dominio import carica_json
    try:
        apri = urllib.request.build_opener(urllib.request.ProxyHandler({}), _SenzaRedirezioni())
        with apri.open(f"http://{HOST}:{porta}/api/salute", timeout=timeout) as r:
            dati = carica_json(r.read().decode("utf-8"))
    except Exception:
        return None
    if (not isinstance(dati, dict) or dati.get("ok") is not True or dati.get("app") != APP_NAME
            or not isinstance(dati.get("versione"), str) or not dati["versione"]):
        return None
    return dati


def risponde_salute(porta: int, timeout: float = 2.0) -> bool:
    """Vero se su 127.0.0.1:porta c'è un'istanza di questo programma che risponde a /api/salute."""
    return leggi_salute(porta, timeout) is not None


def leggi_blocco() -> int | None:
    """Porta scritta nel file di blocco, o None se il file manca o non è valido (allora il blocco è orfano).

    G53-05 (audit giro 53): solo un intero JSON vero fra 1 e 65535, letto con la decodifica rigorosa; prima un
    valore come 1e309 faceva cadere l'avvio, e booleani o numeri con la virgola diventavano una porta."""
    from .dominio import carica_json
    try:
        dati = carica_json(percorso_blocco().read_text(encoding="utf-8"))
    except (OSError, ValueError, ErroreDominio):   # G69-02 (§4.2): cartella dei dati non preparabile
        return None
    porta = dati.get("porta") if isinstance(dati, dict) else None
    if type(porta) is not int or not 1 <= porta <= 65535:
        return None
    return porta


def istanza_attiva() -> int | None:
    """Porta dell'altra istanza viva, o None. Un blocco orfano (porta muta) viene ignorato."""
    porta = leggi_blocco()
    if porta is not None and risponde_salute(porta):
        return porta
    return None


def scrivi_blocco(porta: int) -> None:
    p = percorso_blocco()
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps({"porta": porta, "pid": os.getpid()}), encoding="utf-8")
    os.replace(tmp, p)


class BloccoProcesso:
    """R16 (audit giro 1): blocco esclusivo del sistema operativo su `avvio.lock`, tenuto per tutta la vita
    del processo. È atomico (due avvii simultanei non possono averlo entrambi) e il sistema lo rilascia da sé
    se il programma si chiude male, quindi non lascia blocchi orfani."""

    def __init__(self, percorso: Path):
        self.percorso = percorso
        self._f = None

    def acquisisci(self) -> bool:
        f = open(self.percorso, "a+b")
        try:
            f.seek(0)
            if sys.platform == "win32":
                import msvcrt
                msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(f.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            f.close()
            return False
        self._f = f
        return True

    def rilascia(self) -> None:
        if self._f is not None:
            try:
                if sys.platform == "win32":
                    import msvcrt
                    self._f.seek(0)
                    msvcrt.locking(self._f.fileno(), msvcrt.LK_UNLCK, 1)
                else:
                    import fcntl
                    fcntl.flock(self._f.fileno(), fcntl.LOCK_UN)
            except OSError:
                pass
            self._f.close()
            self._f = None


def percorso_blocco_processo() -> Path:
    from . import config
    return config.cartella_dati() / "avvio.lock"


def rimuovi_blocco(porta: int) -> None:
    """Toglie il blocco solo se è nostro (non quello di un'altra istanza subentrata)."""
    if leggi_blocco() == porta:
        try:
            percorso_blocco().unlink()
        except (OSError, ErroreDominio):   # G69-02 (§4.2)
            pass


# ----------------------------------------------------------------------------- server

class Istanza:
    """Server waitress in un thread + archivio. Una sola per processo."""

    def __init__(self, archivio, server, porta: int):
        self.archivio = archivio
        self.server = server
        self.porta = porta
        self.thread: threading.Thread | None = None
        self.fermato = threading.Event()
        self._chiusura = threading.Lock()
        self._chiuso = False
        self._ferma_ciclo = threading.Event()

    def ciclo(self) -> None:
        """Ciclo di waitress interrompibile: prima di chiudere i socket si esce dal ciclo, così su macOS
        `select()` non trova descrittori già chiusi (EBADF visto in CI, rev05)."""
        from waitress import wasyncore
        adj = getattr(self.server, "adj", None)
        while not self._ferma_ciclo.is_set():
            wasyncore.loop(timeout=0.2, map=self.server._map,
                           use_poll=bool(getattr(adj, "asyncore_use_poll", False)), count=1)

    def chiudi(self) -> None:
        with self._chiusura:
            if self._chiuso:
                return
            self._chiuso = True
        self._ferma_ciclo.set()
        if self.thread is not None and self.thread is not threading.current_thread():
            self.thread.join(timeout=3)
        try:
            self.server.close()
        except Exception:
            pass
        try:
            self.archivio.chiudi()
        except Exception:
            pass
        self.fermato.set()


_corrente: Istanza | None = None


def avvia_server(porta: int | None = None, host: str = HOST) -> Istanza:
    """Apre l'archivio, crea l'app e la serve con waitress in un thread. Solo su 127.0.0.1."""
    global _corrente
    _controlla_host(host)
    import waitress
    from . import config
    from .db import Archivio
    from .server import create_app

    porta = scegli_porta(porta, host)
    archivio = Archivio(config.percorso_archivio())
    server = None
    try:
        app = create_app(archivio, porta)
        server = waitress.create_server(app, host=host, port=porta, threads=8, ident=None)
        istanza = Istanza(archivio, server, porta)
        istanza.thread = threading.Thread(target=istanza.ciclo, name="waitress", daemon=True)
        istanza.thread.start()
    except BaseException:
        # G55-02 (audit giro 55): se la costruzione dell'app o del server fallisce, ciò che è già stato aperto si
        # chiude qui (il chiamante non riceve nessuna istanza da chiudere)
        if server is not None:
            try:
                server.close()
            except Exception:
                pass
        archivio.chiudi()
        raise
    app.config["ARRESTO"] = richiedi_arresto
    _corrente = istanza
    return istanza


def richiedi_arresto() -> None:
    """Chiude server e archivio. Ritorna subito: la chiusura avviene in un thread a parte,
    così la risposta HTTP che l'ha chiesta può ancora partire."""
    istanza = _corrente
    if istanza is None:
        return

    def _chiudi():
        time.sleep(0.2)
        istanza.chiudi()

    threading.Thread(target=_chiudi, name="arresto", daemon=True).start()


def _attendi_salute(porta: int, secondi: float = 15.0) -> bool:
    fine = time.monotonic() + secondi
    while time.monotonic() < fine:
        if risponde_salute(porta):
            return True
        time.sleep(0.1)
    return False


# ----------------------------------------------------------------------------- autotest

def autotest() -> int:
    """Avvia il server su porta libera, interroga /api/salute, stampa AUTOTEST OK <versione>."""
    istanza = None
    try:
        istanza = avvia_server(None)
        url = f"http://{HOST}:{istanza.porta}/api/salute"
        if not _attendi_salute(istanza.porta):
            raise RuntimeError(f"nessuna risposta da {url}")
        dati = leggi_salute(istanza.porta, timeout=5)
        if dati is None:
            raise RuntimeError(f"risposta inattesa da {url}")
        # G53-04: la versione deve esserci ed essere quella di questo programma (niente ripiego su APP_VERSION)
        if dati["versione"] != APP_VERSION:
            raise RuntimeError(f"versione inattesa da {url}: {dati['versione']} (attesa {APP_VERSION})")
        riga = f"AUTOTEST OK {dati['versione']}"
        _stampa(riga)
        scrivi_registro(riga)
        return 0
    except Exception as e:
        riga = f"AUTOTEST FALLITO: {e}"
        _stampa(riga)
        scrivi_registro(riga + "\n" + traceback.format_exc())
        return 1
    finally:
        if istanza is not None:
            istanza.chiudi()


# ----------------------------------------------------------------------------- principale

def _argomenti(argv: list[str] | None) -> argparse.Namespace:
    p = argparse.ArgumentParser(prog="tutorprova", description=APP_NAME)
    p.add_argument("--autotest", action="store_true", help="prova di avvio: stampa AUTOTEST OK ed esce")
    p.add_argument("--dati", metavar="CARTELLA", help="cartella dei dati (imposta TUTORPROVA_DATI)")
    p.add_argument("--porta", type=int, metavar="N", help="porta preferita su 127.0.0.1")
    p.add_argument("--senza-browser", action="store_true", help="non aprire il browser")
    return p.parse_args(argv)


def principale(argv: list[str] | None = None) -> int:
    args = _argomenti(argv)
    if args.dati:
        os.environ["TUTORPROVA_DATI"] = str(Path(args.dati).expanduser())
    try:
        if args.autotest:
            return autotest()
        return _esegui(args)
    except Exception as e:
        testo = f"Errore di avvio: {e}"
        scritto = scrivi_registro(testo + "\n" + traceback.format_exc())
        mostra_errore(f"{testo}\n\n" + (f"Dettagli in {NOME_REGISTRO}." if scritto else
                                          f"Non è stato possibile scrivere i dettagli in {NOME_REGISTRO}."))
        return 1


def _apri_browser(url: str) -> bool:
    """Apre l'interfaccia nel browser; se non ci riesce lo dice, con l'indirizzo da aprire a mano.

    G54-01 (audit giro 54): webbrowser.open può fallire restituendo un valore falso, senza eccezioni; prima il
    fallimento era muto e, con un'istanza già aperta, il programma usciva con 0."""
    try:
        aperto = bool(webbrowser.open(url))
    except Exception:
        aperto = False
    if not aperto:
        testo = f"Non sono riuscito ad aprire il browser. Apri tu questo indirizzo: {url}"
        scrivi_registro(testo)
        mostra_errore(testo)
    return aperto


def _esegui(args: argparse.Namespace) -> int:
    esistente = istanza_attiva()
    if esistente is not None:
        scrivi_registro(f"Istanza già attiva sulla porta {esistente}: apro solo il browser.")
        if not args.senza_browser and not _apri_browser(f"http://{HOST}:{esistente}/"):
            return 1
        return 0

    blocco = BloccoProcesso(percorso_blocco_processo())
    if not blocco.acquisisci():
        # un'altra istanza sta partendo in questo momento: aspetto che risponda e apro solo il browser
        for _ in range(30):
            esistente = istanza_attiva()
            if esistente is not None:
                scrivi_registro(f"Istanza in avvio sulla porta {esistente}: apro solo il browser.")
                if not args.senza_browser and not _apri_browser(f"http://{HOST}:{esistente}/"):
                    return 1
                return 0
            time.sleep(0.5)
        raise RuntimeError("un'altra copia del programma sta partendo ma non risponde: riprova tra poco")

    # G54-02 (audit giro 54): avvio del server e scrittura del blocco stanno nello stesso perimetro di pulizia; prima
    # un errore nella scrittura del blocco lasciava server e blocco del processo senza chiusura esplicita. I finally
    # annidati rilasciano il blocco anche se la chiusura del server fallisce.
    istanza = None
    try:
        istanza = avvia_server(args.porta)
        scrivi_blocco(istanza.porta)
        if not _attendi_salute(istanza.porta):
            raise RuntimeError("il server locale non risponde dopo l'avvio")
        url = f"http://{HOST}:{istanza.porta}/"
        scrivi_registro(f"Avviato {APP_NAME} {APP_VERSION} su {url}")
        if not args.senza_browser:
            _apri_browser(url)   # se non si apre, il server resta avviato e il messaggio dice l'indirizzo
        try:
            while not istanza.fermato.wait(0.5):
                pass
        except KeyboardInterrupt:
            pass
    finally:
        try:
            if istanza is not None:
                try:
                    istanza.chiudi()
                finally:
                    rimuovi_blocco(istanza.porta)
        finally:
            blocco.rilascia()
    scrivi_registro("Arresto regolare.")
    return 0
