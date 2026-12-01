"""Regressioni dell'audit giro 13: citazioni senza equivalenze che cambiano il senso, revisioni e pagine con la regola
unica e nei limiti degli interi di SQLite, riverifica anche al rifiuto, ore mostrate mai in contraddizione con la
soglia.

Ogni test è stato eseguito sul commit b7bf0e7 (codice di 2e98314) prima della correzione e lì falliva per la ragione
descritta nel suo commento, salvo quelli dichiarati protettivi (vedi LAVORI/AUDIT/giro13/RIMEDIAZIONE.md)."""

import json

import pytest

from tutorprova import config, documenti, dominio, esporta, scambio
from tutorprova.ai import proposte
from tutorprova.db import Archivio
from tutorprova.dominio import ErroreDominio


# ---------------------------------------------------------------- G13-01

@pytest.mark.parametrize("originale,citato", [
    ("Consegna entro 1-2 dicembre 2026", "Consegna entro 12 dicembre 2026"),
    ("Il valore è -12 punti nella scala", "Il valore è 12 punti nella scala"),
    ("Riunione il 3-4 marzo 2027 in aula", "Riunione il 34 marzo 2027 in aula"),
    ("Consegna entro 1-\n2 dicembre 2026", "Consegna entro 12 dicembre 2026"),
    ("Codice classe A-020 per fisica", "Codice classe A020 per fisica"),
])
def test_g13_01_trattini_che_cambiano_il_senso(originale, citato):
    """Sul commit b7bf0e7 _contiene toglieva tutti i trattini: «1-2 dicembre» e «12 dicembre» risultavano lo stesso
    testo (e così «-12» e «12»). Anche la sillabazione a fine riga univa le cifre («1-\\n2» → «12»)."""
    assert not proposte._contiene(originale, citato)


@pytest.mark.parametrize("originale,citato", [
    ("Il bilancio iniziale delle competenze va con-\nsegnato entro il\n31 ottobre", "va consegnato entro il 31 ottobre"),
    ("Il «patto per lo sviluppo professionale» si firma dopo.", "il \"patto per lo sviluppo professionale\" si firma"),
    ("Consegna   entro\til 31 ottobre 2026", "consegna entro il 31 ottobre 2026"),
    ("Consegna entro 1–2 dicembre 2026", "Consegna entro 1-2 dicembre 2026"),
])
def test_g13_01_normalizzazioni_legittime_restano(originale, citato):
    """Protettivo: sillabazione di parole a fine riga, virgolette, spazi, maiuscole, trattini tipografici equivalenti."""
    assert proposte._contiene(originale, citato)


def test_g13_01_approvazione_non_attribuisce_al_documento_una_data_falsa(cartella_dati, archivio, percorso_tutor,
                                                                         tmp_path):
    """Sul commit b7bf0e7 la proposta risultava «trovata» e, approvata con conferma, il compito aveva scadenza
    12/12/2026 con natura «documento» e fonte «ptof.txt testo unico: «Consegna entro 12 dicembre 2026»»."""
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte", "ai_privacy_ok": {"ponte": True}})
    pid = percorso_tutor["id"]
    f = tmp_path / "ptof.txt"
    f.write_text("Consegna entro 1-2 dicembre 2026", encoding="utf-8")
    d = documenti.carica_documento(archivio, "tutor", pid, "ptof", f)
    q = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito",
                      {"fase": "avvio", "titolo": "Consegna", "proprietario": "neoassunto", "scadenza": "2026-12-12"},
                      {"documento_id": d["id"], "pagina": 1, "testo": "Consegna entro 12 dicembre 2026"})
    assert q["verifica_citazione"] == "non_trovata"
    c = proposte.approva(archivio, "tutor", q["id"], {"conferma_data_documentale": True})["creato"]
    assert c["natura_scadenza"] == "utente" and c["fonte"].endswith(proposte.MARCATORE_NON_VERIFICATA)


# ---------------------------------------------------------------- G13-02

@pytest.fixture
def coppia(tmp_path):
    cart = tmp_path / "condivisa"
    cart.mkdir()
    t, n = Archivio(tmp_path / "t.sqlite3"), Archivio(tmp_path / "n.sqlite3")
    dominio.imposta_profilo(t, "tutor", "T")
    dominio.imposta_profilo(n, "neoassunto", "N")
    p = dominio.crea_percorso(t, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                           "data_presa_servizio": "2026-09-01", "nome_tutor": "T",
                                           "nome_neoassunto": "N", "cartella_scambio": str(cart)})
    scambio.scrivi(t, p["id"])
    scambio.importa_percorso(n, cart, f"{p['id']}__tutor.tpx.json")
    yield t, n, p["id"], cart
    t.chiudi()
    n.chiudi()


def _guasta(cart, pid, ruolo, f):
    file = cart / scambio.nome_file(pid, ruolo)
    doc = json.loads(file.read_text(encoding="utf-8"))
    f(doc)
    doc["sha256"] = scambio.hash_dati(doc["dati"])
    file.write_text(json.dumps(doc), encoding="utf-8")


ENORME = 9223372036854775808  # 2**63: non rappresentabile come intero SQLite


@pytest.mark.parametrize("dove,valore", [
    ("percorso.rev", "2"), ("percorso.rev", 2.0), ("percorso.rev", True), ("percorso.rev", ENORME),
    ("percorso.rev", 0),
    ("compito.rev_definizione", "2"), ("compito.rev_definizione", 2.0), ("compito.rev_definizione", ENORME),
    ("compito.storia", "1"), ("compito.storia", 1.0), ("compito.storia", ENORME),
    ("compito.ordine", ENORME),
])
def test_g13_02_revisioni_dello_scambio_con_la_regola_unica(coppia, dove, valore):
    """Sul commit b7bf0e7 la revisione «"2"» o «2.0» del percorso o di un compito era applicata (la regola dello
    scambio convertiva stringhe e decimali interi, quella del ripristino no); 2**63 dava OverflowError, errore
    imprevisto. Ora: file rifiutato per intero con un messaggio, archivio invariato."""
    t, n, pid, cart = coppia
    dominio.aggiorna_percorso(t, "tutor", pid, {"scuola": "Scuola nuova"})
    cid = t.riga("SELECT id FROM compito WHERE percorso_id = ? AND creato_da = 'tutor' LIMIT 1", (pid,))["id"]
    dominio.modifica_compito(t, "tutor", cid, {"note": "nuova nota"})
    scambio.scrivi(t, pid)

    def guasta(doc):
        dati = doc["dati"]
        c = next(x for x in dati["compiti_definiti"] if x["id"] == cid)
        if dove == "percorso.rev":
            dati["percorso"]["rev"] = valore
        elif dove == "compito.rev_definizione":
            c["rev_definizione"] = valore
        elif dove == "compito.storia":
            c["storia_proprietario"][0][0] = valore
        else:
            c["ordine"] = valore
    _guasta(cart, pid, "tutor", guasta)
    prima = esporta.confronto_canonico(n)
    with pytest.raises(ErroreDominio):
        scambio.leggi_e_applica(n, pid, cart)
    assert esporta.confronto_canonico(n) == prima


def test_g13_02_revisione_massima_ammessa_e_incrementabile():
    """La revisione ammessa ha un massimo che lascia spazio all'incremento (rev + 1) senza uscire dagli interi SQLite."""
    assert dominio.valida_revisione(dominio.MAX_REVISIONE, 1) == dominio.MAX_REVISIONE
    assert dominio.MAX_REVISIONE + 1 <= dominio.MAX_INTERO_SQLITE
    with pytest.raises(ErroreDominio):
        dominio.valida_revisione(dominio.MAX_REVISIONE + 1, 1)


# ---------------------------------------------------------------- G13-03

@pytest.mark.parametrize("pagina", [10 ** 30, 2 ** 63, 2 ** 62])
def test_g13_03_pagina_non_rappresentabile(cartella_dati, archivio, percorso_tutor, tmp_path, pagina):
    """Sul commit b7bf0e7: OverflowError (Python int too large to convert to SQLite INTEGER) nella creazione della
    proposta, perché la pagina entrava nella seconda interrogazione."""
    pid = percorso_tutor["id"]
    f = tmp_path / "ptof.txt"
    f.write_text("Il bilancio si consegna entro il 31 ottobre 2026.", encoding="utf-8")
    d = documenti.carica_documento(archivio, "tutor", pid, "ptof", f)
    cit = {"documento_id": d["id"], "pagina": pagina, "testo": "si consegna entro il 31 ottobre"}
    try:
        esito, _ = proposte.verifica_citazione(archivio, pid, cit)
        assert esito == "non_trovata"
    except ErroreDominio:
        pass
    with pytest.raises(ErroreDominio, match="pagina"):
        dominio.valida_citazione(cit)


# ---------------------------------------------------------------- G13-04

def test_g13_04_rifiuto_riverifica(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Sul commit b7bf0e7, dopo l'eliminazione del documento, la proposta in attesa diceva «non_trovata» ma il rifiuto
    salvava di nuovo «trovata» (l'esito della creazione)."""
    pid = percorso_tutor["id"]
    f = tmp_path / "ptof.txt"
    f.write_text("Il bilancio si consegna entro il 31 ottobre 2026.", encoding="utf-8")
    d = documenti.carica_documento(archivio, "tutor", pid, "ptof", f)
    p = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito",
                      {"fase": "avvio", "titolo": "Bilancio", "proprietario": "neoassunto", "scadenza": "2026-10-31"},
                      {"documento_id": d["id"], "pagina": 1, "testo": "si consegna entro il 31 ottobre 2026"})
    assert p["verifica_citazione"] == "trovata"
    documenti.elimina_documento(archivio, "tutor", d["id"])
    r = proposte.rifiuta(archivio, p["id"])
    assert r["stato"] == "rifiutata" and r["verifica_citazione"] == "non_trovata"
    salvato = archivio.riga("SELECT verifica_citazione FROM proposta_ai WHERE id = ?", (p["id"],))
    assert salvato["verifica_citazione"] == "non_trovata"


# ---------------------------------------------------------------- G13-05

def _neo(tmp_path):
    a = Archivio(tmp_path / "n.sqlite3")
    dominio.imposta_profilo(a, "neoassunto", "N")
    p = dominio.crea_percorso(a, "neoassunto", {"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                                "data_presa_servizio": "2026-09-01", "nome_tutor": "T",
                                                "nome_neoassunto": "N"})
    return a, p["id"]


def test_g13_05_ore_mostrate_coerenti_con_la_soglia(tmp_path):
    """Sul commit b7bf0e7 11,999 ore di laboratorio si mostravano «12 ore su 12» con «Mancano 0 ore»; 6,001 ore di
    incontri «6 ore (di norma fino a 6)» con «Oltre il limite»; il totale 49,999 «50 ore su 50 — sotto la soglia».
    Ora il valore mostrato non contraddice mai il confronto: sotto la soglia si arrotonda per difetto, oltre il limite
    per eccesso."""
    a, pid = _neo(tmp_path)
    dominio.aggiungi_attivita(a, "neoassunto", pid, "laboratori", "2026-10-01", 11.999)
    dominio.aggiungi_attivita(a, "neoassunto", pid, "incontri", "2026-10-01", 6.001)
    dominio.aggiungi_attivita(a, "neoassunto", pid, "online", "2026-10-01", 12)
    dominio.aggiungi_attivita(a, "neoassunto", pid, "online", "2026-10-02", 8)
    dominio.aggiungi_attivita(a, "tutor", pid, "peer_to_peer", "2026-10-03", 11.999)  # come arriverebbe dal tutor
    ct = dominio.contatore_ore(a, pid)
    c = {x["categoria"]: x for x in ct["categorie"]}
    assert c["laboratori"]["sotto_soglia"] and c["laboratori"]["ore"] < 12
    assert c["incontri"]["oltre_soglia"] and c["incontri"]["ore"] > 6
    assert ct["sotto_soglia"] and ct["totale"] < 50  # 11,999 + 6,001 + 20 + 11,999 = 49,999
    a.chiudi()


def test_g13_05_valori_esatti_invariati(tmp_path):
    """Protettivo: i valori esatti si mostrano come sono (12 su 12 raggiunta; 11,99 resta 11,99)."""
    a, pid = _neo(tmp_path)
    dominio.aggiungi_attivita(a, "neoassunto", pid, "laboratori", "2026-10-01", 12)
    dominio.aggiungi_attivita(a, "neoassunto", pid, "online", "2026-10-01", 11.99)
    c = {x["categoria"]: x for x in dominio.contatore_ore(a, pid)["categorie"]}
    assert c["laboratori"]["ore"] == 12 and not c["laboratori"]["sotto_soglia"]
    assert c["online"]["ore"] == 11.99
    a.chiudi()
