"""Prove di discriminazione (disciplina §1): per ogni criterio perturba il codice di produzione,
verifica che il test diventi rosso per la ragione attesa, ripristina con verifica sha256, verifica il verde.

Uso: python strumenti/prova_discriminazione.py [ID ...]   (senza argomenti: tutte)
Esce con codice 0 solo se tutte le prove discriminano.
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

RADICE = Path(__file__).resolve().parents[1]
PROVE = json.loads((Path(__file__).with_name("prove_discriminazione.json")).read_text(encoding="utf-8"))


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def pytest(nodo: str) -> tuple[int, str]:
    # -B / PYTHONDONTWRITEBYTECODE: una perturbazione della stessa lunghezza scritta nello stesso secondo
    # lascerebbe in __pycache__ un .pyc che Python considera ancora valido dopo il ripristino.
    # G44-03 (audit giro 44): -B impedisce di scrivere i .pyc ma non di leggere quelli già presenti. Ogni esecuzione usa
    # quindi una cache dei compilati nuova e vuota (PYTHONPYCACHEPREFIX): nessun .pyc preesistente può sostituire il
    # sorgente perturbato o ripristinato.
    with tempfile.TemporaryDirectory(prefix="cache_prova_") as cache:
        env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONPYCACHEPREFIX": cache}
        r = subprocess.run([sys.executable, "-B", "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider", nodo],
                           cwd=RADICE, capture_output=True, text=True, timeout=600, env=env)
    return r.returncode, r.stdout + r.stderr


def esegui(prova: dict) -> dict:
    f = RADICE / prova["file"]
    originale = f.read_bytes()
    h0 = sha(f)
    testo = originale.decode("utf-8")
    if testo.count(prova["da"]) != 1:
        return {"id": prova["id"], "esito": "ERRORE", "dettaglio": f"perturbazione non univoca: {testo.count(prova['da'])} occorrenze"}
    try:
        f.write_text(testo.replace(prova["da"], prova["a"]), encoding="utf-8")
        cod, out = pytest(prova["test"])
        rosso = cod != 0
        attesi = prova["atteso"] if isinstance(prova["atteso"], list) else [prova["atteso"]]
        ragione = any(x in out for x in attesi)  # più ragioni ammesse solo se dichiarate nel JSON
    finally:
        f.write_bytes(originale)
    h1 = sha(f)
    cod2, out2 = pytest(prova["test"])
    ok = rosso and ragione and h0 == h1 and cod2 == 0
    extra = {} if ok else {"uscita_perturbata": [r for r in out.splitlines() if r.startswith(("E ", "FAILED", "ERROR"))][:8]}
    return {**extra, "id": prova["id"], "esito": "DISCRIMINA" if ok else "NON DISCRIMINA",
            "rosso": rosso, "ragione_attesa_trovata": ragione, "ripristino_identico": h0 == h1,
            "verde_dopo": cod2 == 0, "sha256": h1}


def main() -> int:
    scelte = set(sys.argv[1:])
    # G8-06 (audit giro 8): un id inesistente (anche in una selezione mista) è un errore, non «0/0 discriminano»
    sconosciute = scelte - {p["id"] for p in PROVE}
    if sconosciute:
        print("Identificativi di prova inesistenti: " + ", ".join(sorted(sconosciute)), file=sys.stderr)
        return 2
    selezionate = [p for p in PROVE if not scelte or p["id"] in scelte]
    if not selezionate:
        print("Nessuna prova selezionata.", file=sys.stderr)
        return 2
    esiti = [esegui(p) for p in selezionate]
    for e in esiti:
        print(json.dumps(e, ensure_ascii=False))
    falliti = [e for e in esiti if e["esito"] != "DISCRIMINA"]
    print(f"\n{len(esiti) - len(falliti)}/{len(esiti)} prove discriminano")
    return 1 if falliti else 0


if __name__ == "__main__":
    raise SystemExit(main())
