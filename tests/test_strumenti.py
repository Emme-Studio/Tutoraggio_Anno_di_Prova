"""Strumenti di sviluppo: il generatore del pacchetto di audit (G2-11, G3-12)."""

import importlib.util
import shutil
import subprocess
from pathlib import Path

import pytest

RADICE = Path(__file__).resolve().parents[1]


def _modulo():
    spec = importlib.util.spec_from_file_location("pacchetto_audit", RADICE / "strumenti" / "pacchetto_audit.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


@pytest.mark.skipif(shutil.which("git") is None, reason="git non disponibile")
def test_g3_12_file_tracciato_eliminato_blocca_il_pacchetto(tmp_path):
    m = _modulo()
    r = tmp_path / "repo"
    (r / "tutorprova").mkdir(parents=True)
    (r / "LAVORI").mkdir()
    (r / "tutorprova" / "a.py").write_text("x = 1\n", encoding="utf-8")
    (r / "LAVORI" / "nota.md").write_text("n\n", encoding="utf-8")
    g = lambda *a: subprocess.run(["git", *a], cwd=r, check=True, capture_output=True)  # noqa: E731
    g("init", "-q")
    g("-c", "user.email=t@t", "-c", "user.name=t", "add", "-A")
    g("-c", "user.email=t@t", "-c", "user.name=t", "commit", "-q", "-m", "x")
    assert m.stato_git(r) == ""
    (r / "tutorprova" / "a.py").unlink()                 # tracciato ed eliminato, senza commit
    assert "a.py" in m.stato_git(r)
    g("checkout", "--", "tutorprova/a.py")
    (r / "LAVORI" / "nuovo.md").write_text("x\n", encoding="utf-8")   # non tracciato in LAVORI
    assert "nuovo.md" in m.stato_git(r)
