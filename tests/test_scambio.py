"""C14-C18: file di scambio (integrita', idempotenza, convergenza, dati propri protetti, scrittura atomica)."""

import json
import os
import shutil
import sqlite3
from pathlib import Path

import pytest

from tutorprova import dominio, scambio
from tutorprova.db import Archivio
from tutorprova.dominio import ErroreDominio


# ---------------------------------------------------------------- strumenti

@pytest.fixture
def coppia(tmp_path):
    """Due archivi distinti (tutor e neoassunto) e una cartella condivisa. Il tutor ha creato il percorso,
    il neoassunto lo ha importato dal primo file del tutor."""
    cart = tmp_path / "condivisa"
    cart.mkdir()
    t = Archivio(tmp_path / "tutor.sqlite3")
    n = Archivio(tmp_path / "neo.sqlite3")
    dominio.imposta_profilo(t, "tutor", "Tutor Prova")
    dominio.imposta_profilo(n, "neoassunto", "Neo Prova")
    perc = dominio.crea_percorso(t, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                              "data_presa_servizio": "2026-09-01", "scuola": "Scuola X",
                                              "nome_tutor": "Tutor Prova", "nome_neoassunto": "Neo Prova",
                                              "cartella_scambio": str(cart)})
    scambio.scrivi(t, perc["id"])
    scambio.importa_percorso(n, cart, f"{perc['id']}__tutor.tpx.json")
    yield {"t": t, "n": n, "pid": perc["id"], "cart": cart, "tmp": tmp_path}
    t.chiudi()
    n.chiudi()


def istantanea(a: Archivio, pid: str) -> dict:
    """Stato canonico dell'archivio relativo ai dati scambiati (senza timestamp locali)."""
    p = a.riga("SELECT * FROM percorso WHERE id = ?", (pid,))
    perc = {k: p[k] for k in (*dominio.CAMPI_PERCORSO_CONDIVISI, "creato_da", "rev")}
    compiti = {c["id"]: {k: c[k] for k in (*scambio.CAMPI_COMPITO, "stato_tutor", "stato_neoassunto",
                                           "rev_stato_tutor", "rev_stato_neoassunto")}
               for c in a.righe("SELECT * FROM compito WHERE percorso_id = ?", (pid,))}
    attivita = {r["id"]: {k: r[k] for k in scambio.CAMPI_ATTIVITA}
                for r in a.righe("SELECT * FROM attivita_oraria WHERE percorso_id = ?", (pid,))}
    giorni = {r["id"]: {k: r[k] for k in scambio.CAMPI_GIORNI}
              for r in a.righe("SELECT * FROM giorni_servizio WHERE percorso_id = ?", (pid,))}
    punti = {r["id"]: {k: r[k] for k in scambio.CAMPI_PUNTO}
             for r in a.righe("SELECT * FROM punto_aperto WHERE percorso_id = ?", (pid,))}
    return json.loads(json.dumps({"percorso": perc, "compiti": compiti, "attivita": attivita,
                                  "giorni": giorni, "punti": punti}, sort_keys=True))


def clona(a: Archivio, destinazione: Path) -> Archivio:
    """Copia fedele dell'archivio (stessi id), per far partire due sequenze dallo stesso stato."""
    dest = sqlite3.connect(str(destinazione))
    with a._lock:
        a._con.backup(dest)
    dest.close()
    return Archivio(destinazione)


def _compito_per_codice(a, pid, codice):
    return a.riga("SELECT * FROM compito WHERE percorso_id = ? AND codice_modello = ?", (pid, codice))


def _compiti_modello(a, pid, proprietario):
    return a.righe("SELECT * FROM compito WHERE percorso_id = ? AND codice_modello IS NOT NULL AND proprietario = ? "
                   "ORDER BY ordine", (pid, proprietario))


def divergi(t: Archivio, n: Archivio, pid: str):
    """Modifiche concorrenti su entrambi i lati, prima di qualunque scambio."""
    cond = _compiti_modello(t, pid, "entrambi")
    solo_t = _compiti_modello(t, pid, "tutor")
    solo_n = _compiti_modello(t, pid, "neoassunto")
    assert cond and solo_t and solo_n
    # tutor: modifica la definizione di un compito suo, cambia il proprio stato su due compiti, ore peer, punto
    dominio.modifica_compito(t, "tutor", cond[0]["id"], {"titolo": "Titolo ritoccato dal tutor", "note": "n1"})
    dominio.modifica_compito(t, "tutor", cond[0]["id"], {"note": "n2"})
    dominio.cambia_stato(t, "tutor", cond[0]["id"], "in_corso")
    dominio.cambia_stato(t, "tutor", solo_t[0]["id"], "fatto")
    dominio.cambia_stato(t, "tutor", solo_t[0]["id"], "in_corso")
    dominio.aggiungi_attivita(t, "tutor", pid, "peer_to_peer", "2026-10-10", 2, "osservazione")
    dominio.crea_punto(t, "tutor", pid, {"domanda": "Domanda del tutor"})
    dominio.aggiorna_percorso(t, "tutor", pid, {"scuola": "Scuola Y"})
    cT = dominio.crea_compito(t, "tutor", pid, {"fase": "avvio", "titolo": "Compito nuovo T",
                                                "proprietario": "entrambi", "fonte": "test"})
    # neoassunto: stati, compito proprio, ore, giorni, punto; prova a toccare un compito del tutor (rifiutato)
    dominio.cambia_stato(n, "neoassunto", cond[0]["id"], "fatto")
    dominio.cambia_stato(n, "neoassunto", solo_n[0]["id"], "in_corso")
    cN = dominio.crea_compito(n, "neoassunto", pid, {"fase": "formazione", "titolo": "Compito nuovo N",
                                                     "proprietario": "entrambi", "fonte": "test",
                                                     "scadenza": "2026-12-01"})
    dominio.aggiungi_attivita(n, "neoassunto", pid, "online", "2026-10-11", 3, "corso online")
    dominio.aggiungi_attivita(n, "neoassunto", pid, "incontri", "2026-10-12", 1)
    dominio.imposta_giorni_mese(n, "neoassunto", pid, "2026-09", 20, 18)
    dominio.crea_punto(n, "neoassunto", pid, {"domanda": "Domanda del neo"})
    return {"cond": cond[0]["id"], "solo_t": solo_t[0]["id"], "solo_n": solo_n[0]["id"],
            "cT": cT["id"], "cN": cN["id"]}


def scambia(x: Archivio, y: Archivio, pid: str, cart: Path):
    """x scrive, y legge e applica."""
    scambio.scrivi(x, pid, cart)
    return scambio.leggi_e_applica(y, pid, cart)


# ---------------------------------------------------------------- esportazione

def test_esporta_solo_dati_autorevoli(coppia):
    t, n, pid = coppia["t"], coppia["n"], coppia["pid"]
    ids = divergi(t, n, pid)
    dt = scambio.esporta(t, pid)
    dn = scambio.esporta(n, pid)
    assert dt["schema"] == "tutorprova.scambio/1" and dt["ruolo"] == "tutor"
    assert dt["sha256"] == scambio.hash_dati(dt["dati"])
    # percorso: solo il creatore; mai la cartella locale
    assert dt["dati"]["percorso"]["id"] == pid and dt["dati"]["percorso"]["scuola"] == "Scuola Y"
    assert "cartella_scambio" not in dt["dati"]["percorso"]
    assert dn["dati"]["percorso"] == {}
    # compiti definiti: solo i propri; stati: tutti i compiti, solo lo stato del proprio ruolo
    assert {c["creato_da"] for c in dt["dati"]["compiti_definiti"]} == {"tutor"}
    assert {c["creato_da"] for c in dn["dati"]["compiti_definiti"]} == {"neoassunto"}
    assert [c["id"] for c in dn["dati"]["compiti_definiti"]] == [ids["cN"]]
    totale = t.riga("SELECT COUNT(*) AS n FROM compito")["n"]
    assert len(dt["dati"]["stati"]) == totale  # tutti i compiti, di chiunque
    assert len(dn["dati"]["stati"]) == n.riga("SELECT COUNT(*) AS n FROM compito")["n"]
    assert all(set(s) == {"id", "stato_tutor", "rev_stato_tutor", "rifdef_stato_tutor"} for s in dt["dati"]["stati"])
    assert all(set(s) == {"id", "stato_neoassunto", "rev_stato_neoassunto", "rifdef_stato_neoassunto"}
               for s in dn["dati"]["stati"])
    # attivita', giorni, punti
    assert {x["registrata_da"] for x in dt["dati"]["attivita"]} == {"tutor"}
    assert {x["registrata_da"] for x in dn["dati"]["attivita"]} == {"neoassunto"}
    assert dt["dati"]["giorni"] == [] and len(dn["dati"]["giorni"]) == 1
    assert [x["domanda"] for x in dt["dati"]["punti_aperti"]] == ["Domanda del tutor"]
    assert [x["domanda"] for x in dn["dati"]["punti_aperti"]] == ["Domanda del neo"]


def test_importa_percorso(coppia):
    t, n, pid = coppia["t"], coppia["n"], coppia["pid"]
    pn = dominio.leggi_percorso(n, pid)
    pt = dominio.leggi_percorso(t, pid)
    assert pn["creato_da"] == "tutor" and pn["cartella_scambio"] == str(coppia["cart"])
    for k in dominio.CAMPI_PERCORSO_CONDIVISI:
        assert pn[k] == pt[k]
    assert pn["rev"] == pt["rev"]
    ct = {c["id"] for c in t.righe("SELECT id FROM compito")}
    cn = {c["id"] for c in n.righe("SELECT id FROM compito")}
    assert ct == cn and ct  # stesse definizioni, nessun modello istanziato localmente con id nuovi
    # il neoassunto non ha stati propri sovrascritti: tutti da_fare, rev 0
    assert all(c["stato_neoassunto"] == "da_fare" and c["rev_stato_neoassunto"] == 0 for c in n.righe("SELECT * FROM compito"))


def test_importa_percorso_file_rifiutato_non_lascia_percorsi(tmp_path):
    cart = tmp_path / "c"
    cart.mkdir()
    n = Archivio(tmp_path / "n.sqlite3")
    dominio.imposta_profilo(n, "neoassunto", "Neo")
    f = cart / "x__tutor.tpx.json"
    f.write_text("{non json", encoding="utf-8")
    with pytest.raises(ErroreDominio, match="JSON valido"):
        scambio.importa_percorso(n, cart, f.name)
    assert n.righe("SELECT * FROM percorso") == []
    n.chiudi()


# ---------------------------------------------------------------- C14

def _riscrivi(file: Path, modifica, ricalcola_hash=False):
    doc = json.loads(file.read_text(encoding="utf-8"))
    modifica(doc)
    if ricalcola_hash:
        doc["sha256"] = scambio.hash_dati(doc["dati"])
    file.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")


def test_hash_alterato(coppia):
    """C14: file con hash alterato rifiutato e nessun dato applicato."""
    t, n, pid, cart = coppia["t"], coppia["n"], coppia["pid"], coppia["cart"]
    divergi(t, n, pid)
    scambio.scrivi(t, pid, cart)
    prima = istantanea(n, pid)
    f = cart / scambio.nome_file(pid, "tutor")

    def altera(doc):  # il contenuto cambia, l'hash dichiarato no
        doc["dati"]["compiti_definiti"][0]["titolo"] = "TITOLO MANOMESSO"
        doc["dati"]["percorso"]["scuola"] = "MANOMESSA"
    _riscrivi(f, altera)
    with pytest.raises(ErroreDominio, match="sha256"):
        scambio.leggi_e_applica(n, pid, cart)
    assert istantanea(n, pid) == prima
    assert "MANOMESS" not in json.dumps(istantanea(n, pid))


@pytest.mark.parametrize("modifica,attesa", [
    (lambda d: d.__setitem__("schema", "tutorprova.scambio/99"), "schema"),
    (lambda d: d.__setitem__("percorso_id", "altro-percorso"), "percorso"),
    (lambda d: d.__setitem__("ruolo", "neoassunto"), "ruolo"),
])
def test_intestazione_non_valida(coppia, modifica, attesa):
    """I8: schema sconosciuto, percorso diverso, ruolo sbagliato: rifiutati dicendo quale controllo e' fallito."""
    t, n, pid, cart = coppia["t"], coppia["n"], coppia["pid"], coppia["cart"]
    divergi(t, n, pid)
    scambio.scrivi(t, pid, cart)
    prima = istantanea(n, pid)
    _riscrivi(cart / scambio.nome_file(pid, "tutor"), modifica, ricalcola_hash=True)
    with pytest.raises(ErroreDominio, match=f"controllo: {attesa}"):
        scambio.leggi_e_applica(n, pid, cart)
    assert istantanea(n, pid) == prima


@pytest.mark.parametrize("contenuto", ["", "{\"schema\": ", "[1,2,3]", "non e' json"])
def test_json_non_valido(coppia, contenuto):
    n, pid, cart = coppia["n"], coppia["pid"], coppia["cart"]
    prima = istantanea(n, pid)
    (cart / scambio.nome_file(pid, "tutor")).write_text(contenuto, encoding="utf-8")
    with pytest.raises(ErroreDominio, match="JSON valido"):
        scambio.leggi_e_applica(n, pid, cart)
    assert istantanea(n, pid) == prima


def test_applicazione_tutto_o_niente(coppia):
    """I8: file con hash corretto ma un record non applicabile: nessun dato parziale (transazione unica)."""
    t, n, pid, cart = coppia["t"], coppia["n"], coppia["pid"], coppia["cart"]
    divergi(t, n, pid)
    scambio.scrivi(t, pid, cart)
    prima = istantanea(n, pid)

    def guasta(doc):  # il primo gruppo e' valido e verrebbe applicato; un record di un gruppo successivo no
        doc["dati"]["percorso"]["rev"] += 5
        doc["dati"]["percorso"]["scuola"] = "NON DEVE ARRIVARE"
        doc["dati"]["stati"][-1]["stato_tutor"] = "stato-inventato"
    _riscrivi(cart / scambio.nome_file(pid, "tutor"), guasta, ricalcola_hash=True)
    with pytest.raises(ErroreDominio, match="stato non valido"):
        scambio.leggi_e_applica(n, pid, cart)
    assert istantanea(n, pid) == prima


def test_file_assente_non_e_errore(coppia):
    n, pid, cart = coppia["n"], coppia["pid"], coppia["cart"]
    r = scambio.leggi_e_applica(n, pid, cart)  # il tutor ha scritto, il neoassunto no: leggo il file del tutor
    assert r["esito"] == "applicato"
    (cart / scambio.nome_file(pid, "tutor")).unlink()
    r = scambio.leggi_e_applica(n, pid, cart)
    assert r["esito"] == "assente" and r["inseriti"] == 0


def test_cartella_assente_o_non_impostata(coppia, tmp_path):
    t, pid = coppia["t"], coppia["pid"]
    with pytest.raises(ErroreDominio, match="non esiste"):
        scambio.scrivi(t, pid, tmp_path / "inesistente")
    dominio.aggiorna_percorso(t, "tutor", pid, {"cartella_scambio": None})
    with pytest.raises(ErroreDominio, match="non è impostata"):
        scambio.scrivi(t, pid)
    with pytest.raises(ErroreDominio, match="non è impostata"):
        scambio.leggi_e_applica(t, pid)


# ---------------------------------------------------------------- C15

def test_idempotenza(coppia):
    """C15: due applicazioni dello stesso file = una."""
    t, n, pid, cart = coppia["t"], coppia["n"], coppia["pid"], coppia["cart"]
    divergi(t, n, pid)
    scambio.scrivi(t, pid, cart)
    scambio.scrivi(n, pid, cart)
    # applico il file del neoassunto al tutor
    r1 = scambio.leggi_e_applica(t, pid, cart)
    dopo1 = istantanea(t, pid)
    assert r1["inseriti"] > 0 and r1["aggiornati"] > 0
    r2 = scambio.leggi_e_applica(t, pid, cart)
    assert istantanea(t, pid) == dopo1
    assert r2["inseriti"] == 0 and r2["aggiornati"] == 0 and r2["esito"] == "applicato"
    # e anche l'applicazione del file del tutor al neoassunto
    scambio.leggi_e_applica(n, pid, cart)
    dopo_n = istantanea(n, pid)
    r4 = scambio.leggi_e_applica(n, pid, cart)
    assert istantanea(n, pid) == dopo_n and r4["inseriti"] == 0 and r4["aggiornati"] == 0


# ---------------------------------------------------------------- C16

def _esegui_sequenza(t, n, pid, cart, primo):
    if primo == "tutor":
        scambia(t, n, pid, cart)   # tutor -> neo
        scambia(n, t, pid, cart)   # neo -> tutor
        scambia(t, n, pid, cart)   # tutor -> neo (il tutor ha ricevuto: ora il neo riceve l'eco)
    else:
        scambia(n, t, pid, cart)   # neo -> tutor
        scambia(t, n, pid, cart)   # tutor -> neo
        scambia(n, t, pid, cart)


def test_convergenza(coppia):
    """C16: tutor->neo->tutor e neo->tutor->neo convergono allo stesso stato; modifiche concorrenti su entrambi i lati;
    un file vecchio riletto dopo non cambia nulla."""
    t0, n0, pid, cart, tmp = coppia["t"], coppia["n"], coppia["pid"], coppia["cart"], coppia["tmp"]
    ids = divergi(t0, n0, pid)
    # file vecchio del neoassunto (prima di una seconda modifica): servira' come file "stantio"
    scambio.scrivi(n0, pid, cart)
    stantio = (cart / scambio.nome_file(pid, "neoassunto")).read_bytes()
    dominio.cambia_stato(n0, "neoassunto", ids["cond"], "in_corso")  # seconda modifica del neo sullo stesso compito
    dominio.modifica_compito(n0, "neoassunto", ids["cN"], {"titolo": "Compito N rititolato"})
    (cart / scambio.nome_file(pid, "neoassunto")).unlink()
    (cart / scambio.nome_file(pid, "tutor")).unlink()

    esiti = []
    for primo in ("tutor", "neoassunto"):
        sotto = tmp / f"seq_{primo}"
        sotto.mkdir()
        t = clona(t0, sotto / "t.sqlite3")
        n = clona(n0, sotto / "n.sqlite3")
        c = sotto / "cartella"
        c.mkdir()
        _esegui_sequenza(t, n, pid, c, primo)
        st, sn = istantanea(t, pid), istantanea(n, pid)
        assert st == sn, f"con la sequenza che parte da {primo} le due installazioni non convergono"
        # file stantio del neoassunto riletto dal tutor: nessun effetto
        (c / scambio.nome_file(pid, "neoassunto")).write_bytes(stantio)
        scambio.leggi_e_applica(t, pid, c)
        assert istantanea(t, pid) == st, "un file vecchio ha sovrascritto dati piu' recenti"
        esiti.append(st)
        t.chiudi()
        n.chiudi()
    assert esiti[0] == esiti[1], "le due sequenze di scambio danno stati finali diversi"

    # lo stato finale contiene davvero tutte le modifiche concorrenti (non e' una convergenza banale)
    fin = esiti[0]
    cond = fin["compiti"][ids["cond"]]
    assert cond["titolo"] == "Titolo ritoccato dal tutor" and cond["note"] == "n2"
    assert cond["stato_tutor"] == "in_corso" and cond["stato_neoassunto"] == "in_corso"
    assert cond["rev_stato_tutor"] == 1 and cond["rev_stato_neoassunto"] == 2
    assert fin["compiti"][ids["solo_t"]]["stato_tutor"] == "in_corso"
    assert fin["compiti"][ids["solo_n"]]["stato_neoassunto"] == "in_corso"
    assert fin["compiti"][ids["cT"]]["titolo"] == "Compito nuovo T"
    assert fin["compiti"][ids["cN"]]["titolo"] == "Compito N rititolato"
    assert fin["percorso"]["scuola"] == "Scuola Y"
    assert {a["categoria"] for a in fin["attivita"].values()} == {"peer_to_peer", "online", "incontri"}
    assert len(fin["giorni"]) == 1 and len(fin["punti"]) == 2


def test_stato_dell_altro_arriva_e_il_proprio_resta(coppia):
    """Il neoassunto vede lo stato del tutor sul compito condiviso e il tutor non perde il proprio."""
    t, n, pid, cart = coppia["t"], coppia["n"], coppia["pid"], coppia["cart"]
    cid = _compiti_modello(t, pid, "entrambi")[0]["id"]
    dominio.cambia_stato(t, "tutor", cid, "fatto")
    dominio.cambia_stato(n, "neoassunto", cid, "in_corso")
    scambia(t, n, pid, cart)
    scambia(n, t, pid, cart)
    for a in (t, n):
        c = dominio.leggi_compito(a, cid)
        assert (c["stato_tutor"], c["stato_neoassunto"]) == ("fatto", "in_corso")


def test_eliminazioni_propagate(coppia):
    t, n, pid, cart = coppia["t"], coppia["n"], coppia["pid"], coppia["cart"]
    cid = _compiti_modello(t, pid, "tutor")[0]["id"]
    dominio.modifica_compito(t, "tutor", cid, {"eliminato": True})
    att = dominio.aggiungi_attivita(n, "neoassunto", pid, "online", "2026-10-01", 2)
    scambia(n, t, pid, cart)
    dominio.elimina_attivita(n, "neoassunto", att["id"])
    scambia(n, t, pid, cart)
    scambia(t, n, pid, cart)
    assert dominio.leggi_compito(n, cid)["eliminato"] == 1
    assert t.riga("SELECT eliminata FROM attivita_oraria WHERE id = ?", (att["id"],))["eliminata"] == 1


# ---------------------------------------------------------------- C17

def test_dati_propri_protetti(coppia):
    """C17: un file (anche con hash valido) che contiene dati del ruolo locale non li sovrascrive mai."""
    t, n, pid, cart = coppia["t"], coppia["n"], coppia["pid"], coppia["cart"]
    ids = divergi(t, n, pid)
    att_t = t.riga("SELECT id FROM attivita_oraria WHERE percorso_id = ?", (pid,))["id"]
    punto_t = t.riga("SELECT id FROM punto_aperto WHERE percorso_id = ?", (pid,))["id"]
    prima = istantanea(t, pid)
    stato_t = {c["id"]: (c["stato_tutor"], c["rev_stato_tutor"]) for c in t.righe("SELECT * FROM compito")}

    # file "del neoassunto" confezionato a mano, con hash corretto, che pretende di riscrivere cose del tutor
    doc = scambio.esporta(n, pid)
    d = doc["dati"]
    cond = [c for c in t.righe("SELECT * FROM compito WHERE id = ?", (ids["cond"],))][0]
    falso = {k: cond[k] for k in scambio.CAMPI_COMPITO}
    falso.update({"id": ids["cond"], "titolo": "SOVRASCRITTO", "rev_definizione": 999})  # creato_da resta 'tutor'
    d["compiti_definiti"].append(falso)
    d["compiti_definiti"].append({**falso, "creato_da": "neoassunto"})  # stesso id, autore dichiarato falso
    d["stati"] = [{"id": ids["cond"], "stato_neoassunto": "da_fare", "rev_stato_neoassunto": 0,
                   "rifdef_stato_neoassunto": 0,
                   "stato_tutor": "non_applicabile", "rev_stato_tutor": 999}]
    d["attivita"].append({"id": att_t, "categoria": "peer_to_peer", "data": "2026-01-01", "ore": 9.0,
                          "descrizione": "SOVRASCRITTA", "registrata_da": "tutor", "rev": 999, "eliminata": 1})
    d["punti_aperti"].append({"id": punto_t, "domanda": "SOVRASCRITTO", "cosa_dicono_documenti": "",
                              "a_chi_chiedere": "", "risposta": "", "stato": "chiuso", "creato_da": "tutor",
                              "rev": 999})
    d["percorso"] = {"id": pid, "creato_da": "neoassunto", "rev": 999, "scuola": "SOVRASCRITTA",
                     "anno_scolastico": "2026/27", "tipo_posto": "sostegno", "classe_concorso": "",
                     "data_presa_servizio": None, "percentuale_orario": 50, "nome_tutor": "X",
                     "nome_neoassunto": "Y"}
    doc["sha256"] = scambio.hash_dati(d)
    (cart / scambio.nome_file(pid, "neoassunto")).write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")

    r = scambio.leggi_e_applica(t, pid, cart)
    dopo = istantanea(t, pid)
    assert "SOVRASCRITT" not in json.dumps(dopo)
    # a parte i dati legittimi del neoassunto (suoi), nulla del tutor e' cambiato
    assert dopo["percorso"] == prima["percorso"]
    assert dopo["compiti"][ids["cond"]]["titolo"] == prima["compiti"][ids["cond"]]["titolo"]
    assert dopo["compiti"][ids["cond"]]["rev_definizione"] == prima["compiti"][ids["cond"]]["rev_definizione"]
    for cid, (s, rv) in stato_t.items():
        assert (dopo["compiti"][cid]["stato_tutor"], dopo["compiti"][cid]["rev_stato_tutor"]) == (s, rv)
    assert dopo["attivita"][att_t] == prima["attivita"][att_t]
    assert dopo["punti"][punto_t] == prima["punti"][punto_t]
    assert r["avvisi"], "il tentativo di sovrascrivere dati propri deve essere segnalato come avviso"


# ---------------------------------------------------------------- C18

def test_scrittura_atomica(coppia, monkeypatch):
    """C18: il nome finale non contiene mai un file parziale: i byte sono scritti su un nome temporaneo diverso
    e il nome finale compare solo con os.replace."""
    t, pid, cart = coppia["t"], coppia["pid"], coppia["cart"]
    finale = cart / scambio.nome_file(pid, "tutor")
    vecchio = finale.read_bytes()  # il file della fixture esiste gia': verra' sostituito
    visto = []
    replace_vero = os.replace

    def spia(src, dst):
        src, dst = Path(src), Path(dst)
        visto.append({"src": src, "dst": dst, "dst_prima": dst.read_bytes() if dst.exists() else None,
                      "src_contenuto": src.read_bytes() if src.exists() else None})
        replace_vero(src, dst)

    monkeypatch.setattr(scambio.os, "replace", spia)
    scambio.scrivi(t, pid, cart)
    assert len(visto) == 1, "il file finale deve comparire con una sola os.replace"
    v = visto[0]
    assert v["src"] != v["dst"] and v["src"].parent == v["dst"].parent and v["dst"] == finale
    assert v["dst_prima"] == vecchio, "prima della replace il nome finale deve avere ancora il contenuto vecchio"
    doc = json.loads(v["src_contenuto"].decode("utf-8"))  # il temporaneo era gia' completo e valido
    assert doc["sha256"] == scambio.hash_dati(doc["dati"])
    assert not v["src"].exists(), "il file temporaneo non deve restare"
    assert sorted(p.name for p in cart.iterdir()) == [finale.name]


def test_scrittura_atomica_primo_file(coppia, monkeypatch):
    """Anche alla prima scrittura il nome finale non esiste finche' il contenuto non e' completo."""
    n, pid, cart = coppia["n"], coppia["pid"], coppia["cart"]
    finale = cart / scambio.nome_file(pid, "neoassunto")
    assert not finale.exists()
    prima_della_replace = []
    replace_vero = os.replace

    def spia(src, dst):
        prima_della_replace.append(Path(dst).exists())
        replace_vero(src, dst)

    monkeypatch.setattr(scambio.os, "replace", spia)
    scambio.scrivi(n, pid, cart)
    assert prima_della_replace == [False] and finale.exists()


def test_replace_riprova_e_poi_riesce(coppia, monkeypatch):
    t, pid, cart = coppia["t"], coppia["pid"], coppia["cart"]
    chiamate = []
    replace_vero = os.replace

    def instabile(src, dst):
        chiamate.append(1)
        if len(chiamate) < 3:
            raise PermissionError("file aperto dal sincronizzatore")
        replace_vero(src, dst)

    monkeypatch.setattr(scambio.os, "replace", instabile)
    monkeypatch.setattr(scambio.time, "sleep", lambda s: None)
    scambio.scrivi(t, pid, cart)
    assert len(chiamate) == 3
    assert sorted(p.name for p in cart.iterdir()) == [scambio.nome_file(pid, "tutor")]


def test_replace_fallisce_sempre_errore_leggibile(coppia, monkeypatch):
    t, pid, cart = coppia["t"], coppia["pid"], coppia["cart"]
    finale = cart / scambio.nome_file(pid, "tutor")
    vecchio = finale.read_bytes()
    chiamate = []

    def sempre(src, dst):
        chiamate.append(1)
        raise PermissionError("bloccato")

    monkeypatch.setattr(scambio.os, "replace", sempre)
    monkeypatch.setattr(scambio.time, "sleep", lambda s: None)
    with pytest.raises(ErroreDominio, match="usato da un altro programma"):
        scambio.scrivi(t, pid, cart)
    assert len(chiamate) == 5
    assert finale.read_bytes() == vecchio, "il file precedente deve restare intatto"
    assert sorted(p.name for p in cart.iterdir()) == [finale.name], "nessun temporaneo residuo"


# ---------------------------------------------------------------- sincronizza

def test_sincronizza_default_cartella_del_percorso(coppia):
    t, n, pid, cart = coppia["t"], coppia["n"], coppia["pid"], coppia["cart"]
    cid = _compiti_modello(t, pid, "entrambi")[0]["id"]
    dominio.cambia_stato(n, "neoassunto", cid, "fatto")
    r = scambio.sincronizza(n, pid)  # cartella presa dal percorso (impostata da importa_percorso)
    assert r["esito"] == "applicato" and Path(r["file_scritto"]) == cart / scambio.nome_file(pid, "neoassunto")
    r = scambio.sincronizza(t, pid)
    assert dominio.leggi_compito(t, cid)["stato_neoassunto"] == "fatto"
    assert dominio.leggi_compito(t, cid)["stato_tutor"] == "da_fare"


def test_record_nuovo_attribuito_al_ruolo_locale_ignorato(coppia):
    """C17 (aggiunto dal PM al consolidamento): un file dell'altro ruolo non può INSERIRE record nuovi
    attribuiti al ruolo locale. Il test precedente sorvegliava solo record già presenti."""
    t, n, pid, cart = coppia["t"], coppia["n"], coppia["pid"], coppia["cart"]
    doc = scambio.esporta(n, pid)
    d = doc["dati"]
    falso = "0f0f0f0f-0000-4000-8000-000000000001"  # G5-02: un id valido, così il test sorveglia l'autore
    d["punti_aperti"].append({"id": falso, "domanda": "INSERITO DAL FALSO", "cosa_dicono_documenti": "",
                              "a_chi_chiedere": "", "risposta": "", "stato": "aperto", "creato_da": "tutor",
                              "rev": 1})
    doc["sha256"] = scambio.hash_dati(d)
    (cart / scambio.nome_file(pid, "neoassunto")).write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
    r = scambio.leggi_e_applica(t, pid, cart)
    assert t.riga("SELECT 1 FROM punto_aperto WHERE id = ?", (falso,)) is None
    assert any(falso in av for av in r["avvisi"])


def test_stato_da_ruolo_non_autorizzato_ignorato(coppia):
    """R07 (audit giro 1): un file del neoassunto non può cambiare lo stato di un compito del tutor,
    nemmeno nel campo stato_neoassunto (che per quel compito non ha significato)."""
    t, n, pid, cart = coppia["t"], coppia["n"], coppia["pid"], coppia["cart"]
    scambio.sincronizza(t, pid)
    scambio.sincronizza(n, pid)
    cid = t.riga("SELECT id FROM compito WHERE percorso_id = ? AND proprietario = 'tutor' LIMIT 1", (pid,))["id"]
    doc = scambio.esporta(n, pid)
    doc["dati"]["stati"] = [{"id": cid, "stato_neoassunto": "fatto", "rev_stato_neoassunto": 50,
                             "rifdef_stato_neoassunto": 1}]
    doc["sha256"] = scambio.hash_dati(doc["dati"])
    (cart / scambio.nome_file(pid, "neoassunto")).write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
    r = scambio.leggi_e_applica(t, pid, cart)
    riga = t.riga("SELECT stato_neoassunto, rev_stato_neoassunto FROM compito WHERE id = ?", (cid,))
    assert (riga["stato_neoassunto"], riga["rev_stato_neoassunto"]) == ("da_fare", 0)
    assert any(cid in av and "spettava al tutor" in av for av in r["avvisi"])


def test_g2_01_giorni_fuori_anno_dal_collega_ignorati(coppia):
    """G2-01 (audit giro 2): la regola del mese nell'anno vale anche per i giorni che arrivano dal neoassunto."""
    t, n, pid, cart = coppia["t"], coppia["n"], coppia["pid"], coppia["cart"]
    scambio.sincronizza(t, pid)
    scambio.sincronizza(n, pid)
    doc = scambio.esporta(n, pid)
    gx = "0f0f0f0f-0000-4000-8000-000000000002"  # G5-02: un id valido, così il test sorveglia il mese
    doc["dati"]["giorni"] = [{"id": gx, "mese": "2019-05", "giorni_servizio": 20, "giorni_didattici": 10, "rev": 1}]
    doc["sha256"] = scambio.hash_dati(doc["dati"])
    (cart / scambio.nome_file(pid, "neoassunto")).write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
    r = scambio.leggi_e_applica(t, pid, cart)
    assert t.riga("SELECT 1 FROM giorni_servizio WHERE id = ?", (gx,)) is None
    assert any("2019-05" in av and "non appartiene" in av for av in r["avvisi"])


# ---------------------------------------------------------------- regressioni audit giro 3

def _riscrivi_g3(cart, pid, ruolo, guasta):
    """Modifica i dati di un file di scambio e ricalcola l'impronta (come farebbe un file ben formato ma con
    valori che il programma non scriverebbe mai)."""
    f = cart / scambio.nome_file(pid, ruolo)
    doc = json.loads(f.read_text(encoding="utf-8"))
    guasta(doc)
    doc["sha256"] = scambio.hash_dati(doc["dati"])
    f.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")


def test_g3_03_valori_impossibili_dallo_scambio_rifiutati(coppia):
    """G3-03: 31 giorni a febbraio, giorni frazionari, percentuale 50,7, ore booleane: file rifiutato per intero."""
    t, n, pid, cart = coppia["t"], coppia["n"], coppia["pid"], coppia["cart"]
    dominio.imposta_giorni_mese(n, "neoassunto", pid, "2027-02", 20, 10)
    dominio.aggiungi_attivita(n, "neoassunto", pid, "online", "2026-10-10", 2)
    scambio.scrivi(n, pid)
    casi = {
        "febbraio 31": lambda d: d["dati"]["giorni"][0].update(giorni_servizio=31),
        "frazionari": lambda d: d["dati"]["giorni"][0].update(giorni_didattici=9.5),
        "ore booleane": lambda d: d["dati"]["attivita"][0].update(ore=True),
        "ore infinite": lambda d: d["dati"]["attivita"][0].update(ore=1e309),
        "rev frazionaria": lambda d: d["dati"]["giorni"][0].update(rev=1.5),
    }
    originale = (cart / scambio.nome_file(pid, "neoassunto")).read_text(encoding="utf-8")
    for nome, guasta in casi.items():
        (cart / scambio.nome_file(pid, "neoassunto")).write_text(originale, encoding="utf-8")
        _riscrivi_g3(cart, pid, "neoassunto", guasta)
        with pytest.raises(ErroreDominio) as e:
            scambio.leggi_e_applica(t, pid, cart)
        # audit giro 5: il rifiuto deve venire dal controllo dello scambio, non solo dalla barriera finale (D-037)
        assert "annullata" not in e.value.messaggio, (nome, e.value.messaggio)
        assert t.riga("SELECT 1 FROM giorni_servizio WHERE percorso_id = ?", (pid,)) is None, nome
    # percentuale frazionaria dal creatore del percorso
    dominio.aggiorna_percorso(t, "tutor", pid, {"scuola": "Scuola Y"})
    scambio.scrivi(t, pid)
    _riscrivi_g3(cart, pid, "tutor", lambda d: d["dati"]["percorso"].update(percentuale_orario=50.7))
    with pytest.raises(ErroreDominio, match="intero"):
        scambio.leggi_e_applica(n, pid, cart)
    assert dominio.leggi_percorso(n, pid)["percentuale_orario"] == 100


def test_g3_05_identificativo_non_uuid_rifiutato(coppia, tmp_path):
    """G3-05: un id con componenti di cartella non entra (lettura, importazione, nome del file, creazione)."""
    t, cart, pid = coppia["t"], coppia["cart"], coppia["pid"]
    with pytest.raises(ErroreDominio):
        scambio.nome_file("../fuori", "tutor")
    with pytest.raises(ErroreDominio, match="fuori dalla cartella"):   # seconda difesa, indipendente dall'id
        scambio._dentro(cart, "../fuori__tutor.tpx.json")
    with pytest.raises(ErroreDominio):
        dominio.crea_percorso(t, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune"},
                              id_percorso="../fuori")
    sorgente = cart / scambio.nome_file(pid, "tutor")
    doc = json.loads(sorgente.read_text(encoding="utf-8"))
    doc["percorso_id"] = "../fuori"  # l'impronta copre solo i dati: resta valida
    altra = tmp_path / "altra"
    altra.mkdir()
    (altra / "x__tutor.tpx.json").write_text(json.dumps(doc), encoding="utf-8")
    neo = Archivio(tmp_path / "neo2.sqlite3")
    dominio.imposta_profilo(neo, "neoassunto", "N")
    with pytest.raises(ErroreDominio, match="identificativo del percorso"):
        scambio.importa_percorso(neo, altra, "x__tutor.tpx.json")
    assert neo.righe("SELECT * FROM percorso") == []
    assert not (tmp_path / "fuori__neoassunto.tpx.json").exists()
    neo.chiudi()


def test_g3_02_cambio_anno_dallo_scambio_rispetta_le_regole(tmp_path):
    """G3-02 e D-030: il cambio d'anno ricevuto dal collega rispetta il limite dei tre neoassunti e i mesi già
    registrati; resta in sospeso con un avviso e si applica quando il conflitto è risolto."""
    cart = tmp_path / "c"
    cart.mkdir()
    t = Archivio(tmp_path / "t.sqlite3")
    n = Archivio(tmp_path / "n.sqlite3")
    dominio.imposta_profilo(t, "tutor", "T")
    dominio.imposta_profilo(n, "neoassunto", "N")
    # percorso creato dal neoassunto (2025/26), importato dal tutor che per il 2026/27 ne segue già tre
    p = dominio.crea_percorso(n, "neoassunto", {"anno_scolastico": "2025/26", "tipo_posto": "comune",
                                                "cartella_scambio": str(cart)})
    pid = p["id"]
    scambio.scrivi(n, pid)
    scambio.importa_percorso(t, cart, scambio.nome_file(pid, "neoassunto"))
    for _ in range(3):
        dominio.crea_percorso(t, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune"})
    dominio.aggiorna_percorso(n, "neoassunto", pid, {"anno_scolastico": "2026/27"})
    scambio.scrivi(n, pid)
    r = scambio.leggi_e_applica(t, pid, cart)
    assert dominio.leggi_percorso(t, pid)["anno_scolastico"] == "2025/26"
    assert any("segui già 3" in av for av in r["avvisi"])
    assert dominio.valida_integrita(t) == []
    # con la motivazione locale della deroga il cambio si applica alla lettura successiva
    t.esegui("UPDATE percorso SET motivazione_deroga = 'unico docente A020' WHERE id = ?", (pid,))
    scambio.leggi_e_applica(t, pid, cart)
    assert dominio.leggi_percorso(t, pid)["anno_scolastico"] == "2026/27"
    assert dominio.valida_integrita(t) == []
    t.chiudi()
    n.chiudi()


def test_g3_01_mese_eliminato_si_propaga_e_sblocca_il_cambio(coppia):
    """D-030: il neoassunto elimina un mese, il tutor lo riceve e può cambiare l'anno; il neoassunto riceve il
    cambio, che prima resta in sospeso finché non elimina i suoi mesi estranei."""
    t, n, pid, cart = coppia["t"], coppia["n"], coppia["pid"], coppia["cart"]
    dominio.imposta_giorni_mese(n, "neoassunto", pid, "2026-09", 20, 15)
    scambio.sincronizza(n, pid)
    scambio.sincronizza(t, pid)
    with pytest.raises(ErroreDominio, match="2026-09"):
        dominio.aggiorna_percorso(t, "tutor", pid, {"anno_scolastico": "2027/28"})
    dominio.elimina_giorni_mese(n, "neoassunto", pid, "2026-09")
    scambio.sincronizza(n, pid)
    scambio.sincronizza(t, pid)
    assert dominio.riepilogo_giorni(t, pid)["servizio"] == 0
    dominio.aggiorna_percorso(t, "tutor", pid, {"anno_scolastico": "2027/28"})
    scambio.sincronizza(t, pid)
    scambio.sincronizza(n, pid)
    assert dominio.leggi_percorso(n, pid)["anno_scolastico"] == "2027/28"
    assert dominio.valida_integrita(t) == [] and dominio.valida_integrita(n) == []


def test_g3_composizione_ogni_stato_raggiungibile_si_ripristina(coppia, tmp_path):
    """Test strutturale richiesto dal giro 3: dopo ogni passo di una sequenza di operazioni ammesse su entrambe
    le installazioni, l'archivio è valido e il suo backup si ripristina identico."""
    from tutorprova import esporta
    t, n, pid = coppia["t"], coppia["n"], coppia["pid"]
    contatore = iter(range(1000))

    def verifica():
        for a in (t, n):
            assert dominio.valida_integrita(a) == []
            copia = Archivio(tmp_path / f"r{next(contatore)}.sqlite3")
            esporta.ripristina_json(copia, esporta.backup_json(a))
            assert esporta.confronto_canonico(copia) == esporta.confronto_canonico(a)
            copia.chiudi()

    def sync():
        scambio.sincronizza(t, pid)
        scambio.sincronizza(n, pid)
        scambio.sincronizza(t, pid)

    passi = [
        lambda: dominio.imposta_giorni_mese(n, "neoassunto", pid, "2026-09", 20, 15),
        lambda: dominio.aggiungi_attivita(n, "neoassunto", pid, "online", "2026-10-01", 3.5),
        lambda: dominio.aggiungi_attivita(t, "tutor", pid, "peer_to_peer", "2026-10-02", 2),
        lambda: dominio.cambia_stato(t, "tutor", _compiti_modello(t, pid, "tutor")[0]["id"], "fatto"),
        lambda: dominio.cambia_stato(n, "neoassunto", _compiti_modello(n, pid, "entrambi")[0]["id"], "in_corso"),
        lambda: dominio.modifica_compito(t, "tutor", _compiti_modello(t, pid, "entrambi")[0]["id"],
                                         {"proprietario": "tutor"}),
        lambda: dominio.aggiorna_percorso(t, "tutor", pid, {"percentuale_orario": 50, "data_presa_servizio": "2026-10-01"}),
        lambda: dominio.crea_punto(n, "neoassunto", pid, {"domanda": "chi osserva chi?"}),
        lambda: dominio.elimina_giorni_mese(n, "neoassunto", pid, "2026-09"),
        lambda: dominio.aggiorna_percorso(t, "tutor", pid, {"anno_scolastico": "2027/28"}),
        lambda: dominio.imposta_giorni_mese(n, "neoassunto", pid, "2027-10", 21, 18),
    ]
    verifica()
    for passo in passi:
        passo()
        verifica()
        sync()
        verifica()
