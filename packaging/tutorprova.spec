# -*- mode: python ; coding: utf-8 -*-
# Spec PyInstaller (>= 6) per Windows (.exe onefile), macOS (.app) e Linux (prova, onefile).
# Si lancia dalla radice del repository:  pyinstaller packaging/tutorprova.spec
# Il nome viene da tutorprova.APP_NAME / APP_SLUG: non va scritto a mano qui.
import sys
from pathlib import Path

RADICE = Path(SPECPATH).resolve().parent
sys.path.insert(0, str(RADICE))

from tutorprova import APP_NAME, APP_SLUG, APP_VERSION, EDITORE  # noqa: E402

IN_WINDOWS = sys.platform == "win32"
IN_MACOS = sys.platform == "darwin"

dati = [(str(RADICE / "tutorprova" / "static"), "tutorprova/static")]

nascosti = [
    "waitress",
    "keyring.backends.Windows",
    "keyring.backends.macOS",
    "pypdf",
    "docx",
    "openpyxl",
    # rotte e moduli aggiunti a ondate: importati per nome dal server, non sempre visibili all'analisi
    "tutorprova.rotte",
]

a = Analysis(
    [str(RADICE / "packaging" / "lancia.py")],
    pathex=[str(RADICE)],
    binaries=[],
    datas=dati,
    hiddenimports=nascosti,
    hookspath=[],
    runtime_hooks=[],
    excludes=["pytest", "playwright"],
    noarchive=False,
)
pyz = PYZ(a.pure)

if IN_MACOS:
    # .app: eseguibile in cartella (onedir) dentro il bundle
    exe = EXE(
        pyz, a.scripts, [],
        exclude_binaries=True,
        name=APP_SLUG,
        console=False,
        upx=False,
    )
    coll = COLLECT(exe, a.binaries, a.datas, upx=False, name=APP_SLUG)
    app = BUNDLE(
        coll,
        name=f"{APP_SLUG}.app",
        bundle_identifier=f"it.emmestudio.{APP_SLUG.lower()}",
        info_plist={
            "CFBundleName": APP_NAME,
            "CFBundleDisplayName": APP_NAME,
            "CFBundleShortVersionString": APP_VERSION,
            "CFBundleVersion": APP_VERSION,
            "NSHumanReadableCopyright": EDITORE,
            "LSUIElement": False,
        },
    )
else:
    # Windows: TutorProva.exe senza console. Linux: TutorProva (solo per provare lo spec).
    exe = EXE(
        pyz, a.scripts, a.binaries, a.datas, [],
        name=APP_SLUG,
        console=False,
        upx=False,
        runtime_tmpdir=None,
    )
