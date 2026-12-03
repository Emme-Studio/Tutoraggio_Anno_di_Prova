"""Server HTTP locale (solo 127.0.0.1). Le rotte di dominio sono registrate da `rotte.py`."""

from __future__ import annotations

from pathlib import Path

from flask import Flask, jsonify, request

from . import APP_NAME, APP_VERSION
from .db import Archivio, ErroreArchivio
from .dominio import ErroreDominio

STATIC = Path(__file__).resolve().parent / "static"


def create_app(archivio: Archivio, porta: int | None = None) -> Flask:
    app = Flask(__name__, static_folder=str(STATIC), static_url_path="/static")
    app.config["ARCHIVIO"] = archivio
    app.config["PORTA"] = porta
    app.config["MAX_CONTENT_LENGTH"] = 200 * 1024 * 1024

    @app.before_request
    def _protezione_locale():
        # C30: un sito web aperto nel browser non deve poter chiamare l'API locale.
        host = (request.host or "").split(":")[0]
        if host not in ("127.0.0.1", "localhost"):
            return jsonify(errore="Host non consentito."), 403
        origin = request.headers.get("Origin")
        if origin is not None:
            consentite = {f"http://127.0.0.1:{porta}", f"http://localhost:{porta}"} if porta else set()
            if porta is None:
                consentite = {f"http://{request.host}"}
            if origin not in consentite:
                return jsonify(errore="Origine non consentita."), 403
        if request.method in ("POST", "PUT", "PATCH", "DELETE") and request.path.startswith("/api/"):
            # Richiesta "non semplice": il browser blocca le richieste cross-site con questa intestazione.
            if request.headers.get("X-TutorProva") != "1":
                return jsonify(errore="Intestazione di sicurezza mancante."), 403

    @app.errorhandler(ErroreDominio)
    def _errore_dominio(e: ErroreDominio):
        return jsonify(errore=e.messaggio), e.codice

    @app.errorhandler(ErroreArchivio)
    def _errore_archivio(e: ErroreArchivio):
        # G57-02 (audit giro 57): l'errore controllato dell'archivio porta un'indicazione di recupero: si mostra
        return jsonify(errore=e.messaggio), e.codice

    @app.get("/api/salute")
    def salute():
        return jsonify(ok=True, app=APP_NAME, versione=APP_VERSION)

    @app.get("/")
    def indice():
        return app.send_static_file("index.html")

    # R17 (audit giro 1): un errore di importazione delle rotte deve fermare l'avvio, non lasciare in piedi
    # un server che risponde a /api/salute ma non ha le funzioni.
    from .rotte import registra
    registra(app)
    return app
