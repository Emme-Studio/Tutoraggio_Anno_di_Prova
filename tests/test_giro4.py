"""Regressioni dell'audit giro 4: atomicità delle operazioni (concorrenza deterministica), scadenze derivate nello
scambio, istantanea del backup, entità persistenti, confine della cartella, convergenza con cambio di proprietario,
soglie orarie e sequenze multiple riproducibili (test di composizione esteso).

Le interferenze concorrenti si rendono deterministiche fermando il thread A in un punto preciso (subito dopo il
controllo della precondizione) e verificando che il thread B resti in attesa finché A non ha finito."""

import json
import os
import random
import sqlite3
import threading
from pathlib import Path

import pytest

from tutorprova import config, documenti, dominio, esporta, scambio
from tutorprova import modello_nazionale as mn
from tutorprova.ai import proposte
from tutorprova.db import Archivio
from tutorprova.dominio import ErroreDominio

ATTESA = 5  # secondi: oltre questo tempo un thread fermo è un difetto del test, non un'attesa


# ---------------------------------------------------------------- strumenti

class Interferenza:
    """Ferma il thread di nome "A" nel punto agganciato; il test controlla che "B" non possa procedere."""

    def __init__(self):
        self.in_pausa = threading.Event()
        self.riprendi = threading.Event()
        self.esiti = {}

    def pausa_se_a(self):
        if threading.current_thread().name == "A":
            self.in_pausa.set()
            assert self.riprendi.wait(ATTESA)

    def esegui(self, nome, funzione):
        def corpo():
            try:
                self.esiti[nome] = ("ok", funzione())
            except Exception as e:  # noqa: BLE001 - l'esito si controlla nel test
                self.esiti[nome] = ("errore", e)
        th = threading.Thread(target=corpo, name=nome, daemon=True)
        th.start()
        return th

    def sequenza(self, prima, seconda):
        """A parte e si ferma; B parte e deve restare in attesa; poi A riprende e finiscono entrambi."""
        ta = self.esegui("A", prima)
        assert self.in_pausa.wait(ATTESA), "il thread A non ha raggiunto il punto di interferenza"
        tb = self.esegui("B", seconda)
        tb.join(0.5)
        bloccato = tb.is_alive()
        self.riprendi.set()
        ta.join(ATTESA)
        tb.join(ATTESA)
        assert not ta.is_alive() and not tb.is_alive()
        return bloccato


def _neo(tmp_path, nome="n.sqlite3"):
    a = Archivio(tmp_path / nome)
    dominio.imposta_profilo(a, "neoassunto", "N")
    p = dominio.crea_percorso(a, "neoassunto", {"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                                "data_presa_servizio": "2026-09-01"})
    return a, p["id"]


@pytest.fixture
def coppia(tmp_path):
    cart = tmp_path / "condivisa"
    cart.mkdir()
    t = Archivio(tmp_path / "tutor.sqlite3")
    n = Archivio(tmp_path / "neo.sqlite3")
    dominio.imposta_profilo(t, "tutor", "T")
    dominio.imposta_profilo(n, "neoassunto", "N")
    p = dominio.crea_percorso(t, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                           "data_presa_servizio": "2026-09-01", "cartella_scambio": str(cart)})
    scambio.scrivi(t, p["id"])
    scambio.importa_percorso(n, cart, scambio.nome_file(p["id"], "tutor"))
    yield t, n, p["id"], cart
    t.chiudi()
    n.chiudi()


def _scambiati(a, pid):
    """Tutti i dati scambiati e le loro revisioni (anche l'origine degli stati e la storia dei proprietari)."""
    p = a.riga("SELECT * FROM percorso WHERE id = ?", (pid,))
    out = {"percorso": {k: p[k] for k in (*dominio.CAMPI_PERCORSO_CONDIVISI, "creato_da", "rev")}}
    out["compiti"] = {c["id"]: {k: c[k] for k in (*scambio.CAMPI_COMPITO, "stato_tutor", "stato_neoassunto",
                                                  "rev_stato_tutor", "rev_stato_neoassunto", "rifdef_stato_tutor",
                                                  "rifdef_stato_neoassunto")}
                      for c in a.righe("SELECT * FROM compito WHERE percorso_id = ?", (pid,))}
    out["storia"] = sorted(tuple(r.values()) for r in a.righe(
        "SELECT s.compito_id, s.rev_definizione, s.proprietario FROM storia_proprietario s JOIN compito c "
        "ON c.id = s.compito_id WHERE c.percorso_id = ?", (pid,)))
    out["attivita"] = {r["id"]: {k: r[k] for k in scambio.CAMPI_ATTIVITA}
                       for r in a.righe("SELECT * FROM attivita_oraria WHERE percorso_id = ?", (pid,))}
    out["giorni"] = {r["id"]: {k: r[k] for k in (*scambio.CAMPI_GIORNI, "eliminato")}
                     for r in a.righe("SELECT * FROM giorni_servizio WHERE percorso_id = ?", (pid,))}
    out["punti"] = {r["id"]: {k: r[k] for k in scambio.CAMPI_PUNTO}
                    for r in a.righe("SELECT * FROM punto_aperto WHERE percorso_id = ?", (pid,))}
    return json.loads(json.dumps(out, sort_keys=True))


def _ripristinabile(a, cartella, etichetta):
    assert dominio.valida_integrita(a) == [], etichetta
    copia = Archivio(cartella / f"r_{etichetta}_{os.urandom(4).hex()}.sqlite3")
    esporta.ripristina_json(copia, esporta.backup_json(a))
    assert esporta.confronto_canonico(copia) == esporta.confronto_canonico(a), etichetta
    copia.chiudi()


def _clona(a, destinazione):
    dest = sqlite3.connect(str(destinazione))
    with a._lock:
        a._con.backup(dest)
    dest.close()
    return Archivio(destinazione)


# ---------------------------------------------------------------- G4-01, G4-02, G4-04: atomicità

def test_g4_01_giorni_e_cambio_anno_concorrenti(tmp_path, monkeypatch):
    a, pid = _neo(tmp_path)
    i = Interferenza()
    originale = dominio.mese_nell_anno

    def mese_lento(mese, anno):
        esito = originale(mese, anno)
        i.pausa_se_a()  # A si ferma subito dopo aver controllato che il mese appartiene all'anno
        return esito

    monkeypatch.setattr(dominio, "mese_nell_anno", mese_lento)
    bloccato = i.sequenza(lambda: dominio.imposta_giorni_mese(a, "neoassunto", pid, "2026-09", 20, 10),
                          lambda: dominio.aggiorna_percorso(a, "neoassunto", pid, {"anno_scolastico": "2027/28"}))
    assert bloccato, "il cambio d'anno è passato mentre la registrazione era fra controllo e scrittura"
    assert i.esiti["A"][0] == "ok" and i.esiti["B"][0] == "errore"
    assert "correggerli o eliminarli" in i.esiti["B"][1].messaggio
    monkeypatch.setattr(dominio, "mese_nell_anno", originale)
    _ripristinabile(a, tmp_path, "g4_01")
    a.chiudi()


def test_g4_02_eliminazioni_concorrenti_dell_ultimo_obbligatorio(cartella_dati, tmp_path, monkeypatch):
    a = Archivio(tmp_path / "t.sqlite3")
    dominio.imposta_profilo(a, "tutor", "T")
    pid = dominio.crea_percorso(a, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune"})["id"]
    f = tmp_path / "ptof.txt"
    f.write_text("ptof", encoding="utf-8")
    d1 = documenti.carica_documento(a, "tutor", pid, "ptof", f)
    d2 = documenti.carica_documento(a, "tutor", pid, "ptof", f)
    for t, info in mn.TIPI_DOCUMENTO.items():
        if info["obbligatorio"] and t != "ptof":
            dominio.imposta_checklist(a, pid, t, "non_disponibile", "da richiedere")
    dominio.completa_avvio(a, pid)
    i = Interferenza()
    sposta = documenti.shutil.move

    def sposta_lento(*args, **kw):
        i.pausa_se_a()  # A ha già verificato che esiste un altro file del PTOF
        return sposta(*args, **kw)

    monkeypatch.setattr(documenti.shutil, "move", sposta_lento)
    bloccato = i.sequenza(lambda: documenti.elimina_documento(a, "tutor", d1["id"]),
                          lambda: documenti.elimina_documento(a, "tutor", d2["id"]))
    assert bloccato
    assert i.esiti["A"][0] == "ok" and i.esiti["B"][0] == "errore"
    assert "carica prima il nuovo file" in i.esiti["B"][1].messaggio
    assert len(documenti.elenco_documenti(a, pid)) == 1
    monkeypatch.setattr(documenti.shutil, "move", sposta)
    _ripristinabile(a, tmp_path, "g4_02")
    a.chiudi()


def test_g4_04_backup_come_istantanea(cartella_dati, tmp_path, monkeypatch):
    a = Archivio(tmp_path / "t.sqlite3")
    dominio.imposta_profilo(a, "tutor", "T")
    pid = dominio.crea_percorso(a, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune"})["id"]
    f = tmp_path / "decreto.txt"
    f.write_text("testo del decreto", encoding="utf-8")
    i = Interferenza()
    leggi = esporta._righe_tabella

    def leggi_lento(arch, tabella):
        righe = leggi(arch, tabella)
        if tabella == "documento":
            i.pausa_se_a()  # A ha letto i documenti, non ancora il testo estratto
        return righe

    monkeypatch.setattr(esporta, "_righe_tabella", leggi_lento)
    bloccato = i.sequenza(lambda: esporta.backup_json(a),
                          lambda: documenti.carica_documento(a, "tutor", pid, "decreto_nomina", f))
    assert bloccato, "un caricamento si è inserito nel mezzo del backup"
    assert i.esiti["A"][0] == "ok" and i.esiti["B"][0] == "ok"
    backup = i.esiti["A"][1]
    assert backup["tabelle"]["documento"] == [] and backup["tabelle"]["testo_pagina"] == []
    monkeypatch.setattr(esporta, "_righe_tabella", leggi)
    vuoto = Archivio(tmp_path / "v.sqlite3")
    esporta.ripristina_json(vuoto, backup)  # nessun figlio senza padre
    vuoto.chiudi()
    a.chiudi()


# ---------------------------------------------------------------- G4-03: scadenze derivate e cambio d'anno in sospeso

def test_g4_03_scadenza_di_norma_resta_con_l_anno_in_sospeso(coppia, tmp_path):
    t, n, pid, cart = coppia
    dominio.imposta_giorni_mese(n, "neoassunto", pid, "2026-09", 20, 10)   # non ancora condiviso
    dominio.aggiorna_percorso(t, "tutor", pid, {"anno_scolastico": "2027/28"})
    scambio.scrivi(t, pid)
    r = scambio.leggi_e_applica(n, pid, cart)
    n24 = n.riga("SELECT scadenza FROM compito WHERE percorso_id = ? AND codice_modello = 'N24'", (pid,))
    assert dominio.leggi_percorso(n, pid)["anno_scolastico"] == "2026/27"
    assert n24["scadenza"] == "2027-08-31"          # non quella del 2027/28
    assert r["esito"] == "parziale" and r["sospesi"] >= 2
    _ripristinabile(n, tmp_path, "g4_03_sospeso")
    dominio.elimina_giorni_mese(n, "neoassunto", pid, "2026-09")
    r = scambio.leggi_e_applica(n, pid, cart)       # stesso file del tutor: ora si applica tutto
    assert r["esito"] == "applicato"
    assert dominio.leggi_percorso(n, pid)["anno_scolastico"] == "2027/28"
    assert n.riga("SELECT scadenza FROM compito WHERE percorso_id = ? AND codice_modello = 'N24'",
                  (pid,))["scadenza"] == "2028-08-31"
    _ripristinabile(n, tmp_path, "g4_03_applicato")
    # la stessa regola vale per la modifica a mano: una scadenza «di norma» non si sposta restando «di norma»
    n24t = t.riga("SELECT id FROM compito WHERE percorso_id = ? AND codice_modello = 'N24'", (pid,))["id"]
    with pytest.raises(ErroreDominio, match="la calcola il programma"):
        dominio.modifica_compito(t, "tutor", n24t, {"scadenza": "2028-07-31", "natura_scadenza": "norma"})


# ---------------------------------------------------------------- G4-05, G4-06: entità persistenti e confine

def test_g4_05_ripristino_verifica_tutte_le_entita(cartella_dati, archivio, percorso_tutor, tmp_path):
    a, pid = archivio, percorso_tutor["id"]
    p = proposte.crea(a, pid, "pianificatore", "punto_aperto", {"domanda": "Chi firma?"}, None)
    b = esporta.backup_json(a)

    def stato_non_autorizzato(d):  # stato del neoassunto su un compito che è sempre stato solo del tutor
        c = next(x for x in d["tabelle"]["compito"] if x["proprietario"] == "tutor")
        c.update(stato_neoassunto="fatto", rev_stato_neoassunto=2, rifdef_stato_neoassunto=1)

    casi = {
        "proposta non JSON": lambda d: d["tabelle"]["proposta_ai"][0].update(contenuto="non JSON"),
        "proposta lista": lambda d: d["tabelle"]["proposta_ai"][0].update(contenuto="[1, 2]"),
        "installazione non uuid": lambda d: d["tabelle"]["profilo"][0].update(id_installazione="non-uuid"),
        "decisa senza data": lambda d: d["tabelle"]["proposta_ai"][0].update(stato="approvata"),
        "storia senza origine": lambda d: d["tabelle"]["storia_proprietario"].clear(),
        "stato senza origine valida": stato_non_autorizzato,
    }
    for nome, guasta in casi.items():
        d = json.loads(json.dumps(b))
        guasta(d)
        vuoto = Archivio(tmp_path / f"v_{len(nome)}_{nome[:5].replace(' ', '_')}.sqlite3")
        with pytest.raises(ErroreDominio):
            esporta.ripristina_json(vuoto, d)
        assert vuoto.righe("SELECT * FROM percorso") == [], nome
        vuoto.chiudi()
    assert p["id"]


def test_g4_06_importazione_dentro_la_cartella_e_uuid_esatto(coppia, tmp_path):
    t, n, pid, cart = coppia
    with pytest.raises(ErroreDominio):
        dominio.valida_uuid4(pid + "\n")
    fuori = tmp_path / "fuori"
    fuori.mkdir()
    sorgente = cart / scambio.nome_file(pid, "tutor")
    (fuori / sorgente.name).write_bytes(sorgente.read_bytes())
    altra = tmp_path / "altra_condivisa"
    altra.mkdir()
    neo = Archivio(tmp_path / "neo3.sqlite3")
    dominio.imposta_profilo(neo, "neoassunto", "N")
    with pytest.raises(ErroreDominio, match="nella cartella di scambio"):   # percorso assoluto esterno
        scambio.importa_percorso(neo, altra, str(fuori / sorgente.name))
    try:
        os.symlink(fuori / sorgente.name, altra / sorgente.name)            # collegamento verso l'esterno
    except (OSError, NotImplementedError):
        pytest.skip("collegamenti simbolici non disponibili su questo sistema")
    with pytest.raises(ErroreDominio, match="fuori dalla cartella"):
        scambio.importa_percorso(neo, altra, sorgente.name)
    (altra / sorgente.name).unlink()
    (altra / "copia.tpx.json").write_bytes(sorgente.read_bytes())          # nome che non corrisponde al contenuto
    with pytest.raises(ErroreDominio, match="controllo: nome"):
        scambio.importa_percorso(neo, altra, "copia.tpx.json")
    assert neo.righe("SELECT * FROM percorso") == []
    neo.chiudi()


# ---------------------------------------------------------------- G4-07: convergenza con cambio di proprietario

def test_g4_07_convergenza_in_ogni_ordine(coppia, tmp_path):
    t0, n0, pid, cart0 = coppia
    cid = t0.riga("SELECT id FROM compito WHERE percorso_id = ? AND codice_modello = 'N02'", (pid,))["id"]
    risultati = []
    for ordine in ("prima_il_tutor", "prima_il_neoassunto"):
        cart = tmp_path / f"c_{ordine}"
        cart.mkdir()
        t = _clona(t0, tmp_path / f"t_{ordine}.sqlite3")
        n = _clona(n0, tmp_path / f"n_{ordine}.sqlite3")
        for a in (t, n):
            a.esegui("UPDATE percorso SET cartella_scambio = ? WHERE id = ?", (str(cart), pid))
        dominio.cambia_stato(n, "neoassunto", cid, "fatto")                    # legittimo: il compito è di entrambi
        dominio.modifica_compito(t, "tutor", cid, {"proprietario": "tutor"})   # nel frattempo cambia proprietario
        giri = [t, n, t, n] if ordine == "prima_il_tutor" else [n, t, n, t]
        for a in giri:
            scambio.sincronizza(a, pid)
        assert _scambiati(t, pid) == _scambiati(n, pid), ordine
        for a in (t, n):
            _ripristinabile(a, tmp_path, f"g4_07_{ordine}")
        risultati.append(_scambiati(t, pid)["compiti"][cid])
        t.chiudi()
        n.chiudi()
    assert risultati[0] == risultati[1]
    assert risultati[0]["stato_neoassunto"] == "fatto" and risultati[0]["rifdef_stato_neoassunto"] == 1
    assert risultati[0]["proprietario"] == "tutor"


def test_g4_07_stato_non_autorizzato_resta_rifiutato(coppia):
    """D-035 conserva il controllo di R07: uno stato impostato quando il ruolo non poteva farlo non entra."""
    t, n, pid, cart = coppia
    scambio.sincronizza(n, pid)
    cid = t.riga("SELECT id FROM compito WHERE percorso_id = ? AND proprietario = 'tutor' LIMIT 1", (pid,))["id"]
    doc = scambio.esporta(n, pid)
    doc["dati"]["stati"] = [{"id": cid, "stato_neoassunto": "fatto", "rev_stato_neoassunto": 3,
                             "rifdef_stato_neoassunto": 1}]
    doc["sha256"] = scambio.hash_dati(doc["dati"])
    (cart / scambio.nome_file(pid, "neoassunto")).write_text(json.dumps(doc), encoding="utf-8")
    r = scambio.leggi_e_applica(t, pid, cart)
    assert t.riga("SELECT rev_stato_neoassunto FROM compito WHERE id = ?", (cid,))["rev_stato_neoassunto"] == 0
    assert any("spettava al tutor" in av for av in r["avvisi"])


# ---------------------------------------------------------------- G4-08: soglie sul valore effettivo

def test_g4_08_soglie_confrontate_sul_valore_effettivo(tmp_path):
    a, pid = _neo(tmp_path)
    dominio.aggiungi_attivita(a, "neoassunto", pid, "laboratori", "2026-10-01", 11.999)
    dominio.aggiungi_attivita(a, "neoassunto", pid, "incontri", "2026-10-01", 6.001)
    dominio.aggiungi_attivita(a, "neoassunto", pid, "online", "2026-10-01", 12)
    dominio.aggiungi_attivita(a, "neoassunto", pid, "online", "2026-10-02", 7.999)
    c = {x["categoria"]: x for x in dominio.contatore_ore(a, pid)["categorie"]}
    # G13-05 (audit giro 13): sotto la soglia il valore mostrato si arrotonda per difetto (non «12 su 12»)
    assert c["laboratori"]["ore"] == 11.99 and c["laboratori"]["sotto_soglia"] is True
    assert c["incontri"]["oltre_soglia"] is True
    tot = dominio.contatore_ore(a, pid)
    assert tot["sotto_soglia"] is True  # 11,999 + 6,001 + 19,999 = 37,999 < 50
    dominio.aggiungi_attivita(a, "neoassunto", pid, "laboratori", "2026-10-03", 0.001)
    c = {x["categoria"]: x for x in dominio.contatore_ore(a, pid)["categorie"]}
    assert c["laboratori"]["sotto_soglia"] is False
    a.chiudi()


# ---------------------------------------------------------------- composizione: sequenze multiple riproducibili

def _operazioni(t, n, pid, rnd):
    """Operazioni ammesse, scelte a caso ma riproducibili; un rifiuto leggibile è un esito ammesso."""
    # pochi compiti in gioco, così stati e cambi di proprietario si incrociano spesso fra una sincronizzazione e l'altra
    def compito(a, proprietario=None):
        righe = a.righe("SELECT * FROM compito WHERE percorso_id = ? AND eliminato = 0 AND ordine < 4 "
                        "ORDER BY ordine, titolo",  # niente ordine per id: gli id sono casuali, la sequenza no
                        (pid,))
        if proprietario:
            righe = [c for c in righe if c["proprietario"] == proprietario]
        return rnd.choice(righe) if righe else None

    def stato(a, ruolo):
        c = compito(a)
        if c and dominio.puo_cambiare_stato(ruolo, c["proprietario"])[0]:
            dominio.cambia_stato(a, ruolo, c["id"], rnd.choice(dominio.STATI))

    def proprietario():
        c = t.riga("SELECT * FROM compito WHERE percorso_id = ? AND creato_da = 'tutor' AND eliminato = 0 "
                   "AND ordine < 4 ORDER BY ordine, titolo LIMIT 1 OFFSET ?", (pid, rnd.randrange(4)))
        if c:
            dominio.modifica_compito(t, "tutor", c["id"], {"proprietario": rnd.choice(dominio.PROPRIETARI)})

    def mese():
        anno = dominio.leggi_percorso(n, pid)["anno_scolastico"]
        da, _ = dominio.finestra_anno(anno)
        a0 = int(da[:4])
        m = rnd.choice([f"{a0}-{x:02d}" for x in range(9, 13)] + [f"{a0 + 1}-{x:02d}" for x in range(1, 9)])
        dominio.imposta_giorni_mese(n, "neoassunto", pid, m, rnd.randint(10, 20), rnd.randint(0, 10))

    def elimina_mesi():
        for g in n.righe("SELECT mese FROM giorni_servizio WHERE percorso_id = ? AND eliminato = 0 ORDER BY mese",
                         (pid,)):
            dominio.elimina_giorni_mese(n, "neoassunto", pid, g["mese"])

    def anno():
        p = dominio.leggi_percorso(t, pid)
        nuovo = rnd.choice(["2026/27", "2027/28"])
        dominio.aggiorna_percorso(t, "tutor", pid, {"anno_scolastico": nuovo, "percentuale_orario": rnd.choice(
            [50, 75, 100]), "data_presa_servizio": rnd.choice(["2026-09-01", "2026-10-15", None])})
        return p

    def proposta():
        c = {"titolo": f"Compito proposto {rnd.random():.3f}", "descrizione": "", "proprietario": "entrambi",
             "fase": "avvio", "scadenza": None, "consegna_a": ""}
        p = proposte.crea(t, pid, "estrattore_scadenze", "nuovo_compito", c, None)
        proposte.approva(t, "tutor", p["id"], None) if rnd.random() < 0.7 else proposte.rifiuta(t, p["id"])

    def ore(a, ruolo):
        cat = rnd.choice(sorted(dominio.CATEGORIE_DEL_RUOLO[ruolo]))
        dominio.aggiungi_attivita(a, ruolo, pid, cat, "2026-11-05", rnd.choice([1, 2.5, 3]))

    def punto(a, ruolo):
        dominio.crea_punto(a, ruolo, pid, {"domanda": f"domanda {rnd.random():.4f}"})

    return [lambda: stato(t, "tutor"), lambda: stato(n, "neoassunto"), proprietario, mese, elimina_mesi, anno,
            proposta, lambda: ore(t, "tutor"), lambda: ore(n, "neoassunto"), lambda: punto(n, "neoassunto")]


@pytest.mark.parametrize("seme", range(int(os.environ.get("TUTORPROVA_SEMI", "12"))))
def test_g4_sequenze_multiple_valide_ripristinabili_e_convergenti(coppia, tmp_path, seme):
    """Ogni stato raggiungibile con operazioni ammesse e sincronizzazioni in ordine casuale (seme fisso, quindi
    riproducibile) è valido e si ripristina identico; dopo una sincronizzazione completa le due copie coincidono."""
    t, n, pid, cart = coppia
    rnd = random.Random(seme)
    ops = _operazioni(t, n, pid, rnd)
    for passo in range(20):
        try:
            rnd.choice(ops)()
        except ErroreDominio:
            pass  # rifiuto leggibile (per esempio cambio d'anno con mesi estranei): ammesso
        for a in rnd.choice([[], [], [], [t], [n], [t, n], [n, t]]):
            scambio.sincronizza(a, pid)
        for nome, a in (("t", t), ("n", n)):
            _ripristinabile(a, tmp_path, f"s{seme}_{passo}_{nome}")
    # sincronizzazione completa: se un cambio d'anno è in sospeso per mesi estranei, il neoassunto li elimina
    for _ in range(3):
        scambio.sincronizza(t, pid)
        scambio.sincronizza(n, pid)
    if dominio.leggi_percorso(t, pid)["anno_scolastico"] != dominio.leggi_percorso(n, pid)["anno_scolastico"]:
        for g in n.righe("SELECT mese FROM giorni_servizio WHERE percorso_id = ? AND eliminato = 0", (pid,)):
            dominio.elimina_giorni_mese(n, "neoassunto", pid, g["mese"])
        for _ in range(3):
            scambio.sincronizza(n, pid)
            scambio.sincronizza(t, pid)
    assert _scambiati(t, pid) == _scambiati(n, pid)
    for nome, a in (("t", t), ("n", n)):
        _ripristinabile(a, tmp_path, f"s{seme}_fine_{nome}")
