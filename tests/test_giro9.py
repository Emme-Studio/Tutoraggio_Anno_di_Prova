"""Regressioni dell'audit giro 9: ogni campo di ogni entità, su ogni canale (API, file di scambio, ripristino),
accetta solo valori del suo tipo; nessun valore non valido è accettato con un 200 né diventa un errore imprevisto.

Ogni test è stato eseguito sul commit dec1457 prima della correzione e lì falliva per la ragione descritta nel suo
commento, salvo quelli dichiarati protettivi (vedi LAVORI/AUDIT/giro9/RIMEDIAZIONE.md)."""

import json
import re
from pathlib import Path

import pytest

from tutorprova import dominio, documenti, esporta, scambio
from tutorprova.db import Archivio
from tutorprova.dominio import ErroreDominio
from tutorprova.server import create_app

RADICE = Path(__file__).resolve().parents[1]
H = {"X-TutorProva": "1"}

# Valori non validi per tipo di campo (G9-02, G9-03, G9-05, G9-06). Per i testi: tipi JSON diversi dalla stringa e
# testi con caratteri non ammessi (controllo, non-carattere U+FFFE, surrogato isolato).
NON_TESTI = [[], {}, True, False, 0, 5, 1.5, ["a"], {"a": 1}]
TESTI_NON_AMMESSI = ["a\x01b", "a\x7fb", "a￾b", "a￿b", "a\ud800b"]
FLAG_NON_VALIDI = ["false", "true", "0", "1", "", 2, -1, 1.5, 0.0, 1.0, [], {}, [1]]
DATE_NON_VALIDE = ["20261031", "2026-W44-6", "2026-W44", "2026-305", "2026-13-01", "2026-1-5", " 2026-10-31",
                   20261031, True, [], {}]


@pytest.fixture
def ctx(tmp_path, cartella_dati):
    a = Archivio(tmp_path / "a.sqlite3")
    app = create_app(a)
    yield app.test_client(), a
    a.chiudi()


def _avvia(c):
    r = c.post("/api/profilo", json={"ruolo": "tutor", "nome": "Tutor Prova"}, headers=H)
    assert r.status_code == 200, r.get_json()
    r = c.post("/api/percorsi", json={"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                      "data_presa_servizio": "2026-09-01", "nome_tutor": "T", "nome_neoassunto": "N"},
               headers=H)
    assert r.status_code == 201, r.get_json()
    return r.get_json()["id"]


def _casi(pid, cid, punto):
    """Matrice Entità × Campo × Tipo di valore, canale API. Ogni caso parte da un corpo VALIDO (che il programma
    accetterebbe) e ne muta un solo campo: così la validazione del campo si raggiunge davvero (G9-02: il fuzz del
    giro 7 mandava un campo alla volta e si fermava prima, sui campi obbligatori mancanti)."""
    percorso = {"anno_scolastico": "2026/27", "tipo_posto": "comune", "data_presa_servizio": "2026-09-01",
                "nome_tutor": "T", "nome_neoassunto": "N", "scuola": "S", "classe_concorso": "A020",
                "motivazione_deroga": ""}
    compito = {"fase": "avvio", "titolo": "Compito di prova", "proprietario": "tutor", "descrizione": "d",
               "consegna_a": "c", "note": "n", "fonte": "f", "scadenza": "2026-11-30"}
    casi, basi = [], []

    def aggiungi(metodo, url, corpo, campi, valori):
        basi.append((metodo, url, dict(corpo)))
        for campo in campi:
            for v in valori:
                casi.append((metodo, url, {**corpo, campo: v}, campo, v))

    testi = NON_TESTI + TESTI_NON_AMMESSI
    aggiungi("POST", "/api/profilo", {"ruolo": "tutor", "nome": "Tutor Prova"}, ["nome"], testi)
    aggiungi("POST", "/api/percorsi", percorso,
             ["nome_tutor", "nome_neoassunto", "scuola", "classe_concorso", "motivazione_deroga"], testi)
    aggiungi("POST", "/api/percorsi", percorso, ["data_presa_servizio"], DATE_NON_VALIDE)
    aggiungi("PATCH", f"/api/percorsi/{pid}", {"scuola": "S2"}, ["scuola", "nome_tutor", "classe_concorso"], testi)
    aggiungi("PATCH", f"/api/percorsi/{pid}", {"scuola": "S2"}, ["data_presa_servizio"], DATE_NON_VALIDE)
    aggiungi("POST", f"/api/percorsi/{pid}/compiti", compito,
             ["titolo", "descrizione", "consegna_a", "note", "fonte"], testi)
    aggiungi("POST", f"/api/percorsi/{pid}/compiti", compito, ["scadenza"], DATE_NON_VALIDE)
    aggiungi("PATCH", f"/api/compiti/{cid}", {"note": "nuova"}, ["titolo", "descrizione", "note"], testi)
    aggiungi("PATCH", f"/api/compiti/{cid}", {"note": "nuova"}, ["scadenza"], DATE_NON_VALIDE)
    aggiungi("PATCH", f"/api/compiti/{cid}", {"note": "nuova"}, ["eliminato"], FLAG_NON_VALIDI)
    ore = {"categoria": "peer_to_peer", "data": "2026-10-05", "ore": 1, "descrizione": "osservazione"}
    aggiungi("POST", f"/api/percorsi/{pid}/ore", ore, ["descrizione"], testi)
    aggiungi("POST", f"/api/percorsi/{pid}/ore", ore, ["data"], DATE_NON_VALIDE)
    aggiungi("POST", f"/api/percorsi/{pid}/punti", {"domanda": "Chi firma?"},
             ["domanda", "cosa_dicono_documenti", "a_chi_chiedere", "risposta"], testi)
    aggiungi("PATCH", f"/api/punti/{punto}", {"risposta": "Il dirigente"},
             ["domanda", "risposta", "a_chi_chiedere"], testi)
    aggiungi("POST", f"/api/percorsi/{pid}/checklist", {"tipo": "ptof", "esito": "non_disponibile",
                                                        "nota": "chiedere in segreteria"}, ["nota"], testi)
    aggiungi("POST", f"/api/percorsi/{pid}/checklist", {"tipo": "ptof", "esito": "non_pertinente",
                                                        "nota": "non usato"}, ["nota"], testi)
    return casi, basi


def test_g9_02_matrice_api_corpo_valido_un_campo_mutato(ctx):
    """G9-01/02/03/05/06 sul canale API. Sul commit dec1457: nome del profilo, motivazione della deroga, descrizione
    dell'attività e nota della checklist non testuali davano 500 (AttributeError su .strip()); «eliminato»: "false"
    eliminava il compito (200); caratteri di controllo nella descrizione e nella nota accettati (200); date compatte e
    settimanali («20261031», «2026-W44-6») accettate (200); U+FFFE e surrogati accettati (200). Proprietà verificata:
    per ogni caso la risposta è 400 con un messaggio e l'archivio è identico a prima (confronto canonico)."""
    c, a = ctx
    pid = _avvia(c)
    cid = c.get(f"/api/percorsi/{pid}/compiti").get_json()[0]["id"]
    punto = c.post(f"/api/percorsi/{pid}/punti", json={"domanda": "Chi firma?"}, headers=H).get_json()["id"]
    casi, _ = _casi(pid, cid, punto)
    assert len(casi) > 300
    difetti = []
    for metodo, url, corpo, campo, v in casi:
        prima = esporta.confronto_canonico(a)
        r = c.open(url, method=metodo, json=corpo, headers=H)
        dopo = esporta.confronto_canonico(a)
        msg = (r.get_json() or {}).get("errore") if r.is_json else None
        if r.status_code != 400 or not msg or prima != dopo:
            rotta = re.sub(r"[0-9a-f]{8}-[0-9a-f-]{27}", "{id}", url)
            difetti.append((metodo, rotta, campo, v, r.status_code, prima == dopo))
    assert difetti == [], f"{len(difetti)} casi: {difetti[:12]}"
    assert dominio.valida_integrita(a) == []


def test_g9_02_i_corpi_di_base_sono_validi(ctx):
    """Protettivo: senza questo controllo la matrice sopra passerebbe anche se il corpo di base fosse già rifiutato
    (ogni caso darebbe 400 per il motivo sbagliato). Ogni corpo di base, non mutato, è accettato."""
    c, a = ctx
    pid = _avvia(c)
    cid = c.get(f"/api/percorsi/{pid}/compiti").get_json()[0]["id"]
    punto = c.post(f"/api/percorsi/{pid}/punti", json={"domanda": "Chi firma?"}, headers=H).get_json()["id"]
    _, basi = _casi(pid, cid, punto)
    for metodo, url, corpo in basi:
        r = c.open(url, method=metodo, json=corpo, headers=H)
        assert r.status_code < 300, (metodo, url, corpo, r.get_json())


# ---------------------------------------------------------------- G9-01: contrassegni solo 0/1 in ogni canale

@pytest.mark.parametrize("valore", ["false", "0", 2, 1.0, [], {"x": 1}])
def test_g9_01_modifica_compito_flag_non_valido(archivio, percorso_tutor, valore):
    """Sul commit dec1457 modifica_compito faceva `1 if unito.get("eliminato") else 0`: la stringa "false" (o 2, o
    una lista) eliminava il compito."""
    pid = percorso_tutor["id"]
    cid = archivio.riga("SELECT id FROM compito WHERE percorso_id = ? AND creato_da = 'tutor' LIMIT 1", (pid,))["id"]
    with pytest.raises(ErroreDominio, match="eliminato"):
        dominio.modifica_compito(archivio, "tutor", cid, {"eliminato": valore})
    assert dominio.leggi_compito(archivio, cid)["eliminato"] == 0


def test_g9_01_modifica_compito_flag_validi(archivio, percorso_tutor):
    """Protettivo: 0/1 e i booleani JSON restano ammessi (l'interfaccia li usa)."""
    pid = percorso_tutor["id"]
    cid = archivio.riga("SELECT id FROM compito WHERE percorso_id = ? AND creato_da = 'tutor' LIMIT 1", (pid,))["id"]
    for v, atteso in ((True, 1), (0, 0), (1, 1), (False, 0)):
        assert dominio.modifica_compito(archivio, "tutor", cid, {"eliminato": v})["eliminato"] == atteso


def _riscrivi(cart, pid, ruolo, guasta):
    f = cart / scambio.nome_file(pid, ruolo)
    doc = json.loads(f.read_text(encoding="utf-8"))
    guasta(doc)
    doc["sha256"] = scambio.hash_dati(doc["dati"])
    f.write_text(json.dumps(doc), encoding="utf-8")  # ASCII con escape: anche «\\ud800», come un file alterato


@pytest.fixture
def coppia(tmp_path):
    cart = tmp_path / "condivisa"
    cart.mkdir()
    t = Archivio(tmp_path / "tutor.sqlite3")
    n = Archivio(tmp_path / "neo.sqlite3")
    dominio.imposta_profilo(t, "tutor", "Tutor Prova")
    dominio.imposta_profilo(n, "neoassunto", "Neo Prova")
    perc = dominio.crea_percorso(t, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                              "data_presa_servizio": "2026-09-01", "nome_tutor": "T",
                                              "nome_neoassunto": "N", "cartella_scambio": str(cart)})
    scambio.scrivi(t, perc["id"])
    scambio.importa_percorso(n, cart, f"{perc['id']}__tutor.tpx.json")
    yield t, n, perc["id"], cart
    t.chiudi()
    n.chiudi()


def _casi_scambio():
    """Matrice del canale «file di scambio» (record del neoassunto letti dal tutor)."""
    casi = []
    for v in FLAG_NON_VALIDI:
        casi.append(("compito.eliminato", v, lambda d, v=v: d["dati"]["compiti_definiti"][0].update(eliminato=v)))
        casi.append(("attivita.eliminata", v, lambda d, v=v: d["dati"]["attivita"][0].update(eliminata=v)))
        casi.append(("giorni.eliminato", v, lambda d, v=v: d["dati"]["giorni"][0].update(eliminato=v)))
    for v in NON_TESTI + TESTI_NON_AMMESSI:
        casi.append(("attivita.descrizione", v, lambda d, v=v: d["dati"]["attivita"][0].update(descrizione=v)))
        casi.append(("compito.note", v, lambda d, v=v: d["dati"]["compiti_definiti"][0].update(note=v)))
        casi.append(("punto.risposta", v, lambda d, v=v: d["dati"]["punti_aperti"][0].update(risposta=v)))
    for v in ([], {}, "ZZZ", "n06", 5, True):  # G9-01, stessa forma (§4.2): codice del modello mai interpretato
        casi.append(("compito.codice_modello", v, lambda d, v=v: d["dati"]["compiti_definiti"][0].update(
            codice_modello=v)))
    for v in ("x", "3", 1.5, -1, [], True):  # ordine: niente 1.5 → 1 né "x" → errore imprevisto
        casi.append(("compito.ordine", v, lambda d, v=v: d["dati"]["compiti_definiti"][0].update(ordine=v)))
    for v in DATE_NON_VALIDE:
        casi.append(("attivita.data", v, lambda d, v=v: d["dati"]["attivita"][0].update(data=v)))
        casi.append(("compito.scadenza", v, lambda d, v=v: d["dati"]["compiti_definiti"][0].update(
            scadenza=v, natura_scadenza="utente")))
    return casi


def test_g9_01_03_05_06_matrice_scambio(coppia, tmp_path):
    """Sul commit dec1457: «eliminato»: "false" in un compito del file lo eliminava; 1.0 era accettato come
    contrassegno di attività e giorni; caratteri di controllo nella descrizione di un'attività accettati; date
    compatte e settimanali accettate. Proprietà verificata: ogni file con un solo campo non valido è rifiutato per
    intero con un messaggio e l'archivio di chi lo legge non cambia. Ogni caso si applica a una copia nuova
    dell'archivio del tutor: un caso accettato per errore non deve nascondere i successivi (a revisione uguale il
    record verrebbe solo ignorato)."""
    import copy
    t, n, pid, cart = coppia
    dominio.aggiungi_attivita(n, "neoassunto", pid, "online", "2026-10-10", 2, "modulo 1")
    dominio.imposta_giorni_mese(n, "neoassunto", pid, "2026-10", 20, 15)
    dominio.crea_compito(n, "neoassunto", pid, {"fase": "avvio", "titolo": "Mio compito", "proprietario": "neoassunto"})
    dominio.crea_punto(n, "neoassunto", pid, {"domanda": "Chi firma?", "risposta": "Il dirigente"})
    scambio.scrivi(n, pid)
    f = cart / scambio.nome_file(pid, "neoassunto")
    originale = f.read_text(encoding="utf-8")
    base_t = esporta.backup_json(t)
    difetti = []
    for i, (nome, v, guasta) in enumerate(_casi_scambio()):
        f.write_text(originale, encoding="utf-8")
        _riscrivi(cart, pid, "neoassunto", guasta)
        tc = Archivio(tmp_path / f"t{i}.sqlite3")
        esporta.ripristina_json(tc, copy.deepcopy(base_t))
        prima = esporta.confronto_canonico(tc)
        try:
            scambio.leggi_e_applica(tc, pid, cart)
            esito = "accettato"
        except ErroreDominio:
            esito = "rifiutato"
        except Exception as e:  # noqa: BLE001
            esito = f"imprevisto {type(e).__name__}"
        if esito != "rifiutato" or esporta.confronto_canonico(tc) != prima:
            difetti.append((nome, v, esito))
        tc.chiudi()
    assert difetti == [], f"{len(difetti)} casi: {difetti[:12]}"
    f.write_text(originale, encoding="utf-8")
    scambio.leggi_e_applica(t, pid, cart)  # protettivo: il file originale, non alterato, si applica
    assert dominio.valida_integrita(t) == []


def _backup_base(archivio, pid):
    dominio.aggiungi_attivita(archivio, "tutor", pid, "peer_to_peer", "2026-10-05", 1, "osservazione")
    dominio.imposta_checklist(archivio, pid, "ptof", "non_disponibile", "chiedere in segreteria")
    return esporta.backup_json(archivio)


def _casi_ripristino():
    casi = []
    for v in (2, -1, 7):  # nel backup i tipi si controllano già (G3-04): restano gli interi fuori dominio
        casi.append(("compito.eliminato", v, lambda b, v=v: b["tabelle"]["compito"][0].update(eliminato=v)))
    for v in TESTI_NON_AMMESSI + [" spazi ", ""]:
        casi.append(("profilo.nome", v, lambda b, v=v: b["tabelle"]["profilo"][0].update(nome=v)))
        casi.append(("attivita.descrizione", v, lambda b, v=v: b["tabelle"]["attivita_oraria"][0].update(
            descrizione=v)))
        casi.append(("checklist.nota", v, lambda b, v=v: b["tabelle"]["checklist"][0].update(nota=v)))
        casi.append(("percorso.motivazione_deroga", v, lambda b, v=v: b["tabelle"]["percorso"][0].update(
            motivazione_deroga=v)))
    casi.append(("compito.codice_modello", "ZZZ", lambda b: b["tabelle"]["compito"][0].update(codice_modello="ZZZ")))
    casi.append(("compito.ordine", -1, lambda b: b["tabelle"]["compito"][0].update(ordine=-1)))
    for v in ("20261031", "2026-W44-6"):
        casi.append(("attivita.data", v, lambda b, v=v: b["tabelle"]["attivita_oraria"][0].update(data=v)))
    return casi


def test_g9_matrice_ripristino(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Canale «ripristino di un backup». Sul commit dec1457 erano accettati: «eliminato» = 2 in un compito, caratteri
    di controllo e non-caratteri nel nome del profilo, nella descrizione delle attività, nella nota della checklist e
    nella motivazione della deroga; spazi ai bordi (valore che il programma non scrive mai). Proprietà: ogni backup
    con un solo campo non valido è rifiutato e l'archivio di destinazione resta vuoto."""
    import copy
    base = _backup_base(archivio, percorso_tutor["id"])
    difetti = []
    for i, (nome, v, guasta) in enumerate(_casi_ripristino()):
        if nome != "profilo.nome" and v == "":
            continue  # descrizione, nota e motivazione vuote sono valori normali (la nota vuota è coperta altrove)
        b = copy.deepcopy(base)
        guasta(b)
        vuoto = Archivio(tmp_path / f"v{i}.sqlite3")
        try:
            esporta.ripristina_json(vuoto, b)
            esito = "accettato"
        except ErroreDominio:
            esito = "rifiutato"
        except Exception as e:  # noqa: BLE001
            esito = f"imprevisto {type(e).__name__}"
        vuoto_dopo = all(not vuoto.riga(f"SELECT 1 AS x FROM {t} LIMIT 1") for t in esporta.TABELLE_BACKUP)
        vuoto.chiudi()
        if esito != "rifiutato" or not vuoto_dopo:
            difetti.append((nome, v, esito))
    assert difetti == [], difetti
    protettivo = Archivio(tmp_path / "ok.sqlite3")
    esporta.ripristina_json(protettivo, copy.deepcopy(base))  # il backup non alterato si ripristina
    protettivo.chiudi()


# ---------------------------------------------------------------- G9-04: un file interno per documento

def _due_documenti(archivio, pid, tmp_path):
    f1, f2 = tmp_path / "uno.txt", tmp_path / "due.txt"
    f1.write_text("Primo documento con testo sufficiente.", encoding="utf-8")
    f2.write_text("Secondo documento con altro testo.", encoding="utf-8")
    d1 = documenti.carica_documento(archivio, "tutor", pid, "ptof", f1)
    d2 = documenti.carica_documento(archivio, "tutor", pid, "ptof", f2)
    return d1, d2


def test_g9_04_ripristino_rifiuta_file_interno_condiviso(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Sul commit dec1457 un backup con due documenti che puntano allo stesso file interno si ripristinava; eliminando
    il secondo, il file del primo finiva in quarantena (il primo restava nell'archivio senza file)."""
    d1, d2 = _due_documenti(archivio, percorso_tutor["id"], tmp_path)
    b = esporta.backup_json(archivio)
    for d in b["tabelle"]["documento"]:
        if d["id"] == d2["id"]:
            d["file_interno"] = d1["file_interno"]
    vuoto = Archivio(tmp_path / "v.sqlite3")
    with pytest.raises(ErroreDominio, match="file interno"):
        esporta.ripristina_json(vuoto, b)
    assert vuoto.riga("SELECT 1 AS x FROM documento LIMIT 1") is None
    vuoto.chiudi()


@pytest.mark.parametrize("file_interno", ["documenti/altro.txt", "documenti/sotto/{id}_x.txt",
                                          "documenti/{altro}_x.txt"])
def test_g9_04_ripristino_rifiuta_file_interno_di_altro_documento(cartella_dati, archivio, percorso_tutor, tmp_path,
                                                                  file_interno):
    """Stessa forma (§4.2): il file interno di un documento è «documenti/<id del documento>_<nome>», sempre. Un nome
    che non comincia con il proprio id, o con una sottocartella, può coincidere con quello di un altro documento."""
    d1, d2 = _due_documenti(archivio, percorso_tutor["id"], tmp_path)
    b = esporta.backup_json(archivio)
    for d in b["tabelle"]["documento"]:
        if d["id"] == d2["id"]:
            d["file_interno"] = file_interno.format(id=d2["id"], altro=d1["id"])
    vuoto = Archivio(tmp_path / "v.sqlite3")
    with pytest.raises(ErroreDominio, match="file interno"):
        esporta.ripristina_json(vuoto, b)
    vuoto.chiudi()


def test_g9_04_eliminazione_non_tocca_il_file_di_un_altro_documento(cartella_dati, archivio, percorso_tutor,
                                                                    tmp_path):
    """Difesa in profondità: se due righe puntano allo stesso file (archivio alterato fuori dal programma),
    l'eliminazione di una delle due si rifiuta senza spostare il file. Sul commit dec1457 il file andava in
    quarantena e l'altro documento restava senza file."""
    from tutorprova import config
    d1, d2 = _due_documenti(archivio, percorso_tutor["id"], tmp_path)
    archivio.esegui("UPDATE documento SET file_interno = ? WHERE id = ?", (d1["file_interno"], d2["id"]))
    with pytest.raises(ErroreDominio, match="file interno"):
        documenti.elimina_documento(archivio, "tutor", d2["id"])
    assert (config.cartella_dati() / d1["file_interno"]).exists()
    assert archivio.riga("SELECT 1 AS x FROM documento WHERE id = ?", (d2["id"],))


def test_g9_04_nome_con_punti_consecutivi_si_carica(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Stessa forma (§4.2), trovata cercando: un nome come «verbale..finale.txt» produceva un file interno con «..»,
    che il vincolo dello schema rifiuta: il caricamento falliva con un errore del database."""
    f = tmp_path / "verbale..finale.txt"
    f.write_text("Testo del verbale finale.", encoding="utf-8")
    d = documenti.carica_documento(archivio, "tutor", percorso_tutor["id"], "ptof", f)
    assert ".." not in d["file_interno"] and d["nome_originale"] == "verbale..finale.txt"


# ---------------------------------------------------------------- G9-05, G9-06: regole uniche

@pytest.mark.parametrize("valore", ["20261031", "2026-W44-6", "2026-305", "2026-10-31T00:00", "+2026-10-31"])
def test_g9_05_data_solo_aaaa_mm_gg(valore):
    """Sul commit dec1457 `_data` usava date.fromisoformat, che da Python 3.11 accetta anche «20261031» e
    «2026-W44-6»."""
    with pytest.raises(ErroreDominio, match="AAAA-MM-GG"):
        dominio._data(valore, "scadenza")


def test_g9_05_data_valida_resta_ammessa():
    """Protettivo."""
    assert dominio._data("2026-10-31", "scadenza") == "2026-10-31"
    assert dominio._data("", "scadenza") is None and dominio._data(None, "scadenza") is None


@pytest.mark.parametrize("ch", ["￾", "￿", "\ud800", "\udfff"])
def test_g9_06_non_caratteri_e_surrogati_rifiutati(ch):
    """Sul commit dec1457 U+FFFE era accettato nei testi e poi l'esportazione Excel falliva (ValueError)."""
    with pytest.raises(ErroreDominio, match="caratteri non ammessi"):
        dominio.controlla_testo(f"a{ch}b", "note")


def test_g9_06_testo_normale_e_emoji_ammessi():
    """Protettivo: a capo, tabulazioni, lettere accentate ed emoji (fuori dal piano di base, non surrogati in Python)."""
    assert dominio.controlla_testo("riga 1\nriga\t2 è ✓ 😀", "note") == "riga 1\nriga\t2 è ✓ 😀"


def test_g9_06_esportazione_dopo_ogni_testo_ammesso(cartella_dati, archivio, percorso_tutor, tmp_path):
    """Composizione: un testo che la validazione ammette (emoji, simboli, a capo) si esporta in Excel senza errori."""
    pid = percorso_tutor["id"]
    cid = archivio.riga("SELECT id FROM compito WHERE percorso_id = ? AND creato_da = 'tutor' LIMIT 1", (pid,))["id"]
    dominio.modifica_compito(archivio, "tutor", cid, {"note": "Emoji 😀 e simboli ✓ €\nriga\tdue"})
    out = esporta.scadenzario_xlsx(archivio, "tutor", pid, tmp_path / "s.xlsx")
    assert Path(out).exists()


# ---------------------------------------------------------------- regole uniche usate da tutti i canali (§4.2)

def test_g9_02_regole_uniche_dichiarate():
    """valida_testo e valida_flag esistono una volta, nel dominio, e le usano scambio e controllo d'integrità; nel
    dominio non resta nessun `(x or "").strip()` su un valore ricevuto."""
    import inspect
    src_dom = inspect.getsource(dominio)
    src_sca = inspect.getsource(scambio)
    assert "def valida_testo(" in src_dom and "def valida_flag(" in src_dom
    assert "valida_flag(" in src_sca and "valida_testo(" in src_sca
    assert re.findall(r'\(\w+ or ""\)\.strip\(\)', src_dom) == []
    # un contrassegno ricevuto non si interpreta per «verità» (G9-01): niente `1 if x.get(...) else 0` né `1 if x[...]`
    assert re.findall(r'1 if \w+(?:\.get\([^)]*\)|\[[^\]]*\]) else 0', src_dom + src_sca) == []


# ---------------------------------------------------------------- documentazione (G9-07, G9-08, G9-10) e codice morto

def test_g9_07_collaudo_c1_e_h15():
    testo = (RADICE / "docs" / "COLLAUDO_LIVELLO_C.md").read_text(encoding="utf-8")
    c1 = next(r for r in testo.splitlines() if r.startswith("| C1 |"))
    assert "N06" in c1 and "N07" in c1 and "N24" in c1 and "21" in c1
    h15 = next(r for r in testo.splitlines() if r.startswith("| H15 |"))
    assert "per intero" not in h15 and "note e commenti esclusi" in h15


def test_g9_08_gemini_senza_promessa_di_gratuita():
    from tutorprova import rotte
    nome = next(s["nome"] for s in rotte.SERVIZI_AI if s["id"] == "gemini")
    # G10-06 (audit giro 10): l'etichetta ora dichiara la condizione dei termini nel SEE (test_giro10)
    assert nome != "Google Gemini (piano gratuito)" and "piano gratuito" not in nome


def test_g9_09_nessuna_costante_inutilizzata_in_esporta():
    src = (RADICE / "tutorprova" / "esporta.py").read_text(encoding="utf-8")
    assert "INIZI_FORMULA" not in src


def test_g9_10_termine_dell_art_14_non_di_norma():
    for f in (RADICE / "docs" / "CONTRATTO_DATI.md", RADICE / "tutorprova" / "dominio.py"):
        assert "31 agosto «di norma»" not in f.read_text(encoding="utf-8") \
            and "31 agosto dell'anno, «di norma»" not in f.read_text(encoding="utf-8"), f.name
