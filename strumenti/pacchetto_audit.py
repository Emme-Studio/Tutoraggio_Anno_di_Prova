"""Costruisce il pacchetto di audit avversariale (skill audit-avversariale-multi-ai).

Uso: python strumenti/pacchetto_audit.py <giro> [--tabella-rimediazione FILE.md]
Uscita: LAVORI/AUDIT/giro<k>/ con codice.zip, CONTESTO.md, PROMPT.md, MANIFEST.json.
Tutte le quantità scritte nel contesto sono contate sui file reali (E5), non dichiarate.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import zipfile
from datetime import date
from pathlib import Path

RADICE = Path(__file__).resolve().parents[1]
INCLUSI = ["tutorprova", "tests", "docs", "packaging", ".github", "strumenti", "requirements.txt",
           "requirements-dev.txt", "LICENSE", "README.md"]
ESCLUSI_PARTI = {"__pycache__", ".pytest_cache"}
LIMITE_BYTE = 3_800_000  # limite di caricamento per chiamata dello strumento Chrome


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def stato_git(radice: Path) -> str:
    """G3-12 (audit giro 3): il controllo copre l'intero ambito del pacchetto (cartelle incluse e LAVORI), non solo
    i file che esistono sul disco: così un file tracciato ma eliminato senza commit blocca la generazione.
    Restituisce l'elenco delle modifiche non registrate (vuoto = pulito)."""
    ambito = [x for x in [*INCLUSI, "LAVORI"] if (radice / x).exists() or subprocess.run(
        ["git", "ls-files", "--", x], cwd=radice, capture_output=True, text=True).stdout.strip()]
    return subprocess.run(["git", "status", "--porcelain", "--untracked-files=all", "--", *ambito],
                          cwd=radice, capture_output=True, text=True, check=True).stdout.strip()


def file_inclusi() -> list[Path]:
    out = []
    # R15 (audit giro 1): le evidenze di sviluppo citate dalla documentazione (incarichi, esiti, bivi dei
    # subagenti) fanno parte del pacchetto; le schermate e i pacchetti di audit no.
    for f in sorted((RADICE / "LAVORI").rglob("*")):
        # G10-08 (audit giro 10): anche i registri .txt (per esempio i test rossi sul commit auditato), citati
        # dalla documentazione come evidenza
        if not f.is_file() or f.suffix not in (".md", ".json", ".txt"):
            continue
        if "AUDIT" in f.parts and f.name in ("CONTESTO.md", "PROMPT.md", "MANIFEST.json"):
            continue  # G2-09: degli audit precedenti si includono risposte e rimediazioni, non i pacchetti generati
        out.append(f)
    for voce in INCLUSI:
        p = RADICE / voce
        if p.is_file():
            out.append(p)
        elif p.is_dir():
            out += [f for f in sorted(p.rglob("*")) if f.is_file() and not (ESCLUSI_PARTI & set(f.parts))]
    return out


def righe(p: Path) -> int | str:
    try:
        return p.read_text(encoding="utf-8").count("\n") + 1
    except UnicodeDecodeError:
        return "binario"


def main() -> int:
    giro = int(sys.argv[1])
    rimediazione = ""
    if "--tabella-rimediazione" in sys.argv:
        rimediazione = Path(sys.argv[sys.argv.index("--tabella-rimediazione") + 1]).read_text(encoding="utf-8")
    dest = RADICE / "LAVORI" / "AUDIT" / f"giro{giro}"
    if dest.exists() and any(dest.iterdir()):
        print(f"{dest} esiste già e non è vuota: non sovrascrivo (§7.7).")
        return 2
    dest.mkdir(parents=True, exist_ok=True)
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=RADICE, capture_output=True,
                            text=True).stdout.strip()
    sporco = stato_git(RADICE)
    files = file_inclusi()
    if sporco:
        print("Ci sono modifiche non registrate nei file inclusi: registra prima un commit.\n" + sporco)
        return 3
    zpath = dest / "codice.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for f in files:
            z.write(f, f.relative_to(RADICE).as_posix())
    if zpath.stat().st_size > LIMITE_BYTE:
        print(f"codice.zip pesa {zpath.stat().st_size} byte: oltre il limite di {LIMITE_BYTE}.")
        return 4
    # verifica di confine (§2.4): rilettura dell'archivio e confronto delle impronte
    with zipfile.ZipFile(zpath) as z:
        for f in files:
            if hashlib.sha256(z.read(f.relative_to(RADICE).as_posix())).hexdigest() != sha(f):
                print(f"Impronta diversa nell'archivio per {f}")
                return 5
    tabella = "\n".join(f"| {i} | `{f.relative_to(RADICE).as_posix()}` | {righe(f)} | {sha(f)[:16]} |"
                        for i, f in enumerate(files, 1))
    raccolta = subprocess.run([sys.executable, "-B", "-m", "pytest", "--collect-only", "-q", "-p", "no:cacheprovider"],
                              cwd=RADICE, capture_output=True, text=True)
    if raccolta.returncode != 0:  # G2-11: non si riporta un conteggio da una raccolta fallita
        print("La raccolta dei test è fallita:\n" + raccolta.stdout[-2000:] + raccolta.stderr[-2000:])
        return 6
    n_test = raccolta.stdout.strip().splitlines()[-1]
    contesto = (RADICE / "strumenti" / "audit_contesto_modello.md").read_text(encoding="utf-8")
    contesto = (contesto.replace("{{GIRO}}", str(giro)).replace("{{DATA}}", date.today().isoformat())
                .replace("{{COMMIT}}", commit).replace("{{ZIP_BYTE}}", str(zpath.stat().st_size))
                .replace("{{ZIP_SHA}}", sha(zpath)).replace("{{N_FILE}}", str(len(files)))
                .replace("{{TABELLA_FILE}}", tabella).replace("{{N_TEST}}", n_test)
                .replace("{{RIMEDIAZIONE}}", rimediazione or "Primo giro: nessuna tabella di rimediazione."))
    (dest / "CONTESTO.md").write_text(contesto, encoding="utf-8")
    prompt = (RADICE / "strumenti" / "audit_prompt_modello.md").read_text(encoding="utf-8")
    (dest / "PROMPT.md").write_text(prompt.replace("{{GIRO}}", str(giro)), encoding="utf-8")
    manifest = {"giro": giro, "commit": commit, "file": {p.name: {"byte": p.stat().st_size, "sha256": sha(p)}
                                                          for p in (zpath, dest / "CONTESTO.md")}}
    (dest / "MANIFEST.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    print(json.dumps(manifest, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
