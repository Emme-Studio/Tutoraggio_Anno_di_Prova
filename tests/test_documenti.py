"""C11 (originale intatto), C12 (estrazione con copertura dichiarata) e comportamenti collegati."""

import hashlib
import os
import stat

import pytest

from tutorprova import config, documenti, dominio
from tutorprova.dominio import ErroreDominio


def pdf_minimo(testi: list[str]) -> bytes:
    """PDF scritto a mano: una pagina per elemento ('' = pagina senza testo, come una scansione)."""
    n = len(testi)
    oggetti = {1: "<< /Type /Catalog /Pages 2 0 R >>",
               2: "<< /Type /Pages /Kids [" + " ".join(f"{3 + i} 0 R" for i in range(n)) + f"] /Count {n} >>"}
    font = 3 + 2 * n
    for i, t in enumerate(testi):
        oggetti[3 + i] = (f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 300 200] /Contents {3 + n + i} 0 R "
                          f"/Resources << /Font << /F1 {font} 0 R >> >> >>")
    for i, t in enumerate(testi):
        flusso = f"BT /F1 12 Tf 20 100 Td ({t}) Tj ET" if t else ""
        oggetti[3 + n + i] = f"<< /Length {len(flusso)} >>\nstream\n{flusso}\nendstream"
    oggetti[font] = "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"
    out = bytearray(b"%PDF-1.4\n")
    offset = {}
    for num in sorted(oggetti):
        offset[num] = len(out)
        out += f"{num} 0 obj\n{oggetti[num]}\nendobj\n".encode("latin-1")
    xref = len(out)
    out += f"xref\n0 {font + 1}\n0000000000 65535 f \n".encode()
    for num in range(1, font + 1):
        out += f"{offset[num]:010d} 00000 n \n".encode()
    out += f"trailer\n<< /Size {font + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode()
    return bytes(out)


def _sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


@pytest.fixture
def ambiente(cartella_dati, archivio, percorso_tutor):
    return archivio, percorso_tutor["id"]


def test_originale_intatto(ambiente, tmp_path):
    """C11: l'originale (anche di sola lettura) non cambia; la copia ha lo stesso sha256."""
    a, pid = ambiente
    orig = tmp_path / "scuola" / "PTOF 2026.pdf"
    orig.parent.mkdir()
    orig.write_bytes(pdf_minimo(["uno", "due", "tre"]))
    os.chmod(orig, stat.S_IREAD)
    prima = (_sha(orig), orig.stat().st_mtime_ns, orig.stat().st_size, stat.S_IMODE(orig.stat().st_mode))
    doc = documenti.carica_documento(a, "tutor", pid, "ptof", orig)
    dopo = (_sha(orig), orig.stat().st_mtime_ns, orig.stat().st_size, stat.S_IMODE(orig.stat().st_mode))
    assert prima == dopo, "l'originale è stato modificato"
    copia = config.cartella_dati() / doc["file_interno"]
    assert copia != orig and copia.exists()
    assert _sha(copia) == doc["sha256"] == prima[0]
    assert doc["nome_originale"] == "PTOF 2026.pdf"
    assert doc["byte"] == orig.stat().st_size


def test_copia_diversa_rifiutata_e_ripulita(ambiente, tmp_path, monkeypatch):
    """§2.4: se la copia non ha lo stesso sha256 il caricamento è annullato e la copia cancellata."""
    a, pid = ambiente
    orig = tmp_path / "x.txt"
    orig.write_text("contenuto", encoding="utf-8")
    import shutil
    vera = shutil.copyfile

    def copia_corrotta(src, dst, *args, **kw):
        vera(src, dst)
        with open(dst, "ab") as f:
            f.write(b"x")
        return dst

    monkeypatch.setattr(documenti.shutil, "copyfile", copia_corrotta)
    with pytest.raises(ErroreDominio, match="sha256"):
        documenti.carica_documento(a, "tutor", pid, "ptof", orig)
    assert list((config.cartella_dati() / "documenti").iterdir()) == []
    assert a.riga("SELECT COUNT(*) AS n FROM documento")["n"] == 0


def test_estrazione_pdf(ambiente, tmp_path):
    """C12: PDF di 3 pagine con testo -> 3/3 e testo per pagina numerata da 1."""
    a, pid = ambiente
    f = tmp_path / "t.pdf"
    f.write_bytes(pdf_minimo(["alfa pagina uno", "beta pagina due", "gamma pagina tre"]))
    doc = documenti.carica_documento(a, "tutor", pid, "ptof", f)
    assert doc["pagine"] == 3 and doc["pagine_totali"] == 3 and doc["pagine_estratte"] == 3
    assert doc["avvisi"] == []
    righe = a.righe("SELECT pagina, testo FROM testo_pagina WHERE documento_id = ? ORDER BY pagina", (doc["id"],))
    assert [r["pagina"] for r in righe] == [1, 2, 3]
    assert "beta" in righe[1]["testo"]
    assert documenti.copertura(a, doc["id"]) == {"pagine_totali": 3, "pagine_con_testo": 3,
                                                  "caratteri": sum(len(r["testo"]) for r in righe)}


def test_estrazione_pdf_con_scansioni_dichiarate(ambiente, tmp_path):
    """C12: pagine senza testo -> copertura 1/3 e avviso che le nomina."""
    a, pid = ambiente
    f = tmp_path / "s.pdf"
    f.write_bytes(pdf_minimo(["solo la prima", "", ""]))
    doc = documenti.carica_documento(a, "tutor", pid, "ptof", f)
    assert doc["pagine_totali"] == 3 and doc["pagine_estratte"] == 1
    assert any("pagine senza testo estraibile: 2, 3" in v and "scansioni" in v for v in doc["avvisi"])
    assert documenti.copertura(a, doc["id"])["pagine_con_testo"] == 1


def test_estrazione_docx(ambiente, tmp_path):
    """C12: DOCX con paragrafi e tabella -> tutto come pagina 1, pagine = NULL."""
    import docx
    a, pid = ambiente
    d = docx.Document()
    d.add_paragraph("Primo paragrafo")
    t = d.add_table(rows=1, cols=2)
    t.rows[0].cells[0].text = "cella A"
    t.rows[0].cells[1].text = "cella B"
    d.add_paragraph("Ultimo paragrafo")
    f = tmp_path / "m.docx"
    d.save(f)
    doc = documenti.carica_documento(a, "neoassunto", pid, "modulo_patto", f)
    assert doc["pagine"] is None
    assert doc["pagine_totali"] == 1 and doc["pagine_estratte"] == 1
    t1 = a.riga("SELECT testo FROM testo_pagina WHERE documento_id = ? AND pagina = 1", (doc["id"],))["testo"]
    assert t1.index("Primo") < t1.index("cella A | cella B") < t1.index("Ultimo")
    assert a.riga("SELECT COUNT(*) AS n FROM testo_pagina WHERE documento_id = ?", (doc["id"],))["n"] == 1


def test_txt_md_e_formati_senza_testo(ambiente, tmp_path):
    a, pid = ambiente
    f = tmp_path / "note.md"
    f.write_text("# Titolo\nciao", encoding="utf-8")
    d1 = documenti.carica_documento(a, "tutor", pid, "circolare_altro", f)
    assert d1["pagine"] is None and d1["pagine_estratte"] == 1  # R14: niente pagine fisse, testo presente
    g = tmp_path / "foto.png"
    g.write_bytes(b"\x89PNG\r\n\x1a\n" + b"0" * 20)
    d2 = documenti.carica_documento(a, "tutor", pid, "circolare_altro", g)
    assert d2["pagine_estratte"] == 0 and d2["pagine_totali"] == 0
    assert any("formato senza estrazione del testo" in v for v in d2["avvisi"])


def test_estrazione_fallita_non_blocca(ambiente, tmp_path):
    a, pid = ambiente
    f = tmp_path / "rotto.pdf"
    f.write_bytes(b"questo non e' un pdf")
    doc = documenti.carica_documento(a, "tutor", pid, "ptof", f)
    assert doc["pagine_estratte"] == 0
    assert any("estrazione del testo non riuscita" in v for v in doc["avvisi"])


def test_rifiuti_leggibili(ambiente, tmp_path):
    a, pid = ambiente
    f = tmp_path / "a.exe"
    f.write_bytes(b"MZ")
    with pytest.raises(ErroreDominio, match="non ammesso"):
        documenti.carica_documento(a, "tutor", pid, "ptof", f)
    with pytest.raises(ErroreDominio, match="non esiste"):
        documenti.carica_documento(a, "tutor", pid, "ptof", tmp_path / "manca.pdf")
    g = tmp_path / "b.txt"
    g.write_text("x")
    with pytest.raises(ErroreDominio, match="Tipo di documento"):
        documenti.carica_documento(a, "tutor", pid, "inventato", g)
    assert a.riga("SELECT COUNT(*) AS n FROM documento")["n"] == 0


def test_checklist_e_da_bytes(ambiente):
    a, pid = ambiente
    doc = documenti.carica_da_bytes(a, "tutor", pid, "ptof", "../../etc/Il mio PTOF!.txt", "ciao".encode())
    assert doc["nome_originale"] == "Il mio PTOF!.txt"  # G6-07 (audit giro 6): il nome esatto, non «finisce in .txt»
    assert "/" not in doc["file_interno"].split("/", 1)[1]
    voce = next(c for c in dominio.stato_checklist(a, pid) if c["tipo"] == "ptof")
    assert voce["esito"] == "caricato" and voce["documenti"] == 1
    assert a.riga("SELECT esito FROM checklist WHERE percorso_id=? AND tipo='ptof'", (pid,))["esito"] == "caricato"


def test_testo_e_troncamento(ambiente, tmp_path):
    a, pid = ambiente
    f = tmp_path / "t.pdf"
    f.write_bytes(pdf_minimo(["a" * 30, "b" * 30, "c" * 30]))
    doc = documenti.carica_documento(a, "tutor", pid, "ptof", f)
    pieno = documenti.testo(a, doc["id"])
    assert pieno["pagine_incluse"] == [1, 2, 3] and not pieno["troncato"] and pieno["pagine_totali"] == 3
    assert "[pagina 2]" in pieno["testo"]
    corto = documenti.testo(a, doc["id"], max_caratteri=len("[pagina 1]\n") + 30 + 5)
    assert corto["pagine_incluse"] == [1] and corto["troncato"] is True
    assert "[pagina 2]" not in corto["testo"] and corto["pagine_totali"] == 3


def test_elimina_in_quarantena(ambiente, tmp_path):
    a, pid = ambiente
    f = tmp_path / "t.txt"
    f.write_text("ciao", encoding="utf-8")
    d1 = documenti.carica_documento(a, "tutor", pid, "ptof", f)
    d2 = documenti.carica_documento(a, "tutor", pid, "ptof", f)
    with pytest.raises(ErroreDominio, match="solo lui"):
        documenti.elimina_documento(a, "neoassunto", d1["id"])
    documenti.elimina_documento(a, "tutor", d1["id"])
    base = config.cartella_dati()
    assert not (base / d1["file_interno"]).exists()
    assert (base / "quarantena" / os.path.basename(d1["file_interno"])).exists()
    assert (base / d2["file_interno"]).exists()
    assert a.riga("SELECT COUNT(*) AS n FROM testo_pagina WHERE documento_id=?", (d1["id"],))["n"] == 0
    assert a.riga("SELECT esito FROM checklist WHERE percorso_id=? AND tipo='ptof'", (pid,)) is not None
    documenti.elimina_documento(a, "tutor", d2["id"])
    assert a.riga("SELECT esito FROM checklist WHERE percorso_id=? AND tipo='ptof'", (pid,)) is None
    assert documenti.elenco_documenti(a, pid) == []


def test_percorso_interno_confinato(cartella_dati):
    """R08 (audit giro 1): seconda difesa, indipendente dal vincolo del database."""
    from tutorprova.dominio import ErroreDominio
    for cattivo in ("../fuori.txt", "archivio.sqlite3", "/etc/passwd", "documenti/../archivio.sqlite3",
                    "documenti", "", None):
        with pytest.raises(ErroreDominio, match="non valido"):
            documenti.percorso_interno(cattivo)
    assert documenti.percorso_interno("documenti/abc_decreto.pdf").name == "abc_decreto.pdf"


def test_g3_07_ultimo_file_obbligatorio_dopo_l_avvio(ambiente, tmp_path):
    """G3-07 / D-031 (audit giro 3): dopo il primo avvio l'ultimo file di un documento obbligatorio non si elimina
    finché la voce non è risolta in altro modo; l'archivio resta sempre valido."""
    from tutorprova import modello_nazionale as mn
    a, pid = ambiente
    f = tmp_path / "t.txt"
    f.write_text("ciao", encoding="utf-8")
    d1 = documenti.carica_documento(a, "tutor", pid, "ptof", f)
    for t, i in mn.TIPI_DOCUMENTO.items():
        if i["obbligatorio"] and t != "ptof":
            dominio.imposta_checklist(a, pid, t, "non_disponibile", "da richiedere")
    dominio.completa_avvio(a, pid)
    with pytest.raises(ErroreDominio, match="carica prima il nuovo file"):
        documenti.elimina_documento(a, "tutor", d1["id"])
    assert documenti.elenco_documenti(a, pid) and dominio.valida_integrita(a) == []
    d2 = documenti.carica_documento(a, "tutor", pid, "ptof", f)  # sostituzione: prima il nuovo, poi il vecchio
    documenti.elimina_documento(a, "tutor", d1["id"])
    dominio.imposta_checklist(a, pid, "ptof", "non_disponibile", "chiedere al dirigente")  # oppure: segno la voce
    documenti.elimina_documento(a, "tutor", d2["id"])
    assert dominio.valida_integrita(a) == []
