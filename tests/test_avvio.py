"""Test di avvio: istanza unica, porta su 127.0.0.1, autotest, arresto, struttura dei workflow (C30, C33, C34)."""

import json
import socket
import subprocess
import sys
import threading
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import pytest

from tutorprova import APP_NAME, APP_VERSION, avvio
from tutorprova.dominio import ErroreDominio

RADICE = Path(__file__).resolve().parents[1]


class _SaluteFinta(BaseHTTPRequestHandler):
    """Un'altra istanza del programma (G53-04, audit giro 53: prima rispondeva "app": "finta", e il test richiedeva che
    un'applicazione estranea fosse presa per un'istanza; il caso estraneo è ora in tests/test_giro53.py)."""
    def do_GET(self):
        corpo = json.dumps({"ok": True, "app": APP_NAME, "versione": APP_VERSION}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def log_message(self, *a):
        pass


@pytest.fixture
def server_finto():
    srv = HTTPServer(("127.0.0.1", 0), _SaluteFinta)
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    yield srv.server_address[1]
    srv.shutdown()
    srv.server_close()


def _porta_chiusa() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def _ip_non_loopback():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("192.0.2.1", 9))  # nessun pacchetto inviato: serve solo a scegliere l'interfaccia
            ip = s.getsockname()[0]
    except OSError:
        return None
    return None if ip.startswith("127.") or ip == "0.0.0.0" else ip


# ------------------------------------------------------------------ porta e host (C30)

def test_porta_su_loopback():
    p = avvio.scegli_porta()
    assert 1024 <= p <= 65535
    with socket.socket() as s:
        s.bind(("127.0.0.1", p))  # libera davvero


def test_porta_preferita_occupata_ne_sceglie_un_altra():
    with socket.socket() as occupante:
        occupante.bind(("127.0.0.1", 0))
        occupante.listen()
        p_occ = occupante.getsockname()[1]
        assert avvio.scegli_porta(p_occ) != p_occ


@pytest.mark.parametrize("host", ["0.0.0.0", "192.168.1.5", "localhost", "::"])
def test_host_diverso_da_loopback_rifiutato(host, cartella_dati):
    with pytest.raises(ErroreDominio) as e:
        avvio.scegli_porta(host=host)
    assert "non consentito" in e.value.messaggio
    with pytest.raises(ErroreDominio):
        avvio.avvia_server(None, host=host)


def test_server_avviato_non_risponde_fuori_da_loopback(cartella_dati):
    ip = _ip_non_loopback()
    istanza = avvio.avvia_server(None)
    try:
        assert avvio._attendi_salute(istanza.porta)
        assert istanza.server.effective_host == "127.0.0.1"
        if ip is None:
            pytest.skip("la macchina non ha un indirizzo non di loopback: prova di rete non eseguibile qui")
        with pytest.raises(OSError):
            urllib.request.urlopen(f"http://{ip}:{istanza.porta}/api/salute", timeout=2)
    finally:
        istanza.chiudi()


# ------------------------------------------------------------------ istanza unica

def test_blocco_orfano_ignorato_e_sovrascritto(cartella_dati):
    morta = _porta_chiusa()
    avvio.scrivi_blocco(morta)
    assert avvio.leggi_blocco() == morta
    assert avvio.istanza_attiva() is None
    istanza = avvio.avvia_server(None)
    try:
        avvio.scrivi_blocco(istanza.porta)
        assert avvio.leggi_blocco() == istanza.porta
        assert avvio.istanza_attiva() == istanza.porta
    finally:
        istanza.chiudi()


def test_blocco_corrotto_ignorato(cartella_dati):
    avvio.percorso_blocco().write_text("non è json", encoding="utf-8")
    assert avvio.leggi_blocco() is None
    assert avvio.istanza_attiva() is None


def test_blocco_valido_apre_solo_il_browser(cartella_dati, server_finto, monkeypatch):
    avvio.scrivi_blocco(server_finto)
    aperti = []
    monkeypatch.setattr(avvio.webbrowser, "open", lambda url: aperti.append(url) or True)  # G54-01: aperto

    def _non_deve_partire(*a, **k):
        raise AssertionError("non deve avviare una seconda istanza")

    monkeypatch.setattr(avvio, "avvia_server", _non_deve_partire)
    assert avvio.principale(["--dati", str(cartella_dati)]) == 0
    assert aperti == [f"http://127.0.0.1:{server_finto}/"]


def test_seconda_istanza_vera_non_parte(cartella_dati, monkeypatch):
    prima = avvio.avvia_server(None)
    try:
        avvio.scrivi_blocco(prima.porta)
        aperti = []
        monkeypatch.setattr(avvio.webbrowser, "open", lambda url: aperti.append(url) or True)  # G54-01: aperto
        assert avvio.principale(["--dati", str(cartella_dati)]) == 0
        assert aperti == [f"http://127.0.0.1:{prima.porta}/"]
    finally:
        prima.chiudi()


# ------------------------------------------------------------------ arresto

def test_arresto_registrato_e_chiude_server(cartella_dati):
    istanza = avvio.avvia_server(None)
    try:
        assert avvio._attendi_salute(istanza.porta)
        avvio.richiedi_arresto()
        assert istanza.fermato.wait(5), "richiedi_arresto non ha fermato l'istanza"
        assert not avvio.risponde_salute(istanza.porta, timeout=1)
    finally:
        istanza.chiudi()


def test_arresto_in_app_config(cartella_dati, monkeypatch):
    viste = {}
    from tutorprova import server as modulo_server
    originale = modulo_server.create_app

    def spia(archivio, porta=None):
        app = originale(archivio, porta)
        viste["app"] = app
        return app

    monkeypatch.setattr(modulo_server, "create_app", spia)
    istanza = avvio.avvia_server(None)
    try:
        assert viste["app"].config["ARRESTO"] is avvio.richiedi_arresto
    finally:
        istanza.chiudi()


# ------------------------------------------------------------------ autotest in processo separato (C34 su Linux)

def test_autotest_processo(tmp_path):
    dati = tmp_path / "dati"
    r = subprocess.run(
        [sys.executable, "-m", "tutorprova", "--autotest", "--dati", str(dati), "--senza-browser"],
        cwd=RADICE, capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stdout + r.stderr
    assert f"AUTOTEST OK {APP_VERSION}" in r.stdout
    assert f"AUTOTEST OK {APP_VERSION}" in (dati / "registro.log").read_text(encoding="utf-8")


def test_autotest_fallisce_con_codice_1(cartella_dati, monkeypatch):
    monkeypatch.setattr(avvio, "_attendi_salute", lambda *a, **k: False)
    assert avvio.principale(["--autotest", "--dati", str(cartella_dati)]) == 1
    assert "AUTOTEST FALLITO" in avvio.percorso_registro().read_text(encoding="utf-8")


# ------------------------------------------------------------------ registro

def test_registro_ruota_oltre_1mb(cartella_dati):
    p = avvio.percorso_registro()
    p.write_bytes(b"x" * (avvio.MAX_REGISTRO + 10))
    avvio.scrivi_registro("nuova riga")
    assert p.stat().st_size < 1000
    assert p.with_name(p.name + ".1").stat().st_size > avvio.MAX_REGISTRO
    assert "nuova riga" in p.read_text(encoding="utf-8")


# ------------------------------------------------------------------ struttura workflow e spec

def _carica_yaml(nome):
    yaml = pytest.importorskip("yaml")
    return yaml.safe_load((RADICE / ".github" / "workflows" / nome).read_text(encoding="utf-8"))


def test_ci_yml_struttura():
    d = _carica_yaml("ci.yml")
    on = d.get("on", d.get(True))
    assert set(on["push"]["branches"]) == {"sviluppo", "main"}
    assert set(on["pull_request"]["branches"]) == {"sviluppo", "main"}
    job = d["jobs"]["test"]
    assert set(job["strategy"]["matrix"]["os"]) == {"ubuntu-latest", "windows-latest", "macos-latest"}
    testo = (RADICE / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    assert "3.12" in testo and "requirements-dev.txt" in testo
    assert "playwright install --with-deps chromium" in testo
    assert "pytest -q" in testo and "--junitxml" in testo and "upload-artifact" in testo


def test_build_yml_struttura():
    d = _carica_yaml("build.yml")
    on = d.get("on", d.get(True))
    assert on["push"]["branches"] == ["sviluppo"] and "workflow_dispatch" in on
    jobs = d["jobs"]
    assert jobs["windows"]["runs-on"] == "windows-latest"
    assert jobs["macos"]["runs-on"] == "macos-latest"
    assert jobs["macos"]["needs"] == "windows"  # D-003
    testo = (RADICE / ".github" / "workflows" / "build.yml").read_text(encoding="utf-8")
    assert "--autotest" in testo and "SHA256SUMS.txt" in testo
    assert "ditto -c -k --keepParent" in testo
    assert "Contents/MacOS/TutorProva" in testo
    assert "gh release" not in testo and "action-gh-release" not in testo  # D-009: solo artefatti


def test_spec_senza_nome_scritto_a_mano():
    spec = (RADICE / "packaging" / "tutorprova.spec").read_text(encoding="utf-8")
    from tutorprova import APP_NAME
    assert APP_NAME not in spec
    for voce in ("waitress", "keyring.backends.Windows", "keyring.backends.macOS", "pypdf", "docx",
                 "openpyxl", "tutorprova/static", "APP_SLUG", "LSUIElement", "console=False"):
        assert voce in spec, voce


def test_blocco_processo_esclusivo(cartella_dati):
    """R16 (audit giro 1): il blocco del sistema operativo è esclusivo e si rilascia."""
    p = avvio.percorso_blocco_processo()
    a, b = avvio.BloccoProcesso(p), avvio.BloccoProcesso(p)
    assert a.acquisisci() is True
    assert b.acquisisci() is False
    a.rilascia()
    assert b.acquisisci() is True
    b.rilascia()


def test_avvio_concorrente_senza_seconda_istanza(cartella_dati, server_finto, monkeypatch):
    """R16: se un'altra istanza tiene il blocco (sta partendo), non si avvia un secondo server: si aspetta
    che risponda e si apre solo il browser."""
    tenuto = avvio.BloccoProcesso(avvio.percorso_blocco_processo())
    assert tenuto.acquisisci()
    try:
        chiamate = {"n": 0}
        vera = avvio.istanza_attiva

        def lenta():  # la prima volta l'altra istanza non risponde ancora
            chiamate["n"] += 1
            return None if chiamate["n"] == 1 else server_finto
        monkeypatch.setattr(avvio, "istanza_attiva", lenta)
        monkeypatch.setattr(avvio.time, "sleep", lambda s: None)
        monkeypatch.setattr(avvio, "avvia_server", lambda *a, **k: (_ for _ in ()).throw(AssertionError("seconda istanza")))
        aperti = []
        monkeypatch.setattr(avvio.webbrowser, "open", lambda url: aperti.append(url) or True)  # G54-01: aperto
        assert avvio.principale(["--dati", str(cartella_dati)]) == 0
        assert aperti == [f"http://127.0.0.1:{server_finto}/"]
    finally:
        tenuto.rilascia()


def test_chiusura_senza_eccezioni_nel_thread(cartella_dati):
    """Trovato dalla CI su macOS (rev05): chiudere i socket con il ciclo di waitress ancora in select()
    produceva EBADF nel thread. Ora il ciclo si ferma prima e nessuna eccezione esce dal thread."""
    import threading
    errori = []
    vecchio = threading.excepthook
    threading.excepthook = lambda a: errori.append(a.exc_value)
    try:
        ist = avvio.avvia_server(None)
        assert avvio.risponde_salute(ist.porta)
        ist.chiudi()
        ist.thread.join(timeout=5)
        assert not ist.thread.is_alive()
        assert not avvio.risponde_salute(ist.porta, timeout=0.5)
    finally:
        threading.excepthook = vecchio
    assert errori == []
