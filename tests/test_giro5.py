"""Regressioni dell'audit giro 5: composizioni delle operazioni e regole uguali in tutti i canali (I10).

Ogni test è stato eseguito sul commit a45a825 prima della correzione e lì falliva per la ragione descritta nel suo
commento (vedi LAVORI/AUDIT/giro5/RIMEDIAZIONE.md)."""

import json
import threading

import pytest

from tutorprova import documenti, dominio, esporta, scambio
from tutorprova.db import Archivio
from tutorprova.dominio import ErroreDominio

from test_giro4 import Interferenza, _ripristinabile, coppia  # noqa: F401 - fixture e strumenti condivisi


def _scrivi_doc(cart, doc):
    """Scrive un documento di scambio (anche alterato) con l'impronta ricalcolata dal programma stesso."""
    doc["sha256"] = scambio.hash_dati(doc["dati"])
    f = cart / scambio.nome_file(doc["percorso_id"], doc["ruolo"])
    f.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
    return f


def _n24(a, pid):
    return a.riga("SELECT * FROM compito WHERE percorso_id = ? AND codice_modello = 'N24'", (pid,))


# ---------------------------------------------------------------- G5-01: istantanea dell'esportazione e barriera

def test_g5_01_esportazione_istantanea(coppia, tmp_path, monkeypatch):
    """Sul commit a45a825 il cambio d'anno passava fra la lettura del percorso e quella dei compiti: il file portava
    l'anno 2026/27 con la scadenza N24 del 2027/28 (o viceversa)."""
    t, n, pid, cart = coppia
    i = Interferenza()
    originale = dominio.leggi_profilo

    def profilo_lento(a):
        esito = originale(a)
        if a is t:
            i.pausa_se_a()  # A ha letto il percorso, non ancora i compiti
        return esito

    monkeypatch.setattr(dominio, "leggi_profilo", profilo_lento)
    bloccato = i.sequenza(lambda: scambio.esporta(t, pid),
                          lambda: dominio.aggiorna_percorso(t, "tutor", pid, {"anno_scolastico": "2027/28"}))
    monkeypatch.setattr(dominio, "leggi_profilo", originale)
    assert bloccato, "il cambio d'anno si è inserito nel mezzo dell'esportazione"
    assert i.esiti["A"][0] == "ok" and i.esiti["B"][0] == "ok"
    doc = i.esiti["A"][1]
    anno = doc["dati"]["percorso"]["anno_scolastico"]
    n24 = next(c for c in doc["dati"]["compiti_definiti"] if c["codice_modello"] == "N24")
    assert n24["scadenza"] == dominio.scadenza_31_agosto(anno), "documento incoerente"
    _scrivi_doc(cart, doc)
    scambio.leggi_e_applica(n, pid, cart)
    assert dominio.valida_integrita(n) == []


def test_g5_01_fusione_non_lascia_scadenze_invalide(coppia, tmp_path):
    """Sul commit a45a825 un file incoerente (anno nuovo, N24 della revisione precedente) veniva applicato: anno
    2027/28 e scadenza 31/08/2027 nell'archivio del neoassunto, che non superava più valida_integrita."""
    t, n, pid, cart = coppia
    vecchio = scambio.esporta(t, pid)
    dominio.aggiorna_percorso(t, "tutor", pid, {"anno_scolastico": "2027/28"})
    doc = scambio.esporta(t, pid)
    v24 = next(c for c in vecchio["dati"]["compiti_definiti"] if c["codice_modello"] == "N24")
    doc["dati"]["compiti_definiti"] = [v24 if c["codice_modello"] == "N24" else c
                                       for c in doc["dati"]["compiti_definiti"]]
    _scrivi_doc(cart, doc)
    prima = esporta.confronto_canonico(n)
    with pytest.raises(ErroreDominio, match="annullata"):
        scambio.leggi_e_applica(n, pid, cart)
    assert esporta.confronto_canonico(n) == prima          # nessuna modifica applicata
    assert dominio.valida_integrita(n) == []
    scambio.scrivi(t, pid)                                 # il file coerente del tutor si applica
    assert scambio.leggi_e_applica(n, pid, cart)["esito"] == "applicato"
    assert _n24(n, pid)["scadenza"] == "2028-08-31"
    _ripristinabile(n, tmp_path, "g5_01")


def test_g5_01_barriera_non_blocca_per_errori_preesistenti(coppia):
    """La barriera rifiuta solo le violazioni che l'operazione introduce: un archivio già danneggiato da altro (qui
    un punto aperto alterato a mano) continua a ricevere gli aggiornamenti del collega."""
    t, n, pid, cart = coppia
    dominio.crea_punto(n, "neoassunto", pid, {"domanda": "Chi firma?"})
    n.esegui("UPDATE punto_aperto SET aggiornato_il = 'ieri'")
    assert dominio.valida_integrita(n) != []
    dominio.aggiungi_attivita(t, "tutor", pid, "peer_to_peer", "2026-10-05", 2)
    scambio.scrivi(t, pid)
    assert scambio.leggi_e_applica(n, pid, cart)["inseriti"] == 1


# ---------------------------------------------------------------- G5-02: identificativi in tutti i gruppi

def _con_id_alterato(doc, gruppo):
    lista = doc["dati"][gruppo]
    assert lista, gruppo
    lista[0]["id"] = "non-uuid"
    return doc


@pytest.mark.parametrize("gruppo", ["compiti_definiti", "stati", "attivita", "punti_aperti"])
def test_g5_02_uuid_tutor_nello_scambio(coppia, gruppo):
    """Sul commit a45a825 _applica_compiti e _applica_gruppo controllavano solo la presenza del campo id: un compito
    con id «non-uuid» veniva inserito («esito: applicato, inseriti: 1»)."""
    t, n, pid, cart = coppia
    dominio.aggiungi_attivita(t, "tutor", pid, "peer_to_peer", "2026-10-05", 2)
    dominio.crea_punto(t, "tutor", pid, {"domanda": "Chi firma?"})
    doc = _con_id_alterato(scambio.esporta(t, pid), gruppo)
    _scrivi_doc(cart, doc)
    prima = esporta.confronto_canonico(n)
    # il messaggio è quello del controllo dello scambio; la barriera finale (G5-01) è una seconda difesa
    with pytest.raises(ErroreDominio, match=r"contiene un identificativo non valido \("):
        scambio.leggi_e_applica(n, pid, cart)
    assert esporta.confronto_canonico(n) == prima
    assert dominio.valida_integrita(n) == []


def test_g5_02_uuid_giorni_nello_scambio(coppia):
    t, n, pid, cart = coppia
    dominio.imposta_giorni_mese(n, "neoassunto", pid, "2026-10", 20, 12)
    doc = _con_id_alterato(scambio.esporta(n, pid), "giorni")
    _scrivi_doc(cart, doc)
    # il messaggio è quello del controllo dello scambio; la barriera finale (G5-01) è una seconda difesa
    with pytest.raises(ErroreDominio, match=r"contiene un identificativo non valido \("):
        scambio.leggi_e_applica(t, pid, cart)
    assert t.righe("SELECT * FROM giorni_servizio") == []


def test_g5_02_installazione_mittente(coppia):
    t, n, pid, cart = coppia
    doc = scambio.esporta(t, pid)
    doc["id_installazione"] = "qualcosa"
    _scrivi_doc(cart, doc)
    with pytest.raises(ErroreDominio, match="installazione"):
        scambio.leggi_e_applica(n, pid, cart)


# ---------------------------------------------------------------- G5-03: PDF senza pagine

def test_g5_03_pdf_senza_pagine(cartella_dati, tmp_path):
    """Sul commit a45a825 il PDF senza pagine veniva registrato con pagine = 0: l'archivio non superava
    valida_integrita e il suo backup non si ripristinava."""
    from pypdf import PdfWriter
    a = Archivio(tmp_path / "t.sqlite3")
    dominio.imposta_profilo(a, "tutor", "T")
    pid = dominio.crea_percorso(a, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune"})["id"]
    f = tmp_path / "vuoto.pdf"
    with open(f, "wb") as uscita:
        PdfWriter().write(uscita)
    assert f.stat().st_size > 0
    with pytest.raises(ErroreDominio, match="non contiene pagine"):
        documenti.carica_documento(a, "tutor", pid, "ptof", f)
    assert a.righe("SELECT * FROM documento") == []
    assert list((cartella_dati / "documenti").iterdir()) == []        # nessuna copia lasciata
    assert dominio.leggi_percorso(a, pid) and dominio.valida_integrita(a) == []
    _ripristinabile(a, tmp_path, "g5_03")
    a.chiudi()


# ---------------------------------------------------------------- G5-04: celle del Word

def _docx_tabella(percorso, unisci=False):
    import docx
    d = docx.Document()
    tab = d.add_table(rows=1, cols=3)
    if unisci:
        tab.cell(0, 0).merge(tab.cell(0, 1))
        tab.cell(0, 0).text = "M"
        tab.cell(0, 2).text = "C"
    else:
        for j, t in enumerate(("A", "A", "B")):
            tab.cell(0, j).text = t
    d.save(str(percorso))


def test_g5_04_docx_celle_distinte_identiche(tmp_path):
    """Sul commit a45a825 il confronto sul testo eliminava la seconda «A»: «A | B» invece di «A | A | B»."""
    f = tmp_path / "t.docx"
    _docx_tabella(f)
    testi, _, _ = documenti.estrai_testo(f)
    assert testi == ["A | A | B"]


def test_g5_04_docx_celle_unite(tmp_path):
    """Protettivo: una cella unita su due colonne compare una volta sola (verde anche prima della correzione)."""
    f = tmp_path / "u.docx"
    _docx_tabella(f, unisci=True)
    testi, _, _ = documenti.estrai_testo(f)
    assert testi == ["M | C"]


# ---------------------------------------------------------------- G5-05: importazione in una sola transazione

def test_g5_05_importazione_atomica(tmp_path, monkeypatch):
    """Sul commit a45a825 crea_percorso confermava la sua transazione prima della fusione: un'altra richiesta poteva
    modificare il percorso appena creato, e la cancellazione compensativa dopo un errore la cancellava (la richiesta
    risultava riuscita, il dato spariva)."""
    cart = tmp_path / "condivisa"
    cart.mkdir()
    t = Archivio(tmp_path / "tutor.sqlite3")
    dominio.imposta_profilo(t, "tutor", "T")
    pid = dominio.crea_percorso(t, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                             "cartella_scambio": str(cart)})["id"]
    scambio.scrivi(t, pid)
    n = Archivio(tmp_path / "neo.sqlite3")
    dominio.imposta_profilo(n, "neoassunto", "N")
    i = Interferenza()
    crea = dominio.crea_percorso
    applica = scambio._applica_dati

    def crea_lento(*args, **kw):
        esito = crea(*args, **kw)
        i.pausa_se_a()  # A ha creato il percorso, non ancora applicato il file
        return esito

    def applica_guasto(*args, **kw):
        raise ErroreDominio("guasto simulato durante la fusione")

    monkeypatch.setattr(dominio, "crea_percorso", crea_lento)
    monkeypatch.setattr(scambio, "_applica_dati", applica_guasto)
    bloccato = i.sequenza(lambda: scambio.importa_percorso(n, cart, scambio.nome_file(pid, "tutor")),
                          lambda: dominio.aggiorna_percorso(n, "neoassunto", pid, {"scuola": "Scuola B"}))
    monkeypatch.setattr(scambio, "_applica_dati", applica)
    monkeypatch.setattr(dominio, "crea_percorso", crea)
    assert bloccato, "un'altra richiesta ha visto il percorso a metà importazione"
    assert i.esiti["A"][0] == "errore"
    assert i.esiti["B"][0] == "errore"                       # il percorso non c'è: niente esito «riuscito» perso
    assert n.righe("SELECT * FROM percorso") == []
    r = scambio.importa_percorso(n, cart, scambio.nome_file(pid, "tutor"))
    assert r["importato"] and dominio.valida_integrita(n) == []
    t.chiudi()
    n.chiudi()


# ---------------------------------------------------------------- G5-06: storia dei proprietari e stati nel ripristino

def _backup_con_compito_rev2(a, pid):
    cid = a.riga("SELECT id FROM compito WHERE percorso_id = ? AND creato_da = 'tutor' ORDER BY ordine LIMIT 1",
                 (pid,))["id"]
    dominio.modifica_compito(a, "tutor", cid, {"note": "rev 2"})
    assert dominio.leggi_compito(a, cid)["rev_definizione"] == 2
    return cid, esporta.backup_json(a)


def test_g5_06_storia_senza_revisione_uno(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Sul commit a45a825 il ripristino accettava una storia [[2, proprietario]]: valida_integrita controllava solo il
    proprietario alla revisione corrente, mentre lo scambio la rifiuta (deve cominciare dalla revisione 1)."""
    cid, b = _backup_con_compito_rev2(archivio, percorso_tutor["id"])
    for s in b["tabelle"]["storia_proprietario"]:
        if s["compito_id"] == cid:
            s["rev_definizione"] = 2
    vuoto = Archivio(tmp_path / "v.sqlite3")
    with pytest.raises(ErroreDominio, match="storia dei proprietari"):
        esporta.ripristina_json(vuoto, b)
    vuoto.chiudi()


@pytest.mark.parametrize("alterazione", ["oltre_la_revisione", "proprietario_finale"])
def test_g5_06_storia_incoerente_in_altri_modi(cartella_dati, archivio, percorso_tutor, tmp_path, alterazione):
    cid, b = _backup_con_compito_rev2(archivio, percorso_tutor["id"])
    storia = b["tabelle"]["storia_proprietario"]
    prop = next(s for s in storia if s["compito_id"] == cid)["proprietario"]
    altro = "tutor" if prop != "tutor" else "neoassunto"
    if alterazione == "oltre_la_revisione":
        storia.append({"compito_id": cid, "rev_definizione": 3, "proprietario": prop})
    else:
        storia.append({"compito_id": cid, "rev_definizione": 2, "proprietario": altro})
    vuoto = Archivio(tmp_path / "v.sqlite3")
    with pytest.raises(ErroreDominio, match="storia dei proprietari"):
        esporta.ripristina_json(vuoto, b)
    vuoto.chiudi()


@pytest.mark.parametrize("campo,valore", [("stato_tutor", "fatto"), ("rifdef_stato_tutor", 1)])
def test_g5_06_stato_mai_impostato_canonico(cartella_dati, archivio, percorso_tutor, tmp_path, campo, valore):
    """Stessa forma cercata altrove (§4.2): uno stato con revisione 0 è quello iniziale («da fare», senza origine).
    Uno stato «fatto» con revisione 0 non si propagherebbe mai al collega (le copie divergerebbero)."""
    b = esporta.backup_json(archivio)
    c = next(c for c in b["tabelle"]["compito"] if c["rev_stato_tutor"] == 0)
    c[campo] = valore
    vuoto = Archivio(tmp_path / "v.sqlite3")
    with pytest.raises(ErroreDominio, match="stato del tutor"):
        esporta.ripristina_json(vuoto, b)
    vuoto.chiudi()


def test_g5_06_storia_scambio_e_ripristino_stessa_regola():
    """Il validatore della storia è uno solo: lo usano lo scambio e valida_integrita."""
    v = dominio.valida_storia_proprietario
    v([(1, "tutor")], 3, "tutor")
    v([(1, "tutor"), (3, "neoassunto")], 3, "neoassunto")
    for storia, rev, prop in [([], 1, "tutor"), ([(2, "tutor")], 2, "tutor"), ([(1, "tutor"), (4, "tutor")], 3, "tutor"),
                              ([(1, "tutor")], 1, "neoassunto"), ([(1, "tutor"), (1, "neoassunto")], 2, "neoassunto"),
                              ([(1, "x")], 1, "x")]:
        with pytest.raises(ErroreDominio, match="(?i)storia dei proprietari"):
            v(storia, rev, prop)


def test_g5_06_scambio_rifiuta_storia_senza_revisione_uno(coppia):
    """Lacuna trovata dall'autore cercando la stessa forma (§4.2): nessun test sorvegliava il controllo della storia nello
    scambio. Una storia che non comincia dalla revisione 1 rende il file inapplicabile."""
    t, n, pid, cart = coppia
    cid = t.riga("SELECT id FROM compito WHERE percorso_id = ? ORDER BY ordine LIMIT 1", (pid,))["id"]
    dominio.modifica_compito(t, "tutor", cid, {"note": "rev 2"})
    doc = scambio.esporta(t, pid)
    c = next(c for c in doc["dati"]["compiti_definiti"] if c["id"] == cid)
    c["storia_proprietario"] = [[2, c["proprietario"]]]
    _scrivi_doc(cart, doc)
    prima = esporta.confronto_canonico(n)
    with pytest.raises(ErroreDominio, match="Un compito del file ha una storia dei proprietari incoerente"):
        scambio.leggi_e_applica(n, pid, cart)
    assert esporta.confronto_canonico(n) == prima


# ---------------------------------------------------------------- G5-07: esito della sincronizzazione

def test_g5_07_giorni_in_sospeso(coppia):
    """Sul commit a45a825 il tutor riceveva «esito: applicato, sospesi: 0» pur non avendo recepito i giorni di
    settembre 2026 (fuori dal suo nuovo anno 2027/28), che restano da applicare."""
    t, n, pid, cart = coppia
    dominio.imposta_giorni_mese(n, "neoassunto", pid, "2026-09", 20, 10)
    scambio.scrivi(n, pid)
    dominio.aggiorna_percorso(t, "tutor", pid, {"anno_scolastico": "2027/28"})
    r = scambio.leggi_e_applica(t, pid, cart)
    assert r["esito"] == "parziale" and r["sospesi"] == 1
    assert any("in sospeso" in x for x in r["avvisi"])
    dominio.elimina_giorni_mese(n, "neoassunto", pid, "2026-09")
    scambio.scrivi(n, pid)
    assert scambio.leggi_e_applica(t, pid, cart)["esito"] == "applicato"


def test_g5_07_stato_di_compito_non_ancora_arrivato_e_in_sospeso(coppia):
    """Stessa forma (§4.2): lo stato di un compito la cui definizione non è ancora arrivata resta in sospeso."""
    t, n, pid, cart = coppia
    c = dominio.crea_compito(n, "neoassunto", pid, {"titolo": "Mio", "fase": "formazione", "proprietario": "neoassunto",
                                                     "fonte": "inserito a mano"})
    dominio.cambia_stato(n, "neoassunto", c["id"], "fatto")
    doc = scambio.esporta(n, pid)
    doc["dati"]["compiti_definiti"] = []                    # la definizione arriverà con un file successivo
    _scrivi_doc(cart, doc)
    r = scambio.leggi_e_applica(t, pid, cart)
    assert r["esito"] == "parziale" and r["sospesi"] == 1
