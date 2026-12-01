"""Regressioni dell'audit giro 21 e decisione D-054 (alternativa del revisore, applicata secondo D-050 dopo i 4 giri
senza convergenza).

- G21-01: i caratteri che il programma usa come segni (U+FFF9, U+FFFA, U+FFFB, U+FFFC), se presenti nel documento,
  diventano un segnaposto: nessun carattere del documento può aprire o chiudere un segmento.
- G21-02: gli avvisi dell'estrazione si conservano con il documento (colonna documento.avvisi, schema 3) e restano
  visibili dopo il caricamento, nel backup e dopo il ripristino.
- G21-03: un testo fatto solo di segni non è «testo disponibile».
- G21-04: un anno a due cifre non basta per dire che la data è nel brano.
- D-054: le date proposte dall'assistente si registrano sempre come «inserite da te» (natura «utente»); citazione ed
  esito della verifica restano nella fonte come riferimento.

Ogni test è stato eseguito sul commit a3d11e8 (codice di 3c9cc53) prima della correzione e lì falliva per la ragione
descritta nel suo commento, salvo quelli dichiarati protettivi (vedi LAVORI/AUDIT/giro21/RIMEDIAZIONE.md)."""

import json

import docx
import pytest

from tutorprova import config, documenti, dominio, esporta
from tutorprova.ai import proposte, subagenti
from tutorprova.db import Archivio

INIZIO, SEP, FINE, S = "\ufff9", "\ufffa", "\ufffb", "\ufffc"


def _testo(f):
    testi, _, avvisi = documenti.estrai_testo(f)
    return (testi[0] if testi else ""), avvisi


def _ponte():
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte", "ai_privacy_ok": {"ponte": True}})


# ---------------------------------------------------------------- G21-01

def test_g21_01_segno_di_fine_nel_documento_non_chiude_il_segmento(tmp_path):
    """Sul commit a3d11e8 un U+FFFB scritto nel Word dentro un testo barrato chiudeva il segmento alterato: il resto
    della frase barrata tornava citabile («trovata»)."""
    d = docx.Document()
    d.add_paragraph("Testo ordinario.")
    r = d.add_paragraph().add_run(f"{FINE} Entro il 20 dicembre 2026 ")
    r.font.strike = True
    f = tmp_path / "fine.docx"
    d.save(f)
    testo, _ = _testo(f)
    assert not proposte._contiene(testo, "Entro il 20 dicembre 2026"), testo


@pytest.mark.parametrize("segno", [INIZIO, SEP, FINE, S])
@pytest.mark.parametrize("formato", ["docx", "txt"])
def test_g21_01_segni_del_documento_neutralizzati(tmp_path, segno, formato):
    """Nessun carattere del documento può fare da segno di controllo: in ogni formato diventa il segnaposto."""
    frase = f"Consegna{segno} il 2 dicembre 2026"
    if formato == "docx":
        d = docx.Document()
        d.add_paragraph(frase)
        f = tmp_path / "segni.docx"
        d.save(f)
    else:
        f = tmp_path / "segni.txt"
        f.write_text(frase, encoding="utf-8")
    testo, _ = _testo(f)
    assert f"Consegna{S} il 2 dicembre 2026" in testo, repr(testo)
    assert not any(c in testo for c in (INIZIO, SEP, FINE)), repr(testo)


# ---------------------------------------------------------------- G21-02

def _word_con_simbolo(tmp_path):
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    d = docx.Document()
    p = d.add_paragraph("Consegna il 2")
    r = p.add_run()
    s = OxmlElement("w:sym")
    s.set(qn("w:font"), "Symbol")
    s.set(qn("w:char"), "F02D")
    r._r.append(s)
    p.add_run(" dicembre 2026")
    f = tmp_path / "simbolo.docx"
    d.save(f)
    return f


def test_g21_02_avvisi_conservati_con_il_documento(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Sul commit a3d11e8 gli avvisi dell'estrazione esistevano solo nella risposta del caricamento: rileggendo il
    documento (la tabella dei documenti, la checklist) erano spariti."""
    d = documenti.carica_documento(archivio, "tutor", percorso_tutor["id"], "ptof", _word_con_simbolo(tmp_path))
    assert any("segnaposto" in a for a in d["avvisi"])
    riletto = documenti.leggi_documento(archivio, d["id"])
    assert riletto["avvisi"] == d["avvisi"]
    assert dominio.valida_integrita(archivio) == []


def test_g21_02_avvisi_nel_backup(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Gli avvisi passano dal backup e tornano col ripristino; l'archivio ripristinato è identico."""
    d = documenti.carica_documento(archivio, "tutor", percorso_tutor["id"], "ptof", _word_con_simbolo(tmp_path))
    dati = esporta.backup_json(archivio)
    assert dati["schema"] == "tutorprova.backup/3"
    nuovo = Archivio(tmp_path / "nuovo.sqlite3")
    esporta.ripristina_json(nuovo, json.loads(json.dumps(dati)))
    assert documenti.leggi_documento(nuovo, d["id"])["avvisi"] == d["avvisi"]
    assert esporta.confronto_canonico(nuovo) == esporta.confronto_canonico(archivio)
    nuovo.chiudi()


def test_g21_02_backup_di_schema_2_ripristinabile(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Protettivo: un backup fatto con lo schema 2 (senza la colonna degli avvisi) si ripristina, con avvisi vuoti."""
    documenti.carica_documento(archivio, "tutor", percorso_tutor["id"], "ptof", _word_con_simbolo(tmp_path))
    dati = json.loads(json.dumps(esporta.backup_json(archivio)))
    dati["schema"] = "tutorprova.backup/2"
    for r in dati["tabelle"]["documento"]:
        r.pop("avvisi", None)
    nuovo = Archivio(tmp_path / "nuovo2.sqlite3")
    esporta.ripristina_json(nuovo, dati)
    assert all(documenti.leggi_documento(nuovo, r["id"])["avvisi"] == [] for r in dati["tabelle"]["documento"])
    nuovo.chiudi()


def test_g21_02_migrazione_da_schema_2(tmp_path):
    """Un archivio di schema 2 (senza la colonna) si aggiorna allo schema 3 all'apertura, con avvisi vuoti."""
    percorso = tmp_path / "v2.sqlite3"
    a = Archivio(percorso)
    dominio.imposta_profilo(a, "tutor", "T")
    a.esegui("ALTER TABLE documento DROP COLUMN avvisi")
    a.esegui("UPDATE meta SET valore = '2' WHERE chiave = 'schema_versione'")
    a.chiudi()
    b = Archivio(percorso)
    colonne = {r["name"] for r in b.righe("PRAGMA table_info(documento)")}
    assert "avvisi" in colonne
    assert b.riga("SELECT valore FROM meta WHERE chiave = 'schema_versione'")["valore"] == "3"
    b.chiudi()


@pytest.mark.parametrize("valore", ["non json", "{}", "[1]", "[\"a\\u0000\"]", "[\" spazi \"]",
                                    "[\"\\u00e0\"]", "[\"a\",  \"b\"]"])
def test_g21_02_integrita_degli_avvisi(cartella_dati, archivio, percorso_tutor, tmp_path, valore):
    """Gli avvisi conservati seguono la regola dei testi: un elenco JSON di testi canonici."""
    d = documenti.carica_documento(archivio, "tutor", percorso_tutor["id"], "ptof", _word_con_simbolo(tmp_path))
    archivio.esegui("UPDATE documento SET avvisi = ? WHERE id = ?", (valore, d["id"]))
    assert dominio.valida_integrita(archivio) != []


# ---------------------------------------------------------------- G21-03

def test_g21_03_solo_segni_non_e_testo(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Sul commit a3d11e8 un Word fatto solo di un simbolo (testo estratto: un segnaposto) risultava con testo:
    «documento Word senza numeri di pagina…» e `testo_disponibile` vero, come se l'assistente lo leggesse."""
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    dd = docx.Document()
    r = dd.add_paragraph().add_run()
    s = OxmlElement("w:sym")
    s.set(qn("w:font"), "Symbol")
    s.set(qn("w:char"), "F02D")
    r._r.append(s)
    f = tmp_path / "solo_simbolo.docx"
    dd.save(f)
    d = documenti.carica_documento(archivio, "tutor", percorso_tutor["id"], "ptof", f)
    assert d["pagine_estratte"] == 0, d
    assert subagenti._testo_documento(archivio, d["id"], 100000)["testo_disponibile"] is False


@pytest.mark.parametrize("testo,atteso", [(S, False), (f" {INIZIO}{FINE} \n", False), ("", False), ("a", True),
                                          (f"{S}7", True)])
def test_g21_03_regola_del_testo_leggibile(testo, atteso):
    """La regola unica: c'è testo se resta almeno una lettera o una cifra fuori dai segni."""
    assert documenti.testo_leggibile(testo) is atteso


# ---------------------------------------------------------------- G21-04

@pytest.mark.parametrize("scadenza,brano", [
    ("2026-10-31", "entro il 31/10/26"),
    ("2126-10-31", "entro il 31/10/26"),
    ("1926-10-31", "entro il 31-10-26"),
])
def test_g21_04_anno_a_due_cifre_ambiguo(scadenza, brano):
    """Sul commit a3d11e8 «31/10/26» valeva per il 2026, il 2126 e il 1926: un anno a due cifre non determina il
    secolo, quindi la data non è «nel brano»."""
    assert not proposte.data_nella_citazione(scadenza, brano)


# ---------------------------------------------------------------- D-054

def test_d054_data_proposta_sempre_inserita_da_te(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Sul commit a3d11e8, con citazione trovata, data invariata e presente nel brano e conferma, la natura era
    «documento». Dopo i 4 giri di D-050 senza convergenza (D-054): sempre «utente», con la citazione nella fonte e
    senza il contrassegno di citazione non verificata."""
    _ponte()
    f = tmp_path / "circolare.txt"
    f.write_text("Il bilancio va consegnato entro il 31 ottobre 2026.", encoding="utf-8")
    d = documenti.carica_documento(archivio, "tutor", percorso_tutor["id"], "ptof", f)
    q = proposte.crea(archivio, percorso_tutor["id"], "estrattore_scadenze", "nuovo_compito",
                      {"fase": "avvio", "titolo": "Bilancio", "proprietario": "neoassunto", "scadenza": "2026-10-31"},
                      {"documento_id": d["id"], "pagina": 1, "testo": "va consegnato entro il 31 ottobre 2026"})
    assert q["verifica_citazione"] == "trovata"
    c = proposte.approva(archivio, "tutor", q["id"], {"conferma_data_documentale": True})["creato"]
    assert c["natura_scadenza"] == "utente"
    assert "«va consegnato entro il 31 ottobre 2026»" in c["fonte"]
    assert proposte.MARCATORE_NON_VERIFICATA not in c["fonte"]
