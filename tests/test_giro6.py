"""Regressioni dell'audit giro 6: operazioni complete (non solo funzioni) atomiche, relazioni fra entità nel
ripristino, messaggi che non dicono più di quanto il programma sa.

Ogni test è stato eseguito sul commit 96190be prima della correzione e lì falliva per la ragione descritta nel suo
commento, salvo quelli dichiarati protettivi (vedi LAVORI/AUDIT/giro6/RIMEDIAZIONE.md)."""

import json

import openpyxl
import pytest

from tutorprova import config, documenti, dominio, esporta, scambio
from tutorprova.ai import proposte
from tutorprova.db import Archivio
from tutorprova.dominio import ErroreDominio

from test_documenti import pdf_minimo
from test_giro4 import Interferenza, coppia  # noqa: F401 - fixture e strumenti condivisi


def _n24(a, pid):
    return a.riga("SELECT * FROM compito WHERE percorso_id = ? AND codice_modello = 'N24'", (pid,))


# ---------------------------------------------------------------- G6-01: pubblicazione ordinata del file di scambio

def test_g6_01_pubblicazione_concorrente_ordinata(coppia, monkeypatch):
    """Sul commit 96190be A costruiva l'istantanea, B pubblicava un file più recente, poi A sostituiva quel file con
    la sua istantanea vecchia: nella cartella restava il titolo precedente di N24."""
    t, n, pid, cart = coppia
    i = Interferenza()
    esporta_vero = scambio.esporta

    def esporta_lento(a, percorso_id):
        doc = esporta_vero(a, percorso_id)
        i.pausa_se_a()  # A ha l'istantanea, non l'ha ancora scritta
        return doc

    def b():
        dominio.modifica_compito(t, "tutor", _n24(t, pid)["id"], {"titolo": "Titolo nuovo"})
        return scambio.scrivi(t, pid)

    monkeypatch.setattr(scambio, "esporta", esporta_lento)
    i.sequenza(lambda: scambio.scrivi(t, pid), b)
    monkeypatch.setattr(scambio, "esporta", esporta_vero)
    assert i.esiti["A"][0] == "ok" and i.esiti["B"][0] == "ok"
    doc = json.loads((cart / scambio.nome_file(pid, "tutor")).read_text(encoding="utf-8"))
    n24 = next(c for c in doc["dati"]["compiti_definiti"] if c["codice_modello"] == "N24")
    assert n24["titolo"] == "Titolo nuovo", "nella cartella è rimasto il file più vecchio"


# ---------------------------------------------------------------- G6-02: impostazioni lette e scritte insieme

def test_g6_02_disattivazione_ai_non_annullata(cartella_dati, monkeypatch):
    """Sul commit 96190be un cambio di modello che aveva letto le impostazioni prima dello spegnimento le riscriveva
    con l'assistente acceso («final enabled True»)."""
    config.scrivi_impostazioni({"ai_attiva": True})
    i = Interferenza()
    leggi_vero = config.leggi_impostazioni

    def leggi_lento():
        dati = leggi_vero()
        i.pausa_se_a()  # A ha letto (assistente acceso), non ha ancora scritto
        return dati

    monkeypatch.setattr(config, "leggi_impostazioni", leggi_lento)
    i.sequenza(lambda: config.scrivi_impostazioni({"ai_modello": {"openai": "modello-x"}}),
               lambda: config.scrivi_impostazioni({"ai_attiva": False}))
    monkeypatch.setattr(config, "leggi_impostazioni", leggi_vero)
    assert i.esiti["A"][0] == "ok" and i.esiti["B"][0] == "ok"
    finale = config.leggi_impostazioni()
    assert finale["ai_attiva"] is False, "lo spegnimento dell'assistente è stato annullato"
    assert finale["ai_modello"]["openai"] == "modello-x"


def test_g6_02_revoca_privacy_non_annullata(cartella_dati, monkeypatch):
    config.scrivi_impostazioni({"ai_privacy_ok": {"openai": True}})
    i = Interferenza()
    leggi_vero = config.leggi_impostazioni

    def leggi_lento():
        dati = leggi_vero()
        i.pausa_se_a()
        return dati

    monkeypatch.setattr(config, "leggi_impostazioni", leggi_lento)
    i.sequenza(lambda: config.scrivi_impostazioni({"ai_servizio": "gemini"}),
               lambda: config.scrivi_impostazioni({"ai_privacy_ok": {"openai": False}}))
    monkeypatch.setattr(config, "leggi_impostazioni", leggi_vero)
    finale = config.leggi_impostazioni()
    assert finale["ai_privacy_ok"]["openai"] is False and finale["ai_servizio"] == "gemini"


def test_g6_02_nessun_file_temporaneo_condiviso(cartella_dati):
    """Il file temporaneo ha un nome diverso per ogni scrittura e non resta nella cartella."""
    config.scrivi_impostazioni({"ai_attiva": False})
    p = config.percorso_impostazioni()
    assert [x.name for x in p.parent.iterdir() if x.suffix == ".tmp"] == []


# ---------------------------------------------------------------- G6-03: pagine del testo estratto

def _con_txt(a, pid, tmp_path):
    f = tmp_path / "decreto.txt"
    f.write_text("testo vero del decreto", encoding="utf-8")
    return documenti.carica_documento(a, "tutor", pid, "decreto_nomina", f)


def _con_pdf(a, pid, tmp_path):
    f = tmp_path / "uno.pdf"
    f.write_bytes(pdf_minimo(["pagina unica del decreto"]))
    return documenti.carica_documento(a, "tutor", pid, "decreto_nomina", f)


@pytest.mark.parametrize("formato", ["txt", "pdf"])
def test_g6_03_ripristino_pagina_fuori_intervallo(cartella_dati, archivio, percorso_tutor, tmp_path, formato):
    """Sul commit 96190be il ripristino accettava una riga di testo a pagina 2 di un documento di una pagina (o di un
    testo senza pagine): valida_integrita controllava solo pagina < 1."""
    pid = percorso_tutor["id"]
    d = (_con_txt if formato == "txt" else _con_pdf)(archivio, pid, tmp_path)
    b = esporta.backup_json(archivio)
    b["tabelle"]["testo_pagina"].append({"documento_id": d["id"], "pagina": 2, "testo": "testo inventato"})
    vuoto = Archivio(tmp_path / "v.sqlite3")
    with pytest.raises(ErroreDominio, match="pagina 2 fuori"):
        esporta.ripristina_json(vuoto, b)
    vuoto.chiudi()


@pytest.mark.parametrize("formato", ["txt", "pdf"])
def test_g6_03_citazione_pagina_inesistente(cartella_dati, archivio, percorso_tutor, tmp_path, formato):
    """Seconda difesa: anche con una riga spuria nell'archivio, una citazione a una pagina che il documento non ha non
    è «trovata». Sul commit 96190be lo era («ghost citation: trovata»)."""
    pid = percorso_tutor["id"]
    d = (_con_txt if formato == "txt" else _con_pdf)(archivio, pid, tmp_path)
    archivio.esegui("INSERT INTO testo_pagina (documento_id, pagina, testo) VALUES (?, 2, 'testo inventato')",
                    (d["id"],))
    esito, _ = proposte.verifica_citazione(archivio, pid, {"documento_id": d["id"], "pagina": 2,
                                                           "testo": "testo inventato"})
    assert esito == "non_trovata"
    # e nemmeno «presente a un'altra pagina» se quella pagina non esiste
    esito, nota = proposte.verifica_citazione(archivio, pid, {"documento_id": d["id"], "pagina": 1,
                                                              "testo": "testo inventato"})
    assert esito == "non_trovata" and nota == ""
    # la citazione vera resta trovata
    vera = "testo vero del decreto" if formato == "txt" else "pagina unica del decreto"
    assert proposte.verifica_citazione(archivio, pid, {"documento_id": d["id"], "pagina": 1,
                                                       "testo": vera})[0] == "trovata"


def test_g6_03_copertura_non_supera_le_pagine(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Sul commit 96190be la copertura diceva «2 pagine con testo su 1»."""
    pid = percorso_tutor["id"]
    d = _con_txt(archivio, pid, tmp_path)
    archivio.esegui("INSERT INTO testo_pagina (documento_id, pagina, testo) VALUES (?, 2, 'testo inventato')",
                    (d["id"],))
    cop = documenti.copertura(archivio, d["id"])
    assert cop["pagine_con_testo"] <= cop["pagine_totali"] == 1


# ---------------------------------------------------------------- G6-04: testo del Word

def _docx_completo(percorso):
    import docx
    from docx.oxml import parse_xml
    d = docx.Document()
    d.add_paragraph("Corpo")
    d.sections[0].header.paragraphs[0].text = "SCADENZA TESTATA 14/12/2026"
    d.sections[0].footer.paragraphs[0].text = "PIEDE 16/12/2026"
    tab = d.add_table(rows=1, cols=2)
    tab.cell(0, 0).text = "contenitore"
    tab.cell(0, 1).text = "accanto"
    interna = tab.cell(0, 0).add_table(rows=1, cols=1)
    interna.cell(0, 0).text = "SCADENZA NIDIFICATA 15/12/2026"
    p = d.add_paragraph("Prima della casella ")
    p._p.append(parse_xml(
        '<w:r xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
        'xmlns:v="urn:schemas-microsoft-com:vml"><w:pict><v:shape><v:textbox><w:txbxContent>'
        '<w:p><w:r><w:t>CASELLA 17/12/2026</w:t></w:r></w:p></w:txbxContent></v:textbox></v:shape></w:pict></w:r>'))
    # come la scrive Word: la stessa casella in versione moderna (mc:Choice) e di riserva (mc:Fallback)
    q = d.add_paragraph("Seconda casella ")
    q._p.append(parse_xml(
        '<w:r xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
        'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" '
        'xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape" '
        'xmlns:v="urn:schemas-microsoft-com:vml"><mc:AlternateContent>'
        '<mc:Choice Requires="wps"><w:drawing><wps:txbx><w:txbxContent><w:p><w:r><w:t>DOPPIA 18/12/2026</w:t></w:r>'
        '</w:p></w:txbxContent></wps:txbx></w:drawing></mc:Choice>'
        '<mc:Fallback><w:pict><v:shape><v:textbox><w:txbxContent><w:p><w:r><w:t>DOPPIA 18/12/2026</w:t></w:r></w:p>'
        '</w:txbxContent></v:textbox></v:shape></w:pict></mc:Fallback></mc:AlternateContent></w:r>'))
    d.save(str(percorso))


def test_g6_04_word_intestazioni_tabelle_nidificate(tmp_path):
    """Sul commit 96190be l'estrazione dava ['Corpo\\ncontenitore'] senza avvisi: intestazione, piè di pagina e
    tabella annidata (e la casella di testo) persi."""
    f = tmp_path / "d.docx"
    _docx_completo(f)
    testi, pagine, _ = documenti.estrai_testo(f)
    assert pagine is None and len(testi) == 1
    for atteso in ("Corpo", "contenitore", "accanto", "SCADENZA NIDIFICATA 15/12/2026", "SCADENZA TESTATA 14/12/2026",
                   "PIEDE 16/12/2026", "CASELLA 17/12/2026"):
        assert atteso in testi[0], atteso
    assert testi[0].count("CASELLA 17/12/2026") == 1
    assert testi[0].count("DOPPIA 18/12/2026") == 1, "casella letta due volte (versione di riserva)"


def test_g6_04_word_celle_del_giro5_restano(tmp_path):
    """Protettivo: i casi del giro 5 (celle uguali distinte, celle unite) non cambiano con il nuovo percorso."""
    from test_giro5 import _docx_tabella
    f = tmp_path / "a.docx"
    _docx_tabella(f)
    assert documenti.estrai_testo(f)[0] == ["A | A | B"]
    _docx_tabella(f, unisci=True)
    assert documenti.estrai_testo(f)[0] == ["M | C"]


# ---------------------------------------------------------------- G6-05: esito del totale delle ore nell'Excel

@pytest.mark.parametrize("ore,atteso", [(0, "sotto la soglia"), (49.5, "sotto la soglia"), (50, "soglia raggiunta"),
                                        (51, "soglia raggiunta")])
def test_g6_05_esito_totale_ore_xlsx(archivio, percorso_tutor, tmp_path, ore, atteso):
    """Sul commit 96190be la riga TOTALE aveva «Esito: sì» con 0 ore (il valore era «sotto soglia: sì»)."""
    pid = percorso_tutor["id"]
    resto = ore
    while resto > 0:
        dominio.aggiungi_attivita(archivio, "tutor", pid, "peer_to_peer", "2026-10-10", min(10, resto))
        resto -= min(10, resto)
    f = esporta.scadenzario_xlsx(archivio, "tutor", pid, tmp_path / "o.xlsx")
    ws = openpyxl.load_workbook(f)["Ore"]
    righe = [[c.value for c in r] for r in ws.iter_rows()]
    totale = next(r for r in righe if r[0] == "TOTALE")
    esito = righe[0].index("Esito")  # dal giro 46 (G46-02) dopo «Esito» c'è la colonna «Valore esatto»
    assert totale[1] == ore and totale[esito] == atteso


# ---------------------------------------------------------------- G6-07: nome originale del documento

def test_g6_07_nome_originale_conservato(cartella_dati, archivio, percorso_tutor):
    """Sul commit 96190be «Circolare n. 12 – attività.pdf.txt» diventava «Circolare_n._12_attivit_.pdf.txt»."""
    pid = percorso_tutor["id"]
    d = documenti.carica_da_bytes(archivio, "tutor", pid, "ptof", "C:\\Scuola\\Circolare n. 12 – attività.pdf.txt",
                                  "ciao".encode())
    assert d["nome_originale"] == "Circolare n. 12 – attività.pdf.txt"
    interno = d["file_interno"].split("/", 1)[1]
    assert "/" not in interno and " " not in interno and "–" not in interno     # il file fisico resta sanificato
    assert dominio.valida_integrita(archivio) == []


@pytest.mark.parametrize("nome", ["", "   ", "riga\nnuova.txt", "tab\t.txt"])
def test_g6_07_nome_non_valido_rifiutato(cartella_dati, archivio, percorso_tutor, nome):
    with pytest.raises(ErroreDominio):
        documenti.carica_da_bytes(archivio, "tutor", percorso_tutor["id"], "ptof", nome, b"ciao")


# ---------------------------------------------------------------- G6-09: giorni di servizio nel backup

def test_g6_09_backup_con_giorni_di_servizio(tmp_path):
    """La fixture `pieno` non contiene giorni (li registra solo il neoassunto): il loro passaggio nel backup si prova
    qui, anche con un mese eliminato. Protettivo (verde anche sul commit 96190be)."""
    a = Archivio(tmp_path / "n.sqlite3")
    dominio.imposta_profilo(a, "neoassunto", "N")
    pid = dominio.crea_percorso(a, "neoassunto", {"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                                  "data_presa_servizio": "2026-09-01"})["id"]
    dominio.imposta_giorni_mese(a, "neoassunto", pid, "2026-09", 20, 10)
    dominio.imposta_giorni_mese(a, "neoassunto", pid, "2026-10", 22, 18)
    dominio.elimina_giorni_mese(a, "neoassunto", pid, "2026-09")
    b = esporta.backup_json(a)
    assert len(b["tabelle"]["giorni_servizio"]) == 2
    copia = Archivio(tmp_path / "c.sqlite3")
    esporta.ripristina_json(copia, b)
    assert esporta.confronto_canonico(copia) == esporta.confronto_canonico(a)
    assert dominio.riepilogo_giorni(copia, pid) == dominio.riepilogo_giorni(a, pid)
    copia.chiudi()
    a.chiudi()


def test_g6_03_checklist_caricata_senza_documenti_rifiutata(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Stessa forma di G6-03 (relazione fra entità, §4.2): nel ripristino una voce «caricato» senza alcun documento di
    quel tipo, che imposta_checklist rifiuta, era accettata sul commit 96190be."""
    b = esporta.backup_json(archivio)
    b["tabelle"]["checklist"].append({"percorso_id": percorso_tutor["id"], "tipo": "curriculum", "esito": "caricato",
                                      "nota": ""})
    vuoto = Archivio(tmp_path / "v.sqlite3")
    with pytest.raises(ErroreDominio, match="caricata senza alcun documento"):
        esporta.ripristina_json(vuoto, b)
    vuoto.chiudi()
