"""Regressioni dell'audit giro 7: controlli che non devono dare esito positivo senza che la proprietà sia vera
(citazioni, copertura dei documenti), segreti fuori dai registri, nessuna perdita silenziosa nell'Excel, tipi JSON
inattesi rifiutati con un messaggio.

Ogni test è stato eseguito sul commit beec6d5 prima della correzione e lì falliva per la ragione descritta nel suo
commento, salvo quelli dichiarati protettivi (vedi LAVORI/AUDIT/giro7/RIMEDIAZIONE.md)."""

import pytest

from tutorprova import config, dominio, esporta
from tutorprova import modello_nazionale as mn
from tutorprova.ai import chiavi, coordinatore, ponte, proposte, servizi, subagenti
from tutorprova.dominio import ErroreDominio

from test_ai import _documento


@pytest.fixture
def ai_accesa(cartella_dati):
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte"})


# ---------------------------------------------------------------- G7-01: citazioni vuote dopo la normalizzazione

@pytest.mark.parametrize("citato", ["----------", "– – – – – – – –", "-- -- -- -- -- --", "‐‐‐‐‐‐‐‐‐‐‐‐"])
def test_g7_01_citazione_vuota_dopo_normalizzazione(citato):
    """Sul commit beec6d5 «----------» superava la lunghezza minima e, senza trattini, diventava la stringa vuota,
    contenuta in ogni testo: _contiene restituiva True."""
    assert proposte._contiene("Una frase totalmente diversa.", citato) is False


def test_g7_01_citazione_senza_lettere_ne_cifre(archivio, percorso_tutor):
    assert proposte._contiene("!!!!!!!!!!!! e poi testo", "!!!!!!!!!!!!") is False


def test_g7_01_lunghezza_controllata_anche_senza_trattini():
    """La stessa regola vale per la variante senza trattini: «ab-cd-ef-gh» senza trattini ha 8 caratteri, sotto il
    minimo di 10: non prova nulla (sul commit beec6d5 la lunghezza si controllava solo prima di toglierli)."""
    assert proposte._contiene("xx abcdefgh yy", "ab-cd-ef-gh") is False


def test_g7_01_citazioni_vere_restano_trovate():
    """Protettivo: sillabazione, trattini e virgolette continuano a funzionare."""
    pagina = "Il bilancio ini-\nziale delle competenze va consegnato entro il 31 ottobre; il peer-to-peer dura 12 ore."
    assert proposte._contiene(pagina, "il bilancio iniziale delle competenze")
    assert proposte._contiene(pagina, "il peer to peer dura 12 ore") is False   # senza trattini non è lo stesso testo
    assert proposte._contiene(pagina, "il peer-to-peer dura 12 ore")
    # G13-01 (audit giro 13): i trattini non si ignorano più (toglierli può cambiare il senso: «1-2» ≠ «12»)
    assert proposte._contiene(pagina, "il peertopeer dura 12 ore") is False


def test_g7_01_fino_al_compito_approvato(archivio, percorso_tutor):
    """Sul commit beec6d5 la proposta risultava «trovata» e il compito approvato non portava il contrassegno."""
    pid = percorso_tutor["id"]
    did = _documento(archivio, pid, ["Una frase totalmente diversa."], nome="test.txt", totali=None)
    archivio.esegui("UPDATE documento SET pagine = NULL WHERE id = ?", (did,))
    p = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito",
                      {"titolo": "Consegnare il modulo", "fase": "avvio", "proprietario": "tutor"},
                      {"documento_id": did, "pagina": 1, "testo": "----------"})
    assert p["verifica_citazione"] == "non_trovata"
    proposte.approva(archivio, "tutor", p["id"])
    c = archivio.riga("SELECT fonte FROM compito WHERE titolo = 'Consegnare il modulo'")
    assert proposte.MARCATORE_NON_VERIFICATA in c["fonte"]


# ---------------------------------------------------------------- G7-02: copertura dichiarata all'assistente

def test_g7_02_pdf_illeggibile_non_dichiarato_incluso(archivio, percorso_tutor, ai_accesa):
    """Sul commit beec6d5 un PDF senza pagine note e senza testo era «testo unico … incluso per intero»."""
    pid = percorso_tutor["id"]
    did = _documento(archivio, pid, [], nome="corrotto.pdf")
    archivio.esegui("UPDATE documento SET pagine = NULL WHERE id = ?", (did,))
    r = ponte.prepara(archivio, pid, "estrattore_scadenze", "", [did])
    assert "incluso per intero" not in r["messaggio"]
    assert "corrotto.pdf: nessun testo disponibile" in r["messaggio"]
    assert r["copertura"][0]["testo_disponibile"] is False


@pytest.mark.parametrize("nome,pagine,testi", [("vuoto.docx", None, [""]), ("scansione.pdf", 2, ["", ""]),
                                               ("immagine.png", None, [])])
def test_g7_02_documenti_senza_testo(archivio, percorso_tutor, ai_accesa, nome, pagine, testi):
    pid = percorso_tutor["id"]
    did = _documento(archivio, pid, testi, nome=nome, totali=pagine)
    if pagine is None:
        archivio.esegui("UPDATE documento SET pagine = NULL WHERE id = ?", (did,))
    r = ponte.prepara(archivio, pid, "estrattore_scadenze", "", [did])
    assert f"{nome}: nessun testo disponibile" in r["messaggio"]
    assert "incluso per intero" not in r["messaggio"] and "incluse le pagine" not in r["messaggio"]


def test_g7_02_pagina_senza_testo_non_contata_come_inclusa(archivio, percorso_tutor, ai_accesa):
    """Stessa forma: una pagina scansionata (senza testo) non è «inclusa»; la copertura la nomina."""
    pid = percorso_tutor["id"]
    did = _documento(archivio, pid, ["testo della prima pagina del decreto", "", "testo della terza pagina"],
                     nome="decreto.pdf")
    r = ponte.prepara(archivio, pid, "estrattore_scadenze", "", [did])
    assert r["copertura"][0]["pagine_incluse"] == [1, 3]
    assert r["copertura"][0]["pagine_senza_testo"] == [2]
    assert "incluse le pagine 1, 3 su 3; pagine senza testo estraibile (forse scansioni): 2" in r["messaggio"]
    assert "TRONCATO" not in r["messaggio"]


def test_g7_02_word_con_testo_dichiarato_con_il_suo_ambito(archivio, percorso_tutor, ai_accesa):
    """Un Word con testo è «testo unico» con l'indicazione di cosa si legge. G8-01 (audit giro 8): questo test, nato
    protettivo al giro 7, esigeva «incluso per intero», cioè fissava il difetto (note e commenti non si leggono)."""
    from tutorprova import documenti
    pid = percorso_tutor["id"]
    did = _documento(archivio, pid, ["Il patto si firma entro novembre."], nome="patto.docx")
    archivio.esegui("UPDATE documento SET pagine = NULL WHERE id = ?", (did,))
    r = ponte.prepara(archivio, pid, "estrattore_scadenze", "", [did])
    assert "patto.docx: testo unico (documento senza numeri di pagina)" in r["messaggio"]
    assert documenti.AMBITO_WORD in r["messaggio"] and "per intero" not in r["messaggio"]


# ---------------------------------------------------------------- G7-03: la chiave non arriva ai registri

@pytest.mark.parametrize("chiave", ["TEST_FITTIZIO\nSECONDA_PARTE", "abc\rdef", "con spazio", "àccentata", "tab\tx"])
def test_g7_03_chiave_con_caratteri_non_ammessi_rifiutata(cartella_dati, monkeypatch, chiave):
    """Sul commit beec6d5 una chiave con a capo o caratteri non stampabili era accettata e poi finiva
    nell'intestazione HTTP (e da lì nel testo dell'eccezione)."""
    monkeypatch.setattr(chiavi, "_kr", lambda: None)
    with pytest.raises(ErroreDominio, match="caratteri non ammessi"):
        chiavi.imposta_chiave("openai", chiave)
    assert "openai" not in chiavi._SESSIONE


def test_g7_03_chiave_gia_salvata_non_passa_nell_errore(cartella_dati, monkeypatch):
    """Una chiave già salvata con caratteri non ammessi (prima della correzione) non provoca un errore imprevisto con
    il suo valore dentro: errore leggibile, senza la chiave."""
    def vietato(*a, **k):
        raise AssertionError("nessuna richiesta deve partire")
    monkeypatch.setattr(servizi, "_apri", vietato)
    with pytest.raises(ErroreDominio) as e:
        servizi._post("openai", "https://esempio.invalid/v1/chat/completions",
                      {"Authorization": "Bearer TEST_FITTIZIO\nSECONDA_PARTE"}, {}, "TEST_FITTIZIO\nSECONDA_PARTE")
    assert "TEST_FITTIZIO" not in e.value.messaggio and "SECONDA_PARTE" not in e.value.messaggio


def test_g7_03_intestazione_non_valida_dalla_libreria(cartella_dati, monkeypatch):
    """Se la libreria HTTP rifiuta un'intestazione (ValueError con il valore nel testo), l'errore diventa leggibile e
    non contiene il valore. Sul commit beec6d5 il ValueError usciva così com'era."""
    def apri(req, timeout):
        raise ValueError("Invalid header value b'Bearer SEGRETO_FITTIZIO_123'")
    monkeypatch.setattr(servizi, "_apri", apri)
    with pytest.raises(ErroreDominio) as e:
        servizi._post("openai", "https://esempio.invalid/v1", {"Authorization": "Bearer SEGRETO_FITTIZIO_123"}, {},
                      "SEGRETO_FITTIZIO_123")
    assert "SEGRETO_FITTIZIO_123" not in e.value.messaggio


# ---------------------------------------------------------------- G7-04: nessuna perdita silenziosa nell'Excel

@pytest.mark.parametrize("dove", ["titolo", "note", "punto"])
def test_g7_04_testo_oltre_il_limite_di_excel(archivio, percorso_tutor, tmp_path, dove):
    """Sul commit beec6d5 un testo di 32 771 caratteri diventava di 32 767 nella cella, senza avviso."""
    pid = percorso_tutor["id"]
    lungo = "A" * 32767 + "FINE"
    if dove == "punto":
        dominio.crea_punto(archivio, "tutor", pid, {"domanda": lungo})
    else:
        dominio.crea_compito(archivio, "tutor", pid, {"fase": "avvio", "titolo": "breve", "proprietario": "tutor",
                                                      dove: lungo})
    destinazione = tmp_path / "s.xlsx"
    with pytest.raises(ErroreDominio, match="32767"):
        esporta.scadenzario_xlsx(archivio, "tutor", pid, destinazione)
    assert not destinazione.exists()


def test_g7_04_testo_al_limite_esportato_intero(archivio, percorso_tutor, tmp_path):
    """Protettivo: esattamente 32 767 caratteri entrano interi."""
    import openpyxl
    pid = percorso_tutor["id"]
    dominio.crea_compito(archivio, "tutor", pid, {"fase": "avvio", "titolo": "B" * 32767, "proprietario": "tutor"})
    f = esporta.scadenzario_xlsx(archivio, "tutor", pid, tmp_path / "s.xlsx")
    valori = [c.value for r in openpyxl.load_workbook(f)["Scadenzario"].iter_rows() for c in r]
    assert "B" * 32767 in valori


# ---------------------------------------------------------------- G7-05: tipi JSON inattesi

@pytest.mark.parametrize("nome", [[], {}, None, 123, True, ["pianificatore"]])
def test_g7_05_tipo_subagente_non_valido_nel_piano(nome):
    """Sul commit beec6d5 un nome lista o dizionario dava «TypeError: unhashable type»."""
    with pytest.raises(ErroreDominio, match="subagente"):
        coordinatore.valida_piano({"passi": [{"subagente": nome}]}, set())


@pytest.mark.parametrize("nome", [[], {}, None, 123])
def test_g7_05_tipo_subagente_non_valido_nel_ponte(archivio, percorso_tutor, ai_accesa, nome):
    with pytest.raises(ErroreDominio, match="ubagente"):
        ponte.prepara(archivio, percorso_tutor["id"], nome, "", [])
    assert subagenti.valida_uscita(nome, {}) != []


@pytest.mark.parametrize("campo", ["titolo", "descrizione", "fonte", "consegna_a", "note"])
@pytest.mark.parametrize("valore", [True, 12, ["x"], {"a": 1}])
def test_g7_05_testi_del_compito_devono_essere_testo(archivio, percorso_tutor, campo, valore):
    """Stessa forma (§4.2), trovata dall'autore provando tutti gli ingressi dell'API: una descrizione `true` dava un
    errore imprevisto (AttributeError) invece di un messaggio."""
    with pytest.raises(ErroreDominio):
        dominio.crea_compito(archivio, "tutor", percorso_tutor["id"],
                             {"fase": "avvio", "titolo": "ok", "proprietario": "tutor", "fonte": "a mano", campo: valore})


@pytest.mark.parametrize("tipo", [[], {}, ["ptof"]])
def test_g7_05_tipo_di_documento_non_hashable(archivio, percorso_tutor, tipo):
    with pytest.raises(ErroreDominio, match="Tipo di documento"):
        dominio.imposta_checklist(archivio, percorso_tutor["id"], tipo, "non_pertinente", "x")


# ---------------------------------------------------------------- osservazione del revisore: fonti del modello

FONTI_ATTESE = {
    # Valori del modello al giro 7. Le disposizioni a cui rimandano sono state confrontate dal vivo con il testo del
    # DM 226/2022 dai revisori dei giri 5, 6 e 7 (tabelle del §7 delle loro risposte; PDF USR Lazio e copia di
    # Tecnica della Scuola). La tabella è scritta qui, fuori dal modello: cambiare un riferimento richiede di
    # cambiarlo in due posti, consapevolmente.
    'N01': 'DM 226/2022 art. 12 c. 1',
    'N02': 'Organizzazione suggerita dal programma, collegata a DM 226/2022 art. 12 c. 4',
    'N03': 'DM 226/2022 art. 4 c. 3',
    'N04': 'Organizzazione suggerita dal programma, collegata a DM 226/2022 art. 4 c. 3',
    'N05': 'Organizzazione suggerita dal programma, collegata a DM 226/2022 art. 4 c. 1 lett. d',
    'N06': 'DM 226/2022 art. 5 c. 1-2',
    'N07': 'DM 226/2022 art. 5 c. 1-2',
    'N08': 'DM 226/2022 art. 4 c. 3',
    'N09': 'DM 226/2022 art. 5 c. 3',
    'N10': 'DM 226/2022 art. 5 c. 3',
    'N11': 'DM 226/2022 art. 9 c. 1-2',
    'N12': 'DM 226/2022 art. 9 c. 2',
    'N13': 'DM 226/2022 art. 9 c. 1-2',
    'N14': 'DM 226/2022 art. 15 c. 5',
    'N15': 'DM 226/2022 art. 7',
    'N16': 'DM 226/2022 art. 8 c. 2-3',
    'N17': 'DM 226/2022 art. 10 c. 2',
    'N18': 'DM 226/2022 art. 11 c. 1',
    'N19': 'DM 226/2022 art. 5 c. 4',
    'N20': 'DM 226/2022 art. 13 c. 3',
    'N21': 'DM 226/2022 art. 13 c. 2',
    'N22': 'Organizzazione suggerita dal programma, collegata a DM 226/2022 art. 3',
    'N23': 'DM 226/2022 art. 13 c. 1-3',
    'N24': 'DM 226/2022 art. 14 c. 6',
}


def test_fonti_del_modello_fissate():
    """Osservazione del giro 7 (non un rilievo): una fonte cambiata in «art. 999» lasciava verde test_modello.py.
    Ogni fonte del modello nazionale deve coincidere con la tabella scritta a mano."""
    attuali = {c["codice_modello"]: c["fonte"] for c in mn.COMPITI}
    assert set(attuali) == set(FONTI_ATTESE), sorted(set(attuali) ^ set(FONTI_ATTESE))
    diverse = {k: (attuali[k], FONTI_ATTESE[k]) for k in attuali if attuali[k] != FONTI_ATTESE[k]}
    assert diverse == {}


def test_g7_05_punto_dallo_scambio_con_tipi_inattesi(tmp_path):
    """Stessa forma nello scambio: un punto aperto con la domanda `true` (impronta ricalcolata) era inserito come
    intero, senza errore e senza che la barriera lo vedesse. Ora vale la regola unica dei punti."""
    import json
    from tutorprova import scambio
    from tutorprova.db import Archivio
    cart = tmp_path / "c"
    cart.mkdir()
    t = Archivio(tmp_path / "t.sqlite3")
    n = Archivio(tmp_path / "n.sqlite3")
    dominio.imposta_profilo(t, "tutor", "T")
    dominio.imposta_profilo(n, "neoassunto", "N")
    pid = dominio.crea_percorso(t, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                             "cartella_scambio": str(cart)})["id"]
    scambio.scrivi(t, pid)
    scambio.importa_percorso(n, cart, scambio.nome_file(pid, "tutor"))
    dominio.crea_punto(t, "tutor", pid, {"domanda": "Chi firma il patto?"})
    doc = scambio.esporta(t, pid)
    doc["dati"]["punti_aperti"][0]["domanda"] = True
    doc["sha256"] = scambio.hash_dati(doc["dati"])
    (cart / scambio.nome_file(pid, "tutor")).write_text(json.dumps(doc), encoding="utf-8")
    with pytest.raises(ErroreDominio, match="«domanda» deve essere un testo"):
        scambio.leggi_e_applica(n, pid, cart)
    assert n.righe("SELECT * FROM punto_aperto") == []
    t.chiudi()
    n.chiudi()
