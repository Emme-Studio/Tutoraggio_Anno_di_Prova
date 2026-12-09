"""Interfaccia nel browser (Playwright, Chromium headless): C31 e C32.

I test partono dai controlli che l'utente usa (campi, pulsanti, selettore di stato), non dall'API.
L'API serve solo a preparare lo stato di partenza. Ogni test controlla anche che la console del
browser non registri errori. Con TUTORPROVA_SCHERMATE=<cartella> salva le schermate delle sezioni.
"""

import json
import os
import re
from pathlib import Path

import pytest

playwright_sync = pytest.importorskip("playwright.sync_api")
from playwright.sync_api import TimeoutError as PlaywrightTimeout, expect, sync_playwright  # noqa: E402

from tutorprova import avvio, dominio, scambio  # noqa: E402
from tutorprova import modello_nazionale as mn  # noqa: E402
from tutorprova.ai import chiavi  # noqa: E402

# G60-02 (audit giro 60): nell'ambiente di prova non c'è un portachiavi di sistema sicuro, quindi la chiave vale solo per la
# sessione; fino al giro 59 questi test si aspettavano «Una chiave è salvata», cioè proprio la frase inesatta del rilievo
SOLO_SESSIONE = "Una chiave è in uso solo per questa sessione"
NON_VERIFICABILE = "Non è possibile verificare se una chiave è salvata"   # G61-02 (audit giro 61)
from tutorprova.db import Archivio  # noqa: E402

pytestmark = pytest.mark.filterwarnings("ignore::pytest.PytestUnhandledThreadExceptionWarning")  # chiusura di waitress
H = {"X-TutorProva": "1"}
SCHERMATE = os.environ.get("TUTORPROVA_SCHERMATE")
OBBLIGATORI = [t for t, i in mn.TIPI_DOCUMENTO.items() if i["obbligatorio"]]


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--lang=it-IT"],  # G2-12: controlli nativi del browser in italiano;
                              # il formato del campo data segue la lingua di sistema (LANG), non solo --lang
                              env={**os.environ, "LANG": "it_IT.UTF-8", "LANGUAGE": "it_IT:it"})
        yield b
        b.close()


@pytest.fixture
def server(tmp_path, monkeypatch):
    monkeypatch.setenv("TUTORPROVA_DATI", str(tmp_path / "dati"))
    chiavi._SESSIONE.clear()
    ist = avvio.avvia_server(None)
    assert avvio._attendi_salute(ist.porta)
    yield f"http://127.0.0.1:{ist.porta}"
    ist.chiudi()
    chiavi._SESSIONE.clear()


@pytest.fixture
def pagina(browser, server):
    ctx = browser.new_context(viewport={"width": 1400, "height": 1000}, locale="it-IT")
    ctx.grant_permissions(["clipboard-read", "clipboard-write"], origin=server)
    p = ctx.new_page()
    errori = []
    # I test che impostano `pagina.rifiuti_attesi = True` provocano di proposito un rifiuto (400/404) mostrato all'utente: il browser
    # lo registra come "Failed to load resource ... 4xx". Quel solo messaggio è ammesso lì; ogni altro errore no.
    p.rifiuti_attesi = False   # il test lo porta a True se provoca di proposito un rifiuto
    # G62-01 (audit giro 62): un test che provoca di proposito un errore del server ne elenca i codici (per esempio 503)
    p.stati_attesi = ()

    def raccogli(m):
        if m.type not in ("error", "assert"):
            return
        if p.rifiuti_attesi and re.search(r"Failed to load resource: the server responded with a status of 4\d\d", m.text):
            return
        if any(f"the server responded with a status of {c}" in m.text for c in p.stati_attesi):
            return
        errori.append(f"console.{m.type}: {m.text}")
    p.on("console", raccogli)
    p.on("pageerror", lambda e: errori.append(f"pageerror: {e}"))
    p.url_base = server
    yield p
    # Classe di difetti (aggiunta dal PM, rev03): valori JavaScript finiti nel testo visibile.
    testo = p.inner_text("body") if not p.is_closed() else ""
    residui = [r for r in ("[object ", "undefined", "NaN") if r in testo]
    ctx.close()
    assert errori == [], "errori nella console del browser: " + " | ".join(errori)
    assert residui == [], f"testo visibile con residui di programmazione: {residui}"


RESIDUI = ("[object ", "undefined", "NaN")


def senza_residui(pagina):
    """Classe di difetti (PM, rev03): valori JavaScript finiti nel testo visibile."""
    testo = pagina.inner_text("body")
    trovati = [r for r in RESIDUI if r in testo]
    assert trovati == [], f"testo visibile con residui di programmazione: {trovati}"


def foto(pagina, nome):
    senza_residui(pagina)
    if SCHERMATE:
        Path(SCHERMATE).mkdir(parents=True, exist_ok=True)
        pagina.screenshot(path=str(Path(SCHERMATE) / f"{nome}.png"), full_page=True)


# ---------------------------------------------------------------- preparazione via API

def post(pagina, url, dati=None, **kw):
    r = pagina.request.post(pagina.url_base + url, data=dati, headers=H, **kw)
    assert r.ok, (url, r.status, r.text())
    return r.json()


def prepara(pagina, ruolo, completa=True, **extra):
    """Profilo + percorso (+ checklist di avvio chiusa) tramite API, solo come punto di partenza."""
    post(pagina, "/api/profilo", {"ruolo": ruolo, "nome": "Prova " + ruolo})
    dati = {"anno_scolastico": "2026/27", "tipo_posto": "comune", "data_presa_servizio": "2026-09-01",
            "nome_tutor": "Tutor P", "nome_neoassunto": "Neo P", **extra}
    pid = post(pagina, "/api/percorsi", dati)["id"]
    if completa:
        for t in OBBLIGATORI:
            post(pagina, f"/api/percorsi/{pid}/checklist", {"tipo": t, "esito": "non_pertinente", "nota": "preparazione del test"})
        post(pagina, f"/api/percorsi/{pid}/avvio-completato")
    return pid


def compiti(pagina, pid):
    r = pagina.request.get(f"{pagina.url_base}/api/percorsi/{pid}/compiti")
    return r.json()


def riga(pagina, cid):
    return pagina.locator(f"tr[data-id='{cid}']")


# ---------------------------------------------------------------- C32 primo avvio completo

def test_primo_avvio(pagina, tmp_path):
    """C32: ruolo, percorso, cartella di scambio e documenti, tutto dall'interfaccia."""
    pagina.rifiuti_attesi = True
    condivisa = tmp_path / "Drive condiviso"
    condivisa.mkdir()
    sorgente = tmp_path / "decreto nomina.txt"
    sorgente.write_text("Il bilancio iniziale va consegnato entro il 31 ottobre 2026.\n", encoding="utf-8")
    prima = sorgente.read_bytes()

    pagina.goto(pagina.url_base + "/")
    # 1. ruolo e nome
    expect(pagina.get_by_role("heading", name="1. Chi sei?")).to_be_visible()
    foto(pagina, "01_ruolo_e_nome")
    pagina.get_by_role("button", name="Avanti").click()          # senza compilare: spiega perché non va
    expect(pagina.get_by_role("alert")).to_contain_text("Scegli il tuo ruolo")
    pagina.get_by_label("Tutor", exact=True).check()
    pagina.get_by_label("Il tuo nome").fill("Maria Rossi")
    pagina.get_by_role("button", name="Avanti").click()
    # 2. nuovo percorso o ricevuto
    expect(pagina.get_by_role("heading", name="2. Da dove si parte?")).to_be_visible()
    foto(pagina, "02_nuovo_o_ricevuto")
    pagina.get_by_role("button", name="Nuovo percorso", exact=True).click()
    # 3. dati del percorso
    expect(pagina.get_by_role("heading", name="3. Dati del percorso")).to_be_visible()
    pagina.get_by_label("Anno scolastico (AAAA/AA)").fill("2026-27")        # formato sbagliato
    pagina.get_by_role("button", name="Avanti").click()
    expect(pagina.get_by_role("alert")).to_contain_text("AAAA/AA")           # validazione in chiaro
    pagina.get_by_label("Anno scolastico (AAAA/AA)").fill("2026/27")
    pagina.get_by_label("Scuola", exact=True).fill("IISS di Prova")
    pagina.get_by_label("Nome del neoassunto").fill("Luca Bianchi")
    pagina.get_by_label("Data di presa di servizio (facoltativa)").fill("01/09/2026")
    foto(pagina, "03_dati_percorso")
    pagina.get_by_role("button", name="Avanti").click()
    # 4. cartella di scambio
    expect(pagina.get_by_role("heading", name="4. Cartella di scambio con il collega")).to_be_visible()
    avanti = pagina.get_by_role("button", name="Avanti")
    expect(avanti).to_be_disabled()
    pagina.get_by_label("Cartella di scambio").fill(str(tmp_path / "non_esiste"))
    pagina.get_by_role("button", name="Verifica").click()
    expect(pagina.locator("p.errore[aria-live=polite]")).to_contain_text("non esiste")
    expect(avanti).to_be_disabled()
    pagina.get_by_label("Cartella di scambio").fill(str(condivisa))
    pagina.get_by_role("button", name="Verifica").click()
    expect(pagina.get_by_text("La cartella esiste ed è utilizzabile.")).to_be_visible()
    foto(pagina, "04_cartella_di_scambio")
    expect(avanti).to_be_enabled()
    avanti.click()
    # 5. documenti della scuola
    expect(pagina.get_by_role("heading", name="5. Documenti della scuola")).to_be_visible()
    concludi = pagina.get_by_role("button", name="Concludi")
    mancano = pagina.locator("#mancano")
    expect(concludi).to_be_disabled()
    for t in OBBLIGATORI:
        expect(mancano).to_contain_text(mn.TIPI_DOCUMENTO[t]["nome"])
    # file caricato
    voce = pagina.locator("fieldset[data-tipo='decreto_nomina']")
    voce.get_by_role("button", name="Carica il file").click()               # nessun file: spiega
    expect(voce.get_by_role("alert")).to_contain_text("Scegli prima un file")
    voce.locator("input[type=file]").set_input_files(str(sorgente))
    voce.get_by_role("button", name="Carica il file").click()
    # G6-07 (audit giro 6): il nome resta quello del file («decreto nomina.txt»); prima il test fissava il nome
    # sanificato, cioè il difetto
    expect(voce).to_contain_text("Caricato: decreto nomina.txt — testo estratto per intero (file di testo senza numeri di pagina)")
    expect(mancano).not_to_contain_text(mn.TIPI_DOCUMENTO["decreto_nomina"]["nome"])
    expect(concludi).to_be_disabled()
    # "non disponibile" richiede a chi
    voce = pagina.locator("fieldset[data-tipo='ptof']")
    voce.get_by_role("button", name="Segna non disponibile").click()
    expect(voce.get_by_role("alert")).to_contain_text("Scrivi a chi va richiesto")
    voce.get_by_label("Se non lo hai: a chi richiederlo, oppure perché non serve").fill("segreteria")
    voce.get_by_role("button", name="Segna non disponibile").click()
    expect(voce).to_contain_text("Non disponibile — da richiedere a segreteria")
    foto(pagina, "05_documenti_della_scuola")
    # T7 (audit giro 2): «obbligatorio» è una convenzione del programma, detta come tale
    expect(pagina.get_by_text("non è un elenco di documenti prescritto dal DM 226/2022")).to_be_visible()
    # le altre voci obbligatorie: non pertinenti, una alla volta; Concludi si apre solo con l'ultima
    restanti = [t for t in OBBLIGATORI if t not in ("decreto_nomina", "ptof")]
    for i, t in enumerate(restanti):
        expect(concludi).to_be_disabled()
        fs = pagina.locator(f"fieldset[data-tipo='{t}']")
        if i == 0:  # R05 (audit giro 1): senza motivo non si scarta un obbligatorio, e lo si dice
            fs.get_by_role("button", name="Non pertinente").click()
            expect(fs).to_contain_text("scrivi nel campo il motivo")
            expect(concludi).to_be_disabled()
        fs.get_by_label("Se non lo hai: a chi richiederlo, oppure perché non serve").fill("la scuola non lo usa")
        fs.get_by_role("button", name="Non pertinente").click()
        expect(fs).to_contain_text("non pertinente: la scuola non lo usa")
    expect(concludi).to_be_enabled()
    expect(pagina.get_by_text("Tutto risolto: puoi concludere.")).to_be_visible()
    concludi.click()
    expect(pagina.get_by_role("heading", name="Scadenzario 2026/27")).to_be_visible()
    foto(pagina, "06_scadenzario_dopo_il_primo_avvio")

    # il lavoro è stato davvero salvato, e l'originale è intatto (I7)
    assert sorgente.read_bytes() == prima
    stato = json.loads(pagina.request.get(pagina.url_base + "/api/stato").text())
    perc = stato["percorsi"][0]
    assert stato["profilo"]["ruolo"] == "tutor" and perc["avvio_completato"] == 1
    assert perc["cartella_scambio"] == str(condivisa) and perc["scuola"] == "IISS di Prova"
    cl = json.loads(pagina.request.get(f"{pagina.url_base}/api/percorsi/{perc['id']}/checklist").text())
    esiti = {v["tipo"]: v["esito"] for v in cl["voci"]}
    assert esiti["decreto_nomina"] == "caricato" and esiti["ptof"] == "non_disponibile"
    # il file di scambio è stato scritto nella cartella condivisa (sincronizzazione automatica)
    pagina.wait_for_timeout(300)
    assert list(condivisa.glob("*__tutor.tpx.json"))


def test_primo_avvio_saltando_la_cartella(pagina):
    """Si può saltare la cartella di scambio dichiarando che la condivisione resta spenta."""
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_label("Neoassunto", exact=True).check()
    pagina.get_by_label("Il tuo nome").fill("Luca")
    pagina.get_by_role("button", name="Avanti").click()
    pagina.get_by_role("button", name="Nuovo percorso", exact=True).click()
    pagina.get_by_label("Nome del tutor").fill("Maria")
    pagina.get_by_role("button", name="Avanti").click()
    pagina.get_by_role("button", name="Salta: la condivisione resta spenta").click()
    expect(pagina.get_by_role("heading", name="5. Documenti della scuola")).to_be_visible()
    # ricaricando la pagina si riprende dal passo 5
    pagina.reload()
    expect(pagina.get_by_role("heading", name="5. Documenti della scuola")).to_be_visible()


def test_concludi_disabilitato_finche_la_checklist_non_e_risolta(pagina):
    """C13 nell'interfaccia: «Concludi» resta disabilitato con l'elenco visibile di ciò che manca."""
    prepara(pagina, "neoassunto", completa=False)
    pagina.goto(pagina.url_base + "/")
    expect(pagina.get_by_role("heading", name="5. Documenti della scuola")).to_be_visible()
    concludi = pagina.get_by_role("button", name="Concludi")
    expect(concludi).to_be_disabled()
    mancano = pagina.locator("#mancano")
    assert len(OBBLIGATORI) > 2
    for i, t in enumerate(OBBLIGATORI):
        expect(concludi).to_be_disabled()
        for rimasto in OBBLIGATORI[i:]:
            expect(mancano).to_contain_text(mn.TIPI_DOCUMENTO[rimasto]["nome"])
        fs = pagina.locator(f"fieldset[data-tipo='{t}']")
        fs.get_by_label("Se non lo hai: a chi richiederlo, oppure perché non serve").fill("motivo di prova")
        fs.get_by_role("button", name="Non pertinente").click()
        if i < len(OBBLIGATORI) - 1:
            expect(mancano).not_to_contain_text(mn.TIPI_DOCUMENTO[t]["nome"])
    expect(concludi).to_be_enabled()


def test_importa_percorso_dal_collega(pagina, tmp_path):
    """Passo 2: «Ho ricevuto un percorso dal collega» importa dal file di scambio."""
    pagina.rifiuti_attesi = True
    cart = tmp_path / "scambio"
    cart.mkdir()
    a = Archivio(tmp_path / "tutor_remoto.sqlite3")
    dominio.imposta_profilo(a, "tutor", "Tutor Remoto")
    perc = dominio.crea_percorso(a, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune", "scuola": "Scuola Remota",
                                              "nome_tutor": "Tutor Remoto", "nome_neoassunto": "Io",
                                              "cartella_scambio": str(cart)})
    scambio.scrivi(a, perc["id"])
    a.chiudi()
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_label("Neoassunto", exact=True).check()
    pagina.get_by_label("Il tuo nome").fill("Io")
    pagina.get_by_role("button", name="Avanti").click()
    pagina.get_by_role("button", name="Ho ricevuto un percorso dal collega").click()
    pagina.get_by_label("Cartella di scambio").fill(str(tmp_path / "vuota"))
    pagina.get_by_role("button", name="Importa il percorso").click()
    expect(pagina.locator("p.errore[role=alert]").last).to_contain_text("La cartella")     # cartella inesistente: messaggio
    pagina.get_by_label("Cartella di scambio").fill(str(cart))
    pagina.get_by_role("button", name="Importa il percorso").click()
    expect(pagina.get_by_role("heading", name="5. Documenti della scuola")).to_be_visible()
    stato = json.loads(pagina.request.get(pagina.url_base + "/api/stato").text())
    assert stato["percorsi"][0]["id"] == perc["id"] and stato["percorsi"][0]["scuola"] == "Scuola Remota"


# ---------------------------------------------------------------- C31 selettore di stato

@pytest.mark.parametrize("ruolo,mio,altrui", [("tutor", "tutor", "neoassunto"), ("neoassunto", "neoassunto", "tutor")])
def test_cambio_stato_proprio_e_altrui(pagina, ruolo, mio, altrui):
    """C31: dal selettore reale il cambio di stato di un proprio compito si vede nella tabella;
    su un compito altrui il selettore è disabilitato e la spiegazione è visibile accanto."""
    pid = prepara(pagina, ruolo)
    lista = compiti(pagina, pid)
    proprio = next(c for c in lista if c["proprietario"] == mio)
    altrui_c = next(c for c in lista if c["proprietario"] == altrui)
    insieme = next(c for c in lista if c["proprietario"] == "entrambi")
    pagina.goto(pagina.url_base + "/")
    expect(pagina.get_by_role("heading", name="Scadenzario 2026/27")).to_be_visible()

    r = riga(pagina, proprio["id"])
    sel = r.get_by_role("combobox")
    expect(sel).to_be_enabled()
    sel.select_option("fatto")
    expect(riga(pagina, proprio["id"]).get_by_role("combobox")).to_have_value("fatto")
    expect(riga(pagina, proprio["id"]).locator(".stato-complessivo")).to_have_text("Complessivo: Fatto")

    # compito di entrambi: il mio stato cambia, il complessivo no (l'altro non ha finito)
    sel2 = riga(pagina, insieme["id"]).get_by_role("combobox")
    sel2.select_option("fatto")
    expect(riga(pagina, insieme["id"]).locator(".stato-complessivo")).to_have_text("Complessivo: In corso")
    expect(riga(pagina, insieme["id"]).get_by_role("combobox")).to_have_value("fatto")

    # compito dell'altro: selettore disabilitato, motivo scritto nella riga (non solo tooltip)
    ra = riga(pagina, altrui_c["id"])
    expect(ra.get_by_role("combobox")).to_be_disabled()
    expect(ra.locator(".motivo")).to_be_visible()
    expect(ra.locator(".motivo")).to_contain_text(f"spetta al {altrui}")
    foto(pagina, f"07_scadenzario_{ruolo}")

    # il dato è stato davvero scritto (ricarico la pagina e controllo anche l'API)
    pagina.reload()
    expect(riga(pagina, proprio["id"]).get_by_role("combobox")).to_have_value("fatto")
    dopo = {c["id"]: c for c in compiti(pagina, pid)}
    assert dopo[proprio["id"]][f"stato_{ruolo}"] == "fatto"
    assert dopo[altrui_c["id"]]["stato_tutor"] == "da_fare" and dopo[altrui_c["id"]]["stato_neoassunto"] == "da_fare"


def test_filtri_scadenzario_e_modifica(pagina):
    pagina.rifiuti_attesi = True
    pid = prepara(pagina, "tutor")
    lista = compiti(pagina, pid)
    altrui = next(c for c in lista if c["proprietario"] == "neoassunto")
    pagina.goto(pagina.url_base + "/")
    expect(riga(pagina, altrui["id"])).to_be_visible()
    pagina.get_by_label("Solo quelli che aggiorno io").check()
    expect(riga(pagina, altrui["id"])).to_have_count(0)
    pagina.get_by_label("Solo quelli che aggiorno io").uncheck()
    pagina.get_by_label("Fase", exact=False).select_option("avvio")
    for c in lista:
        assert (riga(pagina, c["id"]).count() == 1) == (c["fase"] == "avvio")
    pagina.get_by_label("Fase", exact=False).select_option("")

    # nuovo compito con errore di validazione mostrato in chiaro, poi corretto
    pagina.get_by_role("button", name="Nuovo compito").click()
    dlg = pagina.get_by_role("dialog")
    dlg.get_by_role("button", name="Salva").click()
    expect(dlg.get_by_role("alert")).to_contain_text("titolo")
    dlg.get_by_label("Titolo").fill("Preparare la lezione aperta")
    scad = dlg.get_by_label("Scadenza (lascia vuoto se non è indicata)")
    expect(scad).to_have_attribute("placeholder", "gg/mm/aaaa")          # G3-10: formato italiano esplicito
    scad.fill("31/02/2026")                                               # data impossibile: rifiutata in chiaro
    dlg.get_by_role("button", name="Salva").click()
    expect(dlg.get_by_role("alert")).to_contain_text("gg/mm/aaaa")
    scad.fill("15/12/2026")
    dlg.get_by_role("button", name="Salva").click()
    expect(pagina.get_by_text("Preparare la lezione aperta")).to_be_visible()
    nuova = pagina.locator("tr", has_text="Preparare la lezione aperta")
    expect(nuova).to_contain_text("15/12/2026")
    expect(nuova).to_contain_text("inserita a mano")


def test_compito_altrui_non_modificabile(pagina):
    """Un compito definito dall'altro ruolo: «Modifica» disabilitato con la spiegazione scritta nella riga."""
    pid = prepara(pagina, "neoassunto")
    t = compiti(pagina, pid)[0]
    # come se il compito fosse arrivato dal collega con la condivisione
    avvio._corrente.archivio.esegui("UPDATE compito SET creato_da = 'tutor' WHERE id = ?", (t["id"],))
    pagina.goto(pagina.url_base + "/")
    r = riga(pagina, t["id"])
    expect(r.get_by_role("button", name="Modifica")).to_be_disabled()
    expect(r.locator(".motivo").last).to_contain_text("Definito dal tutor.")
    altro = next(c for c in compiti(pagina, pid) if c["id"] != t["id"])
    expect(riga(pagina, altro["id"]).get_by_role("button", name="Modifica")).to_be_enabled()


# ---------------------------------------------------------------- ore e giorni dall'interfaccia

def test_ore_e_giorni(pagina):
    pagina.rifiuti_attesi = True
    prepara(pagina, "neoassunto", percentuale_orario=50)
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Ore", exact=True).click()
    expect(pagina.get_by_role("heading", name="Ore di formazione")).to_be_visible()
    cat = pagina.get_by_label("Categoria")
    expect(cat.locator("option[value='peer_to_peer']")).to_have_attribute("disabled", "")          # categoria del tutor
    expect(pagina.get_by_text("Le ore di peer to peer le registra il tutor")).to_be_visible()
    cat.select_option("online")
    pagina.get_by_label("Data").fill("10/10/2026")
    pagina.get_by_label("Ore (massimo 12)").fill("20")                            # oltre 12: rifiutato in chiaro
    pagina.get_by_role("button", name="Registra", exact=True).click()
    expect(pagina.get_by_role("alert")).to_contain_text("al massimo 12")
    pagina.get_by_label("Ore (massimo 12)").fill("4")
    pagina.get_by_role("button", name="Registra", exact=True).click()
    expect(pagina.locator("[data-categoria='online']")).to_contain_text("4 ore su 20")
    expect(pagina.get_by_text("Totale: 4 ore su 50")).to_be_visible()

    pagina.get_by_role("button", name="Giorni di servizio").click()
    pagina.get_by_label("Mese").select_option(label="settembre 2026")
    pagina.get_by_label("Giorni di servizio", exact=True).fill("20")
    pagina.get_by_label("Di cui giorni di attività didattica").fill("18")
    pagina.get_by_role("button", name="Salva il mese").click()
    expect(pagina.get_by_text("Servizio: 20 giorni su 90 — attività didattica: 18 su 60.")).to_be_visible()


def test_g3_01_elimina_mese_e_anno_rifiutato(pagina):
    """D-030 (audit giro 3): con un mese registrato il cambio d'anno è rifiutato con un messaggio che dice cosa fare;
    il neoassunto elimina il mese dall'interfaccia e allora il cambio riesce."""
    pagina.rifiuti_attesi = True
    pid = prepara(pagina, "neoassunto")
    r = pagina.request.put(pagina.url_base + f"/api/percorsi/{pid}/giorni/2026-09",
                           data={"giorni_servizio": 30, "giorni_didattici": 20}, headers=H)
    assert r.ok, r.text()
    r = pagina.request.patch(pagina.url_base + f"/api/percorsi/{pid}", data={"anno_scolastico": "2027/28"}, headers=H)
    assert r.status == 409 and "correggerli o eliminarli" in r.json()["errore"]
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Giorni di servizio").click()
    expect(pagina.get_by_text("Servizio: 30 giorni su 180")).to_be_visible()
    expect(pagina.get_by_label("Mese").locator("option")).to_have_count(12)   # solo i mesi dell'anno del percorso
    pagina.get_by_role("button", name="Elimina settembre 2026").click()
    expect(pagina.get_by_text("Nessun mese registrato.")).to_be_visible()
    r = pagina.request.patch(pagina.url_base + f"/api/percorsi/{pid}", data={"anno_scolastico": "2027/28"}, headers=H)
    assert r.ok, r.text()


def test_giorni_sola_lettura_per_il_tutor(pagina):
    prepara(pagina, "tutor")
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Giorni di servizio").click()
    expect(pagina.get_by_text("I giorni di servizio li registra il neoassunto.")).to_be_visible()
    expect(pagina.get_by_role("button", name="Salva il mese")).to_have_count(0)
    pagina.get_by_role("button", name="Ore", exact=True).click()
    expect(pagina.get_by_label("Categoria").locator("option[value='incontri']")).to_have_attribute("disabled", "")


# ---------------------------------------------------------------- assistente AI

def test_assistente_ponte_fino_all_approvazione(pagina):
    pid = prepara(pagina, "tutor")
    doc = pagina.request.post(
        f"{pagina.url_base}/api/percorsi/{pid}/documenti", headers=H,
        multipart={"tipo": "decreto_nomina", "file": {"name": "decreto.txt", "mimeType": "text/plain",
                                                      "buffer": b"Il bilancio iniziale va consegnato entro il 31 ottobre 2026."}}).json()
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    expect(pagina.get_by_text("L'assistente è spento.")).to_be_visible()
    pagina.get_by_role("button", name="Accendi l'assistente").click()
    expect(pagina.get_by_text("L'assistente è acceso.")).to_be_visible()
    pagina.get_by_label("decreto.txt", exact=False).check()
    pagina.get_by_role("button", name="Prepara messaggio").click()
    # G3-08 (audit giro 3): anche il ponte mostra l'avviso privacy prima del primo messaggio
    dlg = pagina.get_by_role("dialog")
    expect(dlg).to_contain_text("lo invii tu a quel servizio")
    dlg.get_by_role("button", name="Ho capito, continua").click()
    expect(pagina.locator("#messaggio-ponte")).to_have_value(re.compile("SCHEMA JSON"))
    # G7-02 (audit giro 7): sotto il messaggio la stessa frase di copertura inviata all'assistente
    expect(pagina.get_by_text("Copertura: decreto.txt: testo unico (documento senza numeri di pagina), incluso per "
                              "intero.")).to_be_visible()
    pagina.get_by_role("button", name="Copia", exact=True).click()
    expect(pagina.get_by_text("Messaggio copiato negli appunti.")).to_be_visible()
    foto(pagina, "08_assistente_ponte")

    def compito(titolo, testo):
        return {"titolo": titolo, "descrizione": "", "proprietario": "neoassunto", "fase": "bilancio_patto",
                "scadenza": "2026-10-31", "consegna_a": "", "citazione": {"documento_id": doc["id"], "pagina": 1, "testo": testo}}
    risposta = {"compiti": [compito("Consegnare il bilancio", "va consegnato entro il 31 ottobre 2026"),
                            compito("Compito dubbio", "frase che nel documento non c'è")],
                "non_trovato": [], "pagine_lette": [1]}
    pagina.get_by_label("Risposta della chat").fill("Ecco:\n```json\n" + json.dumps(risposta) + "\n```")
    pagina.get_by_role("button", name="Importa la risposta").click()
    prop = pagina.locator(".proposta")
    expect(prop).to_contain_text("Proposta 1 di 2")
    # D-058: mai «Citazione trovata»; riferimento da controllare (G2-07: il .txt non ha pagine)
    expect(prop).to_contain_text("Riferimento indicato dall'assistente nel testo unico")
    expect(prop).not_to_contain_text("Citazione trovata")
    expect(prop).not_to_contain_text("a pagina 1")
    # nulla è ancora un dato
    assert not any(c["titolo"] == "Consegnare il bilancio" for c in compiti(pagina, pid))
    foto(pagina, "09_assistente_proposta")
    prop.get_by_label("Titolo").fill("Consegnare il bilancio iniziale")
    # D-054: nessuna conferma da spuntare; la data si registra come inserita da te
    expect(prop).to_contain_text("la data si registra come inserita da te")
    prop.get_by_role("button", name="Approva").click()
    expect(prop).to_contain_text("Proposta 1 di 1")
    expect(prop).to_contain_text("NON riscontrata nel testo che il programma ha letto")  # G50-03
    expect(prop).not_to_contain_text("trovata nel documento")
    prop.get_by_role("button", name="Rifiuta").click()
    expect(pagina.get_by_text("Nessuna proposta in attesa.")).to_be_visible()
    creati = [c for c in compiti(pagina, pid) if c["origine"] == "ai_approvato"]
    assert [c["titolo"] for c in creati] == ["Consegnare il bilancio iniziale"]
    assert "[citazione non verificata]" not in creati[0]["fonte"]
    assert creati[0]["natura_scadenza"] == "utente" and "testo unico" in creati[0]["fonte"]  # D-054
    pagina.get_by_role("button", name="Scadenzario").click()
    expect(pagina.get_by_text("Consegnare il bilancio iniziale")).to_be_visible()


def test_assistente_servizio_in_rete_avviso_privacy(pagina):
    prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "openai"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    pagina.get_by_label("Chiave API").fill("sk-prova-non-mostrare")
    pagina.get_by_role("button", name="Salva la chiave").click()
    expect(pagina.get_by_text(SOLO_SESSIONE)).to_be_visible()   # G60-02: qui non c'è un portachiavi sicuro
    assert "sk-prova-non-mostrare" not in pagina.content()
    assert pagina.get_by_label("Chiave API").input_value() == ""
    pagina.get_by_role("button", name="Invia la richiesta all'assistente").click()   # senza testo: spiega
    expect(pagina.get_by_text("Scrivi cosa vuoi chiedere all'assistente.")).to_be_visible()
    pagina.get_by_label("Cosa vuoi chiedere?").fill("Elenca le scadenze")
    pagina.get_by_role("button", name="Invia la richiesta all'assistente").click()
    dlg = pagina.get_by_role("dialog")
    expect(dlg).to_contain_text("Vengono inviati a OpenAI")
    foto(pagina, "10_avviso_privacy")
    dlg.get_by_role("button", name="Annulla").click()
    expect(dlg).to_have_count(0)


# ---------------------------------------------------------------- tutte le sezioni

def test_tutte_le_sezioni_senza_errori(pagina, tmp_path):
    cart = tmp_path / "scambio"
    cart.mkdir()
    pid = prepara(pagina, "tutor", cartella_scambio=str(cart))
    post(pagina, f"/api/percorsi/{pid}/ore", {"categoria": "peer_to_peer", "data": "2026-10-10", "ore": 3, "descrizione": "Osservazione"})
    post(pagina, f"/api/percorsi/{pid}/punti", {"domanda": "Entro quando il registro?", "a_chi_chiedere": "Dirigente"})
    pagina.request.post(f"{pagina.url_base}/api/percorsi/{pid}/documenti", headers=H,
                        multipart={"tipo": "ptof", "file": {"name": "ptof.txt", "mimeType": "text/plain", "buffer": b"Testo del PTOF."}})
    pagina.goto(pagina.url_base + "/")
    sezioni = [("Scadenzario", "Scadenzario 2026/27", "11_scadenzario"), ("Ore", "Ore di formazione", "12_ore"),
               ("Giorni di servizio", "Giorni di servizio", "13_giorni"), ("Documenti", "Documenti", "14_documenti"),
               ("Punti aperti", "Punti aperti", "15_punti_aperti"), ("Condivisione", "Condivisione con il collega", "16_condivisione"),
               ("Assistente AI", "Assistente AI", "17_assistente_spento"), ("Impostazioni", "Impostazioni", "18_impostazioni")]
    for voce, titolo, nome in sezioni:
        pagina.get_by_role("button", name=voce, exact=True).click()
        expect(pagina.get_by_role("heading", name=titolo, exact=True)).to_be_visible()
        foto(pagina, nome)
    # condivisione: il pulsante lavora e l'esito si vede
    pagina.get_by_role("button", name="Condivisione", exact=True).click()
    pagina.get_by_role("button", name="Sincronizza ora").click()
    expect(pagina.get_by_text("Il file del neoassunto non c'è ancora nella cartella di scambio")).to_be_visible()
    # G3-11 (audit giro 3): senza il file del collega né l'intestazione né «ultima lettura» dicono che c'è stata
    expect(pagina.locator("#indicatore-sync")).to_contain_text("il file del collega non c'è ancora")
    expect(pagina.locator("#indicatore-sync")).not_to_contain_text("sincronizzata")
    expect(pagina.get_by_text("mai (da quando il programma è aperto)")).to_be_visible()
    # impostazioni: chiusura del programma (in questo avvio è disponibile)
    pagina.get_by_role("button", name="Impostazioni", exact=True).click()
    expect(pagina.get_by_role("link", name="Esporta in Excel")).to_have_attribute("href", re.compile(r"/esporta/xlsx$"))
    with pagina.expect_download() as d:
        pagina.get_by_role("link", name="Esporta in Excel").click()
    assert d.value.suggested_filename.endswith(".xlsx")
    with pagina.expect_download() as d:
        pagina.get_by_role("link", name="Scarica il backup").click()
    assert d.value.suggested_filename.endswith(".json")


def test_condivisione_spenta_dichiarata(pagina):
    prepara(pagina, "tutor")
    pagina.goto(pagina.url_base + "/")
    expect(pagina.locator("#indicatore-sync")).to_contain_text("Condivisione spenta")
    pagina.get_by_role("button", name="Condivisione", exact=True).click()
    expect(pagina.get_by_text("La condivisione è spenta")).to_be_visible()
    expect(pagina.get_by_role("button", name="Sincronizza ora")).to_be_disabled()
    expect(pagina.get_by_text("Il pulsante si attiva quando indichi una cartella di scambio qui sotto.")).to_be_visible()


def test_g2_12_niente_testi_inglesi_dei_controlli_file(pagina):
    """G2-12 (audit giro 2): il controllo per scegliere un file mostra testi italiani dell'applicazione."""
    prepara(pagina, "tutor", completa=False)
    pagina.goto(pagina.url_base + "/")
    expect(pagina.get_by_text("Scegli il file…").first).to_be_visible()
    testo = pagina.inner_text("body")
    assert "Choose File" not in testo and "No file chosen" not in testo
    assert "Nessun file scelto" in testo


def test_g2_05_campo_deroga_solo_per_l_anno_pieno(pagina):
    """G2-05 (audit giro 2): il campo della deroga dipende dai percorsi dell'anno indicato, non di tutti gli anni."""
    prepara(pagina, "tutor")
    for _ in range(2):
        post(pagina, "/api/percorsi", {"anno_scolastico": "2026/27", "tipo_posto": "comune"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Nuovo percorso").first.click()
    pagina.get_by_role("button", name="Nuovo percorso").last.click()
    anno = pagina.get_by_label("Anno scolastico (AAAA/AA)")
    deroga = pagina.get_by_label("Motivazione della deroga")
    anno.fill("2026/27")
    expect(deroga).to_be_visible()
    anno.fill("2027/28")
    expect(deroga).to_be_hidden()


def test_g3_06_ripristino_dal_primo_avvio(pagina, tmp_path):
    """G3-06 (audit giro 3): il ripristino si fa dal primo avvio, l'unico stato in cui è consentito; in
    Impostazioni non c'è un pulsante destinato a essere rifiutato."""
    from tutorprova import dominio, esporta
    from tutorprova.db import Archivio
    altro = Archivio(tmp_path / "altro.sqlite3")          # l'archivio di "un altro computer"
    dominio.imposta_profilo(altro, "tutor", "Maria Rossi")
    p = dominio.crea_percorso(altro, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                               "nome_neoassunto": "Luca Bianchi"})
    for tipo in OBBLIGATORI:
        dominio.imposta_checklist(altro, p["id"], tipo, "non_disponibile", "da richiedere")
    dominio.completa_avvio(altro, p["id"])
    f = tmp_path / "backup.json"
    f.write_text(json.dumps(esporta.backup_json(altro), ensure_ascii=False), encoding="utf-8")
    altro.chiudi()
    pagina.goto(pagina.url_base + "/")
    expect(pagina.get_by_role("heading", name="1. Chi sei?")).to_be_visible()
    scheda = pagina.locator(".scheda", has_text="Oppure: ripristina un backup")
    scheda.locator("input[type=file]").set_input_files(str(f))
    scheda.get_by_role("button", name="Ripristina").click()
    expect(pagina.get_by_text("Tutor: Maria Rossi")).to_be_visible()     # fuori dal primo avvio, dati ripristinati
    pagina.get_by_role("button", name="Impostazioni").click()
    expect(pagina.get_by_text("trovi «Oppure: ripristina un backup»")).to_be_visible()
    expect(pagina.get_by_role("button", name="Ripristina")).to_have_count(0)


def test_g3_13_anno_corrente_da_settembre(pagina):
    """G3-13 (audit giro 3): ad agosto l'anno proposto è ancora quello in corso; da settembre il successivo."""
    for quando, atteso in (("2027-08-15T10:00:00", "2026/27"), ("2027-09-01T10:00:00", "2027/28")):
        pagina.clock.set_fixed_time(quando)
        pagina.goto(pagina.url_base + "/")
        assert pagina.evaluate("annoCorrente()") == atteso, quando


def test_g4_03_intestazione_sincronizzazione_parziale(pagina):
    """G4-03 (audit giro 4): una sincronizzazione con aggiornamenti in sospeso non si annuncia come riuscita."""
    pid = prepara(pagina, "tutor", cartella_scambio=str(Path(os.environ["TUTORPROVA_DATI"])))
    pagina.goto(pagina.url_base + "/")
    expect(pagina.locator("#indicatore-sync")).to_be_visible()
    testo = pagina.evaluate("""() => { S.syncPer[S.pid] = { ok: true, esito: "parziale", ora: new Date().toISOString() };
                                       return testoSync(); }""")
    assert "parziale" in testo and "in sospeso" in testo and "sincronizzata" not in testo
    assert pid


def test_g5_07_messaggio_sincronizzazione_parziale(pagina, tmp_path):
    """G5-07 (audit giro 5): dal pulsante «Sincronizza ora», con aggiornamenti in sospeso il messaggio transitorio dice
    «parziale» e non «Sincronizzato». Sul commit a45a825 diceva «Sincronizzato: 0 nuovi, 0 aggiornati.»."""
    cart = tmp_path / "scambio"
    cart.mkdir()
    pid = prepara(pagina, "tutor", cartella_scambio=str(cart))
    post(pagina, f"/api/percorsi/{pid}/sincronizza")                    # scrive il file del tutor
    n = Archivio(tmp_path / "neo_remoto.sqlite3")
    dominio.imposta_profilo(n, "neoassunto", "Neo")
    scambio.importa_percorso(n, cart, scambio.nome_file(pid, "tutor"))
    dominio.imposta_giorni_mese(n, "neoassunto", pid, "2026-09", 20, 10)
    scambio.scrivi(n, pid)
    n.chiudi()
    r = pagina.request.patch(pagina.url_base + f"/api/percorsi/{pid}", data={"anno_scolastico": "2027/28"}, headers=H)
    assert r.ok, r.text()
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Condivisione", exact=True).click()
    pagina.get_by_role("button", name="Sincronizza ora").click()
    msg = pagina.locator("#messaggi .msg").last
    expect(msg).to_contain_text("Sincronizzazione parziale: 1 aggiornamento del collega è in sospeso")
    expect(msg).to_have_class(re.compile(r"\bavviso\b"))
    expect(pagina.locator("#messaggi")).not_to_contain_text("Sincronizzato:")
    expect(pagina.get_by_text("in sospeso: il mese non appartiene").first).to_be_visible()
    # G6-06 (audit giro 6): anche il dettaglio della Condivisione dice «parziale», non «riuscita»
    esito = pagina.locator("dt", has_text="Esito dell'ultima sincronizzazione").locator("xpath=following-sibling::dd[1]")
    expect(esito).to_contain_text("parziale: 1 aggiornamento del collega è in sospeso")
    expect(esito).not_to_contain_text("riuscita")


def test_g6_06_dettaglio_sincronizzazione_senza_file_del_collega(pagina, tmp_path):
    """G6-06 (audit giro 6): senza il file del collega il dettaglio diceva «Esito dell'ultima sincronizzazione:
    riuscita» (visibile nella schermata 16), mentre in alto c'era «il file del collega non c'è ancora»."""
    cart = tmp_path / "scambio"
    cart.mkdir()
    prepara(pagina, "tutor", cartella_scambio=str(cart))
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Condivisione", exact=True).click()
    pagina.get_by_role("button", name="Sincronizza ora").click()
    esito = pagina.locator("dt", has_text="Esito dell'ultima sincronizzazione").locator("xpath=following-sibling::dd[1]")
    expect(esito).to_contain_text("in attesa del file del collega")
    expect(esito).not_to_contain_text("riuscita")


def test_g8_07_copia_non_riuscita_dichiarata(pagina):
    """G8-07 (audit giro 8): se né gli appunti né il metodo di riserva riescono a copiare, il programma lo dice e
    lascia il testo selezionato. Sul commit 9a46942 diceva comunque «Messaggio copiato negli appunti.»."""
    pid = prepara(pagina, "tutor")
    pagina.request.post(
        f"{pagina.url_base}/api/percorsi/{pid}/documenti", headers=H,
        multipart={"tipo": "decreto_nomina", "file": {"name": "decreto.txt", "mimeType": "text/plain",
                                                      "buffer": b"Il bilancio iniziale va consegnato entro il 31 ottobre."}})
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_privacy_ok": {"ponte": True}})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    pagina.get_by_label("decreto.txt", exact=False).check()
    pagina.get_by_role("button", name="Prepara messaggio").click()
    dlg = pagina.get_by_role("dialog")
    if dlg.count():
        dlg.get_by_role("button", name="Ho capito, continua").click()
    expect(pagina.locator("#messaggio-ponte")).to_have_value(re.compile("SCHEMA JSON"))
    pagina.evaluate("""() => {
        navigator.clipboard.writeText = () => Promise.reject(new Error("negato"));
        document.execCommand = () => false;
    }""")
    pagina.get_by_role("button", name="Copia", exact=True).click()
    msg = pagina.locator("#messaggi .msg").last
    expect(msg).to_contain_text("Copia automatica non riuscita")
    expect(pagina.locator("#messaggi")).not_to_contain_text("Messaggio copiato negli appunti.")


@pytest.mark.parametrize("testo,atteso", [
    ("01/01/0001", "0001-01-01"), ("01/01/0099", "0099-01-01"), ("01/01/0100", "0100-01-01"),
    ("01/01/0999", "0999-01-01"), ("29/02/0400", "0400-02-29"), ("31/12/9999", "9999-12-31"),
    ("01/01/2026", "2026-01-01"), ("29/02/0100", None), ("01/01/0000", None), ("31/02/2026", None)])
def test_g12_04_date_dell_interfaccia_come_il_dominio(pagina, testo, atteso):
    """G12-04 (audit giro 12): sul commit b90d4bf isoDaIt usava Date.UTC (anni 0–99 interpretati come 1900–1999) e non
    completava l'anno a quattro cifre («0100-01-01» diventava «100-01-01»). Ora gli stessi valori del dominio Python."""
    pagina.goto(pagina.url_base + "/")
    esito = pagina.evaluate("t => { try { return isoDaIt(t); } catch (e) { return null; } }", testo)
    assert esito == atteso
    if atteso:
        assert dominio._data(atteso, "data") == atteso


# ---------------------------------------------------------------- audit giro 23 (all'interfaccia, §4.1)

def _percorsi(pagina):
    return pagina.request.get(pagina.url_base + "/api/stato").json()["percorsi"]


def test_g23_01_indietro_dopo_la_creazione_non_duplica_il_percorso(pagina):
    """G23-01 (audit giro 23): sul commit 467b52c, dal passo 4 «Indietro» riportava al modulo di creazione e «Avanti»
    creava un secondo percorso (48 compiti). Ora il passo 3 corregge il percorso già creato: stesso identificativo,
    un percorso, 24 compiti, e niente ritorno alla scelta fra nuovo e ricevuto."""
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_label("Tutor", exact=True).check()
    pagina.get_by_label("Il tuo nome").fill("Maria Rossi")
    pagina.get_by_role("button", name="Avanti").click()
    pagina.get_by_role("button", name="Nuovo percorso", exact=True).click()
    pagina.get_by_label("Scuola", exact=True).fill("IISS di Prova")
    pagina.get_by_label("Nome del neoassunto").fill("Luca Bianchi")
    pagina.get_by_role("button", name="Avanti").click()
    expect(pagina.get_by_role("heading", name="4. Cartella di scambio con il collega")).to_be_visible()
    prima = _percorsi(pagina)
    assert len(prima) == 1
    # la sequenza del revisore: Indietro, Avanti
    pagina.get_by_role("button", name="Indietro", exact=True).click()
    expect(pagina.get_by_role("heading", name="3. Dati del percorso")).to_be_visible()
    pagina.get_by_role("button", name="Avanti").click()
    expect(pagina.get_by_role("heading", name="4. Cartella di scambio con il collega")).to_be_visible()
    assert [p["id"] for p in _percorsi(pagina)] == [prima[0]["id"]]
    # e il passo 3 corregge il percorso creato
    pagina.get_by_role("button", name="Indietro", exact=True).click()
    expect(pagina.get_by_role("heading", name="3. Dati del percorso")).to_be_visible()
    expect(pagina.locator("#percorso-gia-creato")).to_be_visible()
    expect(pagina.get_by_label("Scuola", exact=True)).to_have_value("IISS di Prova")
    expect(pagina.get_by_label("Nome del neoassunto")).to_have_value("Luca Bianchi")
    expect(pagina.get_by_role("button", name="Indietro", exact=True)).to_have_count(0)
    pagina.get_by_label("Scuola", exact=True).fill("IISS corretto")
    pagina.get_by_role("button", name="Avanti").click()
    expect(pagina.get_by_role("heading", name="4. Cartella di scambio con il collega")).to_be_visible()
    dopo = _percorsi(pagina)
    assert [p["id"] for p in dopo] == [prima[0]["id"]]
    assert dopo[0]["scuola"] == "IISS corretto"
    assert len(compiti(pagina, dopo[0]["id"])) == len(mn.COMPITI)


def test_g23_01_indietro_dopo_un_riavvio(pagina):
    """G23-01, stessa forma (§4.2): ripreso il primo avvio dopo un riavvio (passo 5), tornando al passo 3 il neoassunto
    corregge il suo percorso; sul commit 467b52c «Avanti» tentava di crearne un secondo (rifiutato: un solo percorso)."""
    prepara(pagina, "neoassunto", completa=False)
    pagina.goto(pagina.url_base + "/")
    expect(pagina.get_by_role("heading", name="5. Documenti della scuola")).to_be_visible()
    pid = _percorsi(pagina)[0]["id"]
    pagina.get_by_role("button", name="Indietro", exact=True).click()
    expect(pagina.get_by_role("heading", name="4. Cartella di scambio con il collega")).to_be_visible()
    pagina.get_by_role("button", name="Indietro", exact=True).click()
    expect(pagina.get_by_role("heading", name="3. Dati del percorso")).to_be_visible()
    pagina.get_by_role("button", name="Avanti").click()
    expect(pagina.get_by_role("alert")).to_be_hidden()
    expect(pagina.get_by_role("heading", name="4. Cartella di scambio con il collega")).to_be_visible()
    assert [p["id"] for p in _percorsi(pagina)] == [pid]
    pagina.get_by_role("button", name="Indietro", exact=True).click()
    expect(pagina.get_by_label("Nome del tutor")).to_have_value("Tutor P")


def test_g23_01_doppio_invio_del_passo_3(pagina):
    """G23-01, stessa forma (§4.2): due invii ravvicinati del modulo del passo 3 (doppio clic) creano un solo
    percorso."""
    post(pagina, "/api/profilo", {"ruolo": "tutor", "nome": "Maria Rossi"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Nuovo percorso", exact=True).click()
    expect(pagina.get_by_role("heading", name="3. Dati del percorso")).to_be_visible()
    pagina.evaluate("() => { const f = document.querySelector('form.scheda'); f.requestSubmit(); f.requestSubmit(); }")
    expect(pagina.get_by_role("heading", name="4. Cartella di scambio con il collega")).to_be_visible()
    pagina.wait_for_load_state("networkidle")
    assert len(_percorsi(pagina)) == 1


_SYNC_CONTROLLATA = """async ([a, b, stessa]) => {
    const originale = api;
    const sospese = [];
    window.api = (metodo, url, corpo) => {
        if (url.endsWith("/sincronizza")) {
            if (url.includes(a) && sospese.length === 0) return new Promise(r => sospese.push(r));
            return Promise.resolve({ ultima: { ok: true, esito: "assente", ora: "2026-12-01T10:00:00Z" } });
        }
        return originale(metodo, url, corpo);
    };
    try {
        S.pid = a;
        const lenta = sincronizza(false);          // richiesta di A, la cui risposta arriverà per ultima
        S.pid = stessa ? a : b;
        await sincronizza(false);                  // richiesta successiva (di B, o ancora di A), risposta subito
        const prima = testoSync();
        sospese[0]({ ultima: { ok: true, esito: "applicato", ora: "2026-12-01T10:00:01Z" } });
        await lenta;
        return [prima, testoSync()];
    } finally { window.api = originale; }
}"""


@pytest.mark.parametrize("stessa", [False, True], ids=["altro_percorso", "stesso_percorso"])
def test_g23_02_risposta_tardiva_della_sincronizzazione(pagina, tmp_path, stessa):
    """G23-02 (audit giro 23): sul commit 467b52c l'esito della sincronizzazione era uno solo per tutti i percorsi: la
    risposta tardiva del percorso A («sincronizzata») compariva sul percorso B (file del collega assente). Stessa forma
    (§4.2) sullo stesso percorso: una risposta più vecchia sovrascriveva una più recente."""
    cart = tmp_path / "scambio"
    cart.mkdir()
    a = prepara(pagina, "tutor", cartella_scambio=str(cart))
    b = post(pagina, "/api/percorsi", {"anno_scolastico": "2026/27", "tipo_posto": "comune", "nome_tutor": "Tutor P",
                                        "nome_neoassunto": "Altro", "cartella_scambio": str(cart)})["id"]
    for t in OBBLIGATORI:
        post(pagina, f"/api/percorsi/{b}/checklist", {"tipo": t, "esito": "non_pertinente", "nota": "preparazione"})
    post(pagina, f"/api/percorsi/{b}/avvio-completato")
    pagina.goto(pagina.url_base + "/")
    expect(pagina.locator("#indicatore-sync")).to_be_visible()
    prima, dopo = pagina.evaluate(_SYNC_CONTROLLATA, [a, b, stessa])
    assert "non c'è ancora" in prima
    assert dopo == prima, (prima, dopo)


# ---------------------------------------------------------------- audit giro 24 (all'interfaccia, §4.1)

_VISTA_LENTA = """async ([pid_lento, pid_dopo, vista_dopo]) => {
    const originale = api;
    let rilascia;
    window.api = (metodo, url, corpo) => {
        if (metodo === "GET" && url === `/api/percorsi/${pid_lento}/compiti` && !rilascia)
            return new Promise(r => { rilascia = () => originale(metodo, url, corpo).then(r); });
        return originale(metodo, url, corpo);
    };
    const attendi = ms => new Promise(r => setTimeout(r, ms));
    try {
        S.pid = pid_lento; S.vista = "scadenzario"; disegna();   // la risposta dei compiti di A tarda
        await attendi(100);
        // l'utente passa a B (selettore del percorso: disegna) o a un'altra vista (menu: mostraVista)
        if (pid_dopo !== pid_lento) { S.pid = pid_dopo; S.vista = vista_dopo; disegna(); }
        else { S.vista = vista_dopo; mostraVista(); }
        await attendi(800);
        rilascia();                                                 // arriva la risposta vecchia
        await attendi(800);
        return document.querySelector("#contenuto h2").textContent;
    } finally { window.api = originale; }
}"""


def _due_percorsi_tutor(pagina):
    a = prepara(pagina, "tutor")
    b = post(pagina, "/api/percorsi", {"anno_scolastico": "2026/27", "tipo_posto": "comune", "nome_tutor": "Tutor P",
                                        "nome_neoassunto": "Secondo", "scuola": "Seconda"})["id"]
    for t in OBBLIGATORI:
        post(pagina, f"/api/percorsi/{b}/checklist", {"tipo": t, "esito": "non_pertinente", "nota": "preparazione"})
    post(pagina, f"/api/percorsi/{b}/avvio-completato")
    # un compito solo di B, per riconoscere le righe
    post(pagina, f"/api/percorsi/{b}/compiti", {"titolo": "Solo del percorso B", "fase": "avvio", "proprietario": "tutor"})
    return a, b


def test_g24_01_risposta_tardiva_di_un_altro_percorso(pagina):
    """G24-01 (audit giro 24): sul commit 6e29949 la risposta tardiva dei compiti del percorso A sostituiva la vista
    del percorso B (e la raccolta globale dei compiti usata dai filtri): con B selezionato si vedevano e si potevano
    cambiare i compiti di A. Ora la risposta vecchia si scarta."""
    a, b = _due_percorsi_tutor(pagina)
    pagina.goto(pagina.url_base + "/")
    expect(pagina.locator("#contenuto h2")).to_be_visible()
    pagina.evaluate(_VISTA_LENTA, [a, b, "scadenzario"])
    ids_b = {c["id"] for c in compiti(pagina, b)}
    righe = pagina.locator("#contenuto tbody tr").evaluate_all("rs => rs.map(r => r.dataset.id)")
    assert righe and set(righe) <= ids_b, "righe di un altro percorso nella vista di B"
    pagina.get_by_label("Da fare", exact=True).check()          # i filtri lavorano sui compiti della vista
    righe = pagina.locator("#contenuto tbody tr").evaluate_all("rs => rs.map(r => r.dataset.id)")
    assert set(righe) <= ids_b
    expect(pagina.get_by_text("Solo del percorso B")).to_be_visible()


def test_g24_01_risposta_tardiva_di_un_altra_vista(pagina):
    """G24-01: passati alla vista Ore mentre lo scadenzario caricava, la risposta tardiva non rimette lo
    scadenzario."""
    a, b = _due_percorsi_tutor(pagina)
    pagina.goto(pagina.url_base + "/")
    expect(pagina.locator("#contenuto h2")).to_be_visible()
    titolo = pagina.evaluate(_VISTA_LENTA, [a, a, "ore"])
    assert titolo == "Ore di formazione", titolo


def test_g24_02_salta_spegne_davvero_la_condivisione(pagina, tmp_path):
    """G24-02 (audit giro 24): sul commit 6e29949, salvata una cartella al passo 4 e tornati indietro dal passo 5,
    «Salta: la condivisione resta spenta» lasciava la cartella salvata (la sincronizzazione continuava). Ora la toglie."""
    cart = tmp_path / "scambio"
    cart.mkdir()
    post(pagina, "/api/profilo", {"ruolo": "tutor", "nome": "Maria Rossi"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Nuovo percorso", exact=True).click()
    pagina.get_by_label("Nome del neoassunto").fill("Luca")
    pagina.get_by_role("button", name="Avanti").click()
    pagina.get_by_label("Cartella di scambio").fill(str(cart))
    pagina.get_by_role("button", name="Verifica").click()
    pagina.get_by_role("button", name="Avanti").click()
    expect(pagina.get_by_role("heading", name="5. Documenti della scuola")).to_be_visible()
    assert _percorsi(pagina)[0]["cartella_scambio"] == str(cart)
    pagina.get_by_role("button", name="Indietro", exact=True).click()
    pagina.get_by_role("button", name="Salta: la condivisione resta spenta").click()
    expect(pagina.get_by_role("heading", name="5. Documenti della scuola")).to_be_visible()
    assert not _percorsi(pagina)[0]["cartella_scambio"]
    # e tornando al passo 4 con una cartella salvata, la cartella si vede
    pagina.get_by_role("button", name="Indietro", exact=True).click()
    pagina.get_by_label("Cartella di scambio").fill(str(cart))
    pagina.get_by_role("button", name="Verifica").click()
    pagina.get_by_role("button", name="Avanti").click()
    expect(pagina.get_by_role("heading", name="5. Documenti della scuola")).to_be_visible()
    pagina.get_by_role("button", name="Indietro", exact=True).click()
    expect(pagina.get_by_label("Cartella di scambio")).to_have_value(str(cart))


def test_g24_03_motivazione_della_deroga_cambiando_anno(pagina):
    """G24-03 (audit giro 24): sul commit 6e29949, correggendo l'anno del percorso appena creato verso un anno con già
    tre neoassunti, il campo della motivazione restava nascosto e il programma rifiutava chiedendo proprio la
    motivazione. Ora il campo compare e la correzione riesce."""
    for i in range(3):
        pid = prepara(pagina, "tutor", nome_neoassunto=f"Neo {i}")
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Nuovo percorso").first.click()
    pagina.get_by_role("button", name="Nuovo percorso", exact=True).last.click()
    pagina.get_by_label("Anno scolastico (AAAA/AA)").fill("2025/26")
    pagina.get_by_label("Nome del neoassunto").fill("Quarto")
    pagina.get_by_role("button", name="Avanti").click()
    expect(pagina.get_by_role("heading", name="4. Cartella di scambio con il collega")).to_be_visible()
    pagina.get_by_role("button", name="Indietro", exact=True).click()
    pagina.get_by_label("Anno scolastico (AAAA/AA)").fill("2026/27")
    campo_deroga = pagina.get_by_label("Motivazione della deroga")
    expect(campo_deroga).to_be_visible()
    campo_deroga.fill("Assegnazione motivata della scuola")
    pagina.get_by_role("button", name="Avanti").click()
    expect(pagina.get_by_role("heading", name="4. Cartella di scambio con il collega")).to_be_visible()
    quarto = next(p for p in _percorsi(pagina) if p["nome_neoassunto"] == "Quarto")
    assert quarto["anno_scolastico"] == "2026/27"
    assert quarto["motivazione_deroga"] == "Assegnazione motivata della scuola"
    assert pid


def test_g24_04_percorso_ricevuto_dopo_un_riavvio(pagina, tmp_path):
    """G24-04 (audit giro 24): sul commit 6e29949, importato un percorso dal collega e ricaricata la pagina al passo 5,
    «Indietro» ricompariva (la scelta «ricevuto» era solo nella pagina) e portava ai passi che modificano i dati del
    percorso, che il dominio rifiuta. Ora la regola viene dal percorso salvato."""
    cart = tmp_path / "scambio"
    cart.mkdir()
    a = Archivio(tmp_path / "tutor_remoto.sqlite3")
    dominio.imposta_profilo(a, "tutor", "Tutor Remoto")
    perc = dominio.crea_percorso(a, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                              "nome_tutor": "Tutor Remoto", "nome_neoassunto": "Io",
                                              "cartella_scambio": str(cart)})
    scambio.scrivi(a, perc["id"])
    a.chiudi()
    post(pagina, "/api/profilo", {"ruolo": "neoassunto", "nome": "Io"})
    post(pagina, "/api/scambio/importa", {"cartella": str(cart)})
    pagina.goto(pagina.url_base + "/")
    expect(pagina.get_by_role("heading", name="5. Documenti della scuola")).to_be_visible()
    expect(pagina.get_by_role("button", name="Indietro", exact=True)).to_have_count(0)


def test_g24_05_mesi_di_un_anno_sotto_il_1000(pagina):
    """G24-05 (audit giro 24): sul commit 6e29949 la scelta del mese per l'anno 0099/00 dava «99-09», che il dominio
    rifiuta; ora l'anno ha sempre quattro cifre («0099-09») e il mese si registra."""
    prepara(pagina, "neoassunto", anno_scolastico="0099/00", data_presa_servizio=None)
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Giorni di servizio").click()
    mese = pagina.get_by_role("combobox", name="Mese")
    expect(mese).to_have_value("0099-09")
    pagina.get_by_label("Giorni di servizio", exact=True).fill("10")
    pagina.get_by_label("Di cui giorni di attività didattica").fill("5")
    pagina.get_by_role("button", name="Salva il mese").click()
    expect(pagina.get_by_text("Mese registrato.")).to_be_visible()


# ---------------------------------------------------------------- audit giro 25 (all'interfaccia, §4.1)

_TRATTIENI_VERIFICA = """() => {
    const originale = api;
    window.__originaleApi = originale;
    window.api = (metodo, url, corpo) => {
        if (url === "/api/verifica-cartella" && !window.__rilascia)
            return new Promise(r => { window.__rilascia = () => originale(metodo, url, corpo).then(r); });
        return originale(metodo, url, corpo);
    };
}"""
_RILASCIA = """async () => {
    window.__rilascia();
    await new Promise(r => setTimeout(r, 1000));
    window.api = window.__originaleApi;
}"""


def test_g25_01_salva_cartella_dopo_cambio_di_percorso(pagina, tmp_path):
    """G25-01 (audit giro 25): sul commit a7889c0, in Condivisione, «Salva la cartella» leggeva il percorso dopo la
    verifica: cambiato percorso durante la verifica, la cartella scelta per A veniva salvata in B (e la sincronizzazione
    di B partiva verso la cartella del collega di A). Ora il salvataggio si annulla e nessun percorso cambia."""
    cart_a, cart_b = tmp_path / "scambio_A", tmp_path / "scambio_B"
    cart_a.mkdir()
    cart_b.mkdir()
    a = prepara(pagina, "tutor")
    b = post(pagina, "/api/percorsi", {"anno_scolastico": "2026/27", "tipo_posto": "comune", "nome_tutor": "Tutor P",
                                        "nome_neoassunto": "Secondo", "cartella_scambio": str(cart_b)})["id"]
    for t in OBBLIGATORI:
        post(pagina, f"/api/percorsi/{b}/checklist", {"tipo": t, "esito": "non_pertinente", "nota": "preparazione"})
    post(pagina, f"/api/percorsi/{b}/avvio-completato")
    pagina.goto(pagina.url_base + "/")
    expect(pagina.locator("#contenuto h2")).to_be_visible()   # stato caricato (su Windows la prima risposta tarda)
    pagina.evaluate(f"() => {{ S.pid = {json.dumps(a)}; disegna(); }}")
    pagina.get_by_role("button", name="Condivisione").click()
    pagina.get_by_label("Cartella di scambio").fill(str(cart_a))
    pagina.evaluate(_TRATTIENI_VERIFICA)
    pagina.get_by_role("button", name="Salva la cartella").click()
    pagina.evaluate(f"() => {{ S.pid = {json.dumps(b)}; disegna(); }}")   # l'utente passa al percorso B
    pagina.evaluate(_RILASCIA)
    per_id = {p["id"]: p for p in _percorsi(pagina)}
    assert per_id[b]["cartella_scambio"] == str(cart_b), "cartella di A salvata nel percorso B"
    assert not per_id[a]["cartella_scambio"]


def test_g25_02_avanti_solo_per_la_cartella_verificata(pagina, tmp_path):
    """G25-02 (audit giro 25): sul commit a7889c0, al passo 4, una verifica ancora in corso di una cartella valida
    riabilitava «Avanti» dopo che il campo era stato cambiato: si salvava una cartella mai verificata. Ora la risposta
    vecchia non conta e «Avanti» resta disabilitato."""
    valida = tmp_path / "valida"
    valida.mkdir()
    post(pagina, "/api/profilo", {"ruolo": "tutor", "nome": "Maria Rossi"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Nuovo percorso", exact=True).click()
    pagina.get_by_label("Nome del neoassunto").fill("Luca")
    pagina.get_by_role("button", name="Avanti").click()
    expect(pagina.get_by_role("heading", name="4. Cartella di scambio con il collega")).to_be_visible()
    pagina.get_by_label("Cartella di scambio").fill(str(valida))
    pagina.evaluate(_TRATTIENI_VERIFICA)
    pagina.get_by_role("button", name="Verifica").click()
    pagina.get_by_label("Cartella di scambio").fill(str(tmp_path / "inesistente"))   # cambiata durante la verifica
    pagina.evaluate(_RILASCIA)
    avanti = pagina.get_by_role("button", name="Avanti")
    expect(avanti).to_be_disabled()
    pagina.evaluate("() => [...document.querySelectorAll('button')].find(b => b.textContent === 'Avanti').click()")
    pagina.wait_for_timeout(500)
    assert not _percorsi(pagina)[0]["cartella_scambio"]


# ---------------------------------------------------------------- audit giro 26 (all'interfaccia, §4.1)

def _vai_alle_ore(pagina, **extra):
    pid = prepara(pagina, "tutor", **extra)
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Ore").click()
    expect(pagina.get_by_role("heading", name="Ore di formazione")).to_be_visible()
    return pid


def test_g26_01_verifiche_in_ordine_inverso(pagina, tmp_path):
    """G26-01 (audit giro 26): sul commit 9ea4f9c, al passo 4, la risposta tardiva della verifica di una cartella
    precedente disabilitava «Avanti» già abilitato dalla verifica, più recente, della cartella attuale. Ora lo stato
    del pulsante dipende dalla cartella verificata."""
    prima, seconda = tmp_path / "prima", tmp_path / "seconda"
    prima.mkdir()
    seconda.mkdir()
    post(pagina, "/api/profilo", {"ruolo": "tutor", "nome": "Maria Rossi"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Nuovo percorso", exact=True).click()
    pagina.get_by_label("Nome del neoassunto").fill("Luca")
    pagina.get_by_role("button", name="Avanti").click()
    expect(pagina.get_by_role("heading", name="4. Cartella di scambio con il collega")).to_be_visible()
    pagina.evaluate("""() => {
        const originale = api; window.__originaleApi = originale; window.__sospese = [];
        window.api = (metodo, url, corpo) => url === "/api/verifica-cartella"
            ? new Promise(r => window.__sospese.push(() => originale(metodo, url, corpo).then(r)))
            : originale(metodo, url, corpo);
    }""")
    pagina.get_by_label("Cartella di scambio").fill(str(prima))
    pagina.get_by_role("button", name="Verifica").click()
    pagina.get_by_label("Cartella di scambio").fill(str(seconda))
    pagina.get_by_role("button", name="Verifica").click()
    pagina.evaluate("""async () => {
        const attendi = ms => new Promise(r => setTimeout(r, ms));
        window.__sospese[1](); await attendi(600);      // prima la risposta della verifica più recente
        window.__sospese[0](); await attendi(600);      // poi quella superata
        window.api = window.__originaleApi;
    }""")
    expect(pagina.get_by_role("button", name="Avanti")).to_be_enabled()


def test_g26_02_doppio_invio_registra_una_sola_attivita(pagina):
    """G26-02 (audit giro 26): sul commit 9ea4f9c un doppio invio del modulo delle ore registrava due attività: 6 ore
    peer to peer diventavano 12 e la soglia risultava raggiunta. Ora la stessa scrittura già in corso non riparte."""
    pid = _vai_alle_ore(pagina)
    pagina.get_by_label("Categoria").select_option("peer_to_peer")
    pagina.get_by_label("Data", exact=True).fill("01/10/2026")
    pagina.get_by_label("Ore (massimo 12)").fill("6")
    pagina.get_by_label("Descrizione").fill("Osservazione")
    pagina.evaluate("() => { const f = document.querySelector('#contenuto form'); f.requestSubmit(); f.requestSubmit(); }")
    expect(pagina.get_by_text("Attività registrata.").first).to_be_visible()
    pagina.wait_for_load_state("networkidle")
    d = pagina.request.get(f"{pagina.url_base}/api/percorsi/{pid}/ore").json()
    assert len(d["attivita"]) == 1, d["attivita"]
    peer = next(c for c in d["contatore"]["categorie"] if c["categoria"] == "peer_to_peer")
    assert peer["ore"] == 6 and peer["sotto_soglia"] is True


def test_g26_03_sincronizzazione_automatica_non_cancella_la_compilazione(pagina, tmp_path):
    """G26-03 (audit giro 26): sul commit 9ea4f9c una sincronizzazione automatica con aggiornamenti del collega
    ricostruiva la vista Ore e cancellava senza avviso i dati che l'utente stava scrivendo. Ora restano, e un
    messaggio dice che gli aggiornamenti si vedranno dopo."""
    cart = tmp_path / "scambio"
    cart.mkdir()
    _vai_alle_ore(pagina, cartella_scambio=str(cart))
    pagina.get_by_label("Data", exact=True).fill("01/10/2026")
    pagina.get_by_label("Ore (massimo 12)").fill("6")
    pagina.get_by_label("Descrizione").fill("Descrizione non salvata")
    pagina.evaluate("""async () => {
        const originale = api;
        window.api = (metodo, url, corpo) => url.endsWith("/sincronizza")
            ? Promise.resolve({ inseriti: 1, aggiornati: 0, ultima: { ok: true, esito: "applicato", ora: new Date().toISOString() } })
            : originale(metodo, url, corpo);
        try { await sincronizza(false); await new Promise(r => setTimeout(r, 800)); } finally { window.api = originale; }
    }""")
    expect(pagina.get_by_label("Descrizione")).to_have_value("Descrizione non salvata")
    expect(pagina.get_by_label("Ore (massimo 12)")).to_have_value("6")
    expect(pagina.get_by_text("Sono arrivati aggiornamenti del collega")).to_be_visible()


# ---------------------------------------------------------------- audit giro 27 (all'interfaccia, §4.1)

def test_g27_01_file_diversi_con_metadati_uguali_si_caricano_entrambi(pagina):
    """G27-01 (audit giro 27): sul commit 8fa039c due file diversi con nome, dimensione e data uguali, caricati
    mentre il primo era in corso, venivano accorpati: il secondo riceveva la risposta del primo e non arrivava mai al
    programma. Ora un file conta per identità, non per metadati."""
    pid = prepara(pagina, "tutor")
    pagina.goto(pagina.url_base + "/")
    expect(pagina.get_by_role("heading", name="Scadenzario")).to_be_visible()
    n = pagina.evaluate("""async (pid) => {
        const crea = testo => { const fd = new FormData(); fd.append("tipo", "circolare_altro");
            fd.append("file", new File([testo], "verbale.txt", { type: "text/plain", lastModified: 1700000000000 })); return fd; };
        const [a, b] = await Promise.all([api("POST", `/api/percorsi/${pid}/documenti`, crea("AAAA")),
                                          api("POST", `/api/percorsi/${pid}/documenti`, crea("BBBB"))]);
        return [a.id, b.id];
    }""", pid)
    assert n[0] != n[1], n
    docs = pagina.request.get(f"{pagina.url_base}/api/percorsi/{pid}/documenti").json()
    assert len(docs) == 2, docs


def test_g27_02_risposta_a_un_punto_resiste_alla_sincronizzazione(pagina, tmp_path):
    """G27-02 (audit giro 27): sul commit 8fa039c la risposta che si stava scrivendo a un punto aperto (campo fuori da
    un modulo) veniva cancellata dalla sincronizzazione automatica. Ora ogni campo modificato della vista conta."""
    cart = tmp_path / "scambio"
    cart.mkdir()
    pid = prepara(pagina, "tutor", cartella_scambio=str(cart))
    post(pagina, f"/api/percorsi/{pid}/punti", {"domanda": "Quando è il comitato?", "cosa_dicono_documenti": "", "a_chi_chiedere": "dirigente"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Punti aperti").click()
    campo = pagina.get_by_label("Risposta a «Quando è il comitato?»")
    campo.fill("Il 20 giugno, lo dice la circolare")
    pagina.evaluate("""async () => {
        const originale = api;
        window.api = (metodo, url, corpo) => url.endsWith("/sincronizza")
            ? Promise.resolve({ inseriti: 1, aggiornati: 0, ultima: { ok: true, esito: "applicato", ora: new Date().toISOString() } })
            : originale(metodo, url, corpo);
        try { await sincronizza(false); await new Promise(r => setTimeout(r, 800)); } finally { window.api = originale; }
    }""")
    expect(campo).to_have_value("Il 20 giugno, lo dice la circolare")
    expect(pagina.get_by_text("Sono arrivati aggiornamenti del collega")).to_be_visible()


def _trattieni_api(pagina, frammento):
    pagina.evaluate("""(frammento) => {
        const originale = api; window.__originaleApi = originale; window.__sospese = [];
        window.api = (metodo, url, corpo) => metodo !== "GET" && url.includes(frammento)
            ? new Promise((ok, ko) => window.__sospese.push(() => originale(metodo, url, corpo).then(ok, ko)))
            : originale(metodo, url, corpo);
    }""", frammento)


def _rilascia_api(pagina):
    pagina.evaluate("""async () => {
        window.__sospese.forEach(f => f()); await new Promise(r => setTimeout(r, 1000));
        window.api = window.__originaleApi;
    }""")


def test_g27_03_scrittura_tardiva_non_cancella_la_bozza_in_un_altro_percorso(pagina):
    """G27-03 (audit giro 27): sul commit 8fa039c la risposta tardiva di una scrittura avviata nel percorso A
    ricostruiva la vista aperta nel percorso B e cancellava ciò che l'utente vi stava scrivendo. Ora la vista si
    ricostruisce solo se è ancora quella da cui è partita la scrittura."""
    prepara(pagina, "tutor")
    pid_b = post(pagina, "/api/percorsi", {"anno_scolastico": "2026/27", "tipo_posto": "sostegno", "data_presa_servizio": "2026-09-01",
                                           "nome_tutor": "Tutor P", "nome_neoassunto": "Neo B"})["id"]
    for t in OBBLIGATORI:
        post(pagina, f"/api/percorsi/{pid_b}/checklist", {"tipo": t, "esito": "non_pertinente", "nota": "preparazione del test"})
    post(pagina, f"/api/percorsi/{pid_b}/avvio-completato")
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Ore").click()
    expect(pagina.get_by_role("heading", name="Ore di formazione")).to_be_visible()
    pid_a = pagina.evaluate("() => S.pid")
    pagina.get_by_label("Data", exact=True).fill("01/10/2026")
    pagina.get_by_label("Ore (massimo 12)").fill("2")
    pagina.get_by_label("Descrizione").fill("Nel percorso A")
    _trattieni_api(pagina, "/ore")
    pagina.get_by_role("button", name="Registra").click()
    altro = next(p["id"] for p in _percorsi(pagina) if p["id"] != pid_a)
    pagina.get_by_label("Percorso").select_option(altro)
    pagina.get_by_role("button", name="Ore").click()
    expect(pagina.get_by_role("heading", name="Ore di formazione")).to_be_visible()
    pagina.get_by_label("Descrizione").fill("Bozza nel percorso B")
    _rilascia_api(pagina)
    expect(pagina.get_by_label("Descrizione")).to_have_value("Bozza nel percorso B")


def test_g27_03_scrittura_non_cancella_la_risposta_in_un_altro_punto(pagina):
    """G27-03, stessa classe nella stessa vista: sul commit 8fa039c aggiungere un punto aperto ricostruiva la vista e
    cancellava la risposta che si stava scrivendo a un altro punto. Ora la vista resta e il modulo salvato si svuota."""
    pid = prepara(pagina, "tutor")
    post(pagina, f"/api/percorsi/{pid}/punti", {"domanda": "Primo punto", "cosa_dicono_documenti": "", "a_chi_chiedere": ""})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Punti aperti").click()
    pagina.get_by_label("Risposta a «Primo punto»").fill("Risposta non ancora salvata")
    pagina.get_by_label("Domanda").fill("Secondo punto")
    pagina.get_by_role("button", name="Aggiungi").click()
    expect(pagina.get_by_text("Salvataggio completato.")).to_be_visible()
    expect(pagina.get_by_label("Risposta a «Primo punto»")).to_have_value("Risposta non ancora salvata")
    expect(pagina.get_by_label("Domanda")).to_have_value("")
    punti = pagina.request.get(f"{pagina.url_base}/api/percorsi/{pid}/punti").json()
    assert [p["domanda"] for p in punti].count("Secondo punto") == 1, punti


def test_g27_04_seconda_sincronizzazione_parte_davvero(pagina, tmp_path):
    """G27-04 (audit giro 27): sul commit 8fa039c una sincronizzazione chiesta mentre la precedente era in corso (per
    esempio subito dopo il cambio della cartella) veniva accorpata alla prima e non raggiungeva mai il programma. Ora
    le richieste senza contenuto non si accorpano."""
    cart = tmp_path / "scambio"
    cart.mkdir()
    prepara(pagina, "tutor", cartella_scambio=str(cart))
    arrivate = []

    def lenta(route):
        arrivate.append(route.request.url)
        route.continue_()

    pagina.goto(pagina.url_base + "/")
    expect(pagina.get_by_role("heading", name="Scadenzario")).to_be_visible()
    pagina.wait_for_load_state("networkidle")
    arrivate.clear()
    pagina.route("**/sincronizza", lenta)
    pagina.evaluate("async () => { await Promise.all([sincronizza(true), sincronizza(true)]); }")
    assert len(arrivate) == 2, arrivate


def test_g27_03_checklist_salva_una_voce_senza_cancellare_le_altre(pagina):
    """G27-03, stessa forma trovata dall'autore (§4.2): sul commit 8fa039c salvare una voce della checklist
    ridisegnava tutte le voci e cancellava ciò che si stava scrivendo in un'altra. Ora si ridisegna solo la voce
    salvata."""
    prepara(pagina, "tutor")
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Documenti").click()
    expect(pagina.locator("#chi-decreto_nomina")).to_be_visible()
    pagina.locator("#chi-decreto_nomina").fill("segreteria, da chiedere lunedì")
    pagina.locator("#chi-ptof").fill("già pubblicato sul sito")
    pagina.locator('fieldset[data-tipo="ptof"]').get_by_role("button", name="Non pertinente").click()
    expect(pagina.locator('fieldset[data-tipo="ptof"]').get_by_text("Segnato come non pertinente: già pubblicato sul sito")).to_be_visible()
    expect(pagina.locator("#chi-decreto_nomina")).to_have_value("segreteria, da chiedere lunedì")


# ---------------------------------------------------------------- audit giro 28 (all'interfaccia, §4.1)

def _scrivi_durante_attesa(campo, testo):
    """Prova a scrivere in un campo mentre la scrittura precedente è ancora in corso. Restituisce False se il campo
    non accetta testo (disabilitato), True se il testo è stato scritto."""
    try:
        campo.fill(testo, timeout=1500)
        return True
    except PlaywrightTimeout:
        return False


def _punto_json(domanda):
    risposta = {"piano": [], "punti_aperti": [{"domanda": domanda, "cosa_dicono_documenti": "", "a_chi_chiedere": "DS"}]}
    return "```json\n" + json.dumps(risposta) + "\n```"


def test_g28_01_checklist_testo_scritto_dopo_il_clic_non_si_perde(pagina):
    """G28-01 (audit giro 28): sul commit congelato, nella stessa voce della checklist, il motivo scritto dopo il
    clic su «Segna non disponibile» veniva sostituito da quello inviato quando arrivava la risposta. Ora, finché la
    scrittura è in corso, la voce non accetta modifiche; quello che si riesce a scrivere non si perde."""
    prepara(pagina, "tutor")
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Documenti").click()
    campo = pagina.locator("#chi-ptof")
    campo.fill("prima")
    _trattieni_api(pagina, "/checklist")
    pagina.locator('fieldset[data-tipo="ptof"]').get_by_role("button", name="Segna non disponibile").click()
    scritto = _scrivi_durante_attesa(campo, "seconda")
    if not scritto:
        expect(campo).to_be_disabled()
    _rilascia_api(pagina)
    if scritto:
        expect(pagina.locator("#chi-ptof")).to_have_value("seconda")
    expect(pagina.locator('fieldset[data-tipo="ptof"]').get_by_text("Non disponibile — da richiedere a prima")).to_be_visible()


def test_g28_02_chiave_scritta_dopo_il_clic_non_si_perde(pagina):
    """G28-02a (audit giro 28): sul commit congelato una chiave API scritta mentre il salvataggio della precedente era
    in corso veniva cancellata, e il messaggio diceva che il testo non era stato toccato."""
    prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "openai"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    campo = pagina.get_by_label("Chiave API")
    campo.fill("prima-chiave-di-prova")
    _trattieni_api(pagina, "/api/chiavi")
    pagina.get_by_role("button", name="Salva la chiave").click()
    scritto = _scrivi_durante_attesa(campo, "seconda-chiave-di-prova")
    if not scritto:
        expect(campo).to_be_disabled()
    _rilascia_api(pagina)
    if scritto:
        expect(pagina.get_by_label("Chiave API")).to_have_value("seconda-chiave-di-prova")
    expect(pagina.get_by_text(SOLO_SESSIONE)).to_be_visible()   # G60-02: qui non c'è un portachiavi sicuro


def test_g28_02_risposta_incollata_dopo_il_clic_non_si_perde(pagina):
    """G28-02b (audit giro 28): sul commit congelato una seconda risposta incollata nel ponte mentre l'importazione
    della prima era in corso veniva cancellata."""
    prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "ponte"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    pagina.get_by_label("Cosa deve fare l'assistente").select_option("pianificatore")
    campo = pagina.get_by_label("Risposta della chat")
    campo.fill(_punto_json("Prima domanda?"))
    _trattieni_api(pagina, "/ai/ponte/importa")
    pagina.get_by_role("button", name="Importa la risposta").click()
    seconda = _punto_json("Seconda domanda?")
    scritto = _scrivi_durante_attesa(campo, seconda)
    if not scritto:
        expect(campo).to_be_disabled()
    _rilascia_api(pagina)
    if scritto:
        expect(pagina.get_by_label("Risposta della chat")).to_have_value(seconda)
    expect(pagina.get_by_text("1 proposte importate")).to_be_visible()


def test_g28_03_nuove_proposte_non_cancellano_le_correzioni(pagina):
    """G28-03 (audit giro 28): sul commit congelato l'arrivo di nuove proposte ricostruiva la proposta corrente e
    cancellava le correzioni dell'utente, che poteva poi approvarla credendo che le contenesse. Ora la proposta in
    correzione resta, e un messaggio dice che le nuove si vedranno dopo."""
    pid = prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "ponte"})
    post(pagina, f"/api/percorsi/{pid}/ai/ponte/importa", {"subagente": "pianificatore", "testo": _punto_json("Domanda originale?")})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    prop = pagina.locator(".proposta")
    expect(prop).to_contain_text("Proposta 1 di 1")
    prop.get_by_label("Domanda").fill("Domanda corretta da me?")
    pagina.get_by_label("Cosa deve fare l'assistente").select_option("pianificatore")
    pagina.get_by_label("Risposta della chat").fill(_punto_json("Altra domanda?"))
    pagina.get_by_role("button", name="Importa la risposta").click()
    expect(pagina.get_by_text("1 proposte importate")).to_be_visible()
    expect(pagina.get_by_text("Sono arrivate nuove proposte")).to_be_visible()
    expect(prop.get_by_label("Domanda")).to_have_value("Domanda corretta da me?")


def test_g28_compito_testo_scritto_dopo_il_salvataggio_non_si_perde(pagina):
    """G28, stessa forma trovata dall'autore (§4.2): sul commit congelato, nella finestra «Nuovo compito», un titolo
    corretto dopo aver premuto «Salva» spariva con la finestra quando arrivava la risposta, e il compito restava con il
    titolo vecchio. Ora la finestra non accetta modifiche finché il salvataggio è in corso."""
    pid = prepara(pagina, "tutor")
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Nuovo compito").click()
    dlg = pagina.get_by_role("dialog")
    campo = dlg.get_by_label("Titolo")
    campo.fill("Titolo inviato")
    _trattieni_api(pagina, "/compiti")
    dlg.get_by_role("button", name="Salva").click()
    scritto = _scrivi_durante_attesa(campo, "Titolo corretto dopo")
    if not scritto:
        expect(campo).to_be_disabled()
    _rilascia_api(pagina)
    titoli = [c["titolo"] for c in compiti(pagina, pid)]
    if scritto:
        assert "Titolo corretto dopo" in titoli, ("titolo corretto perso", titoli)
    assert "Titolo inviato" in titoli


# ---------------------------------------------------------------- audit giro 29 (all'interfaccia, §4.1)

def _trattieni_lettura(pagina, frammento):
    """Trattiene le prossime letture (GET) il cui indirizzo contiene `frammento`; le scritture passano."""
    pagina.evaluate("""(frammento) => {
        const originale = api; window.__originaleApi = originale; window.__sospese = [];
        window.api = (metodo, url, corpo) => metodo === "GET" && url.includes(frammento)
            ? new Promise((ok, ko) => window.__sospese.push(() => originale(metodo, url, corpo).then(ok, ko)))
            : originale(metodo, url, corpo);
    }""", frammento)


def _attendi_sospesa(pagina):
    pagina.wait_for_function("() => window.__sospese && window.__sospese.length > 0")


def test_g29_01_checklist_bloccata_fino_al_ridisegno(pagina):
    """G29-01 (audit giro 29): sul commit congelato la voce della checklist si riattivava finita la scrittura, prima
    della rilettura: un motivo corretto in quell'intervallo veniva sostituito dal ridisegno. Ora il blocco dura fino al
    ridisegno, e accanto compare il motivo del blocco (G29-06, criterio F3)."""
    prepara(pagina, "tutor")
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Documenti").click()
    campo = pagina.locator("#chi-ptof")
    campo.fill("segreteria")
    _trattieni_lettura(pagina, "/checklist")
    pagina.locator('fieldset[data-tipo="ptof"]').get_by_role("button", name="Segna non disponibile").click()
    _attendi_sospesa(pagina)
    scritto = _scrivi_durante_attesa(campo, "dirigente")
    if not scritto:
        expect(campo).to_be_disabled()
        expect(pagina.get_by_text("Salvataggio in corso: i campi si riattivano appena è finito.")).to_be_visible()
    _rilascia_api(pagina)
    if scritto:
        expect(pagina.locator("#chi-ptof")).to_have_value("dirigente")
    expect(pagina.locator('fieldset[data-tipo="ptof"]').get_by_text("Non disponibile — da richiedere a segreteria")).to_be_visible()
    expect(pagina.get_by_text("Salvataggio in corso")).to_have_count(0)


def test_g29_02_proposta_bloccata_fino_alla_successiva(pagina):
    """G29-02 (audit giro 29): sul commit congelato, approvata una proposta, i suoi campi tornavano modificabili
    mentre si caricava la successiva: una correzione scritta in quell'intervallo spariva. Ora restano bloccati fino
    alla sostituzione."""
    pid = prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "ponte"})
    risposta = {"piano": [], "punti_aperti": [{"domanda": "Prima?", "cosa_dicono_documenti": "", "a_chi_chiedere": "DS"},
                                              {"domanda": "Seconda?", "cosa_dicono_documenti": "", "a_chi_chiedere": "DS"}]}
    post(pagina, f"/api/percorsi/{pid}/ai/ponte/importa", {"subagente": "pianificatore", "testo": json.dumps(risposta)})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    prop = pagina.locator(".proposta")
    expect(prop).to_contain_text("Proposta 1 di 2")
    campo = prop.get_by_label("Domanda")
    _trattieni_lettura(pagina, "/ai/proposte")
    prop.get_by_role("button", name="Approva").click()
    _attendi_sospesa(pagina)
    scritto = _scrivi_durante_attesa(campo, "Correzione tardiva?")
    if not scritto:
        expect(campo).to_be_disabled()
    _rilascia_api(pagina)
    expect(prop).to_contain_text("Proposta 1 di 1")
    if scritto:
        assert False, "una correzione accettata da una proposta già approvata è andata persa"


def test_g29_03_procedura_bloccata_fino_al_passo_successivo(pagina):
    """G29-03 (audit giro 29): sul commit congelato, al passo 3, i campi si riattivavano finita la scrittura e prima
    del passaggio al passo 4: una scuola corretta in quell'intervallo non veniva salvata. Ora il blocco dura fino al
    passo successivo."""
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_label("Tutor", exact=True).check()
    pagina.get_by_label("Il tuo nome").fill("Maria Rossi")
    pagina.get_by_role("button", name="Avanti").click()
    pagina.get_by_role("button", name="Nuovo percorso", exact=True).click()
    scuola = pagina.get_by_label("Scuola", exact=True)
    scuola.fill("prima scuola")
    pagina.get_by_label("Nome del neoassunto").fill("Luca Bianchi")
    _trattieni_lettura(pagina, "/api/stato")
    pagina.get_by_role("button", name="Avanti").click()
    _attendi_sospesa(pagina)
    scritto = _scrivi_durante_attesa(scuola, "seconda scuola")
    if not scritto:
        expect(scuola).to_be_disabled()
    _rilascia_api(pagina)
    expect(pagina.get_by_role("heading", name="4. Cartella di scambio con il collega")).to_be_visible()
    salvata = _percorsi(pagina)[0]["scuola"]
    if scritto:
        assert salvata == "seconda scuola", ("scuola corretta persa", salvata)
    assert salvata == "prima scuola"


def test_g29_05_note_del_piano_con_il_titolo_del_compito(pagina):
    """G29-05 (audit giro 29): sul commit congelato le note del piano dell'assistente comparivano senza dire a quale
    compito si riferissero. Ora ogni nota porta il titolo del suo compito."""
    pid = prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "ponte"})
    elenco = compiti(pagina, pid)
    a, b = elenco[0], elenco[1]
    risposta = {"piano": [{"compito_id": a["id"], "nota": "Da completare entro venerdì"},
                          {"compito_id": b["id"], "nota": "Rinviare alla prossima settimana"}], "punti_aperti": []}
    post(pagina, f"/api/percorsi/{pid}/ai/ponte/importa", {"subagente": "pianificatore", "testo": json.dumps(risposta)})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    piano = pagina.locator(".proposta li")
    expect(piano).to_have_count(2)
    expect(piano.nth(0)).to_have_text(f"{a['titolo']}: Da completare entro venerdì")
    expect(piano.nth(1)).to_have_text(f"{b['titolo']}: Rinviare alla prossima settimana")


# ---------------------------------------------------------------- audit giro 30 (all'interfaccia, §4.1)

def _ritarda_letture(pagina, frammento):
    """Le prossime letture (GET) il cui indirizzo contiene `frammento` partono subito ma la loro risposta arriva solo
    al rilascio esplicito (`window.__sospese[i]()`), nell'ordine scelto dal test."""
    pagina.evaluate("""(frammento) => {
        const originale = api; window.__originaleApi = originale; window.__sospese = [];
        window.api = (metodo, url, corpo) => {
            if (metodo !== "GET" || !url.includes(frammento)) return originale(metodo, url, corpo);
            const p = originale(metodo, url, corpo);
            return new Promise((ok, ko) => window.__sospese.push(() => p.then(ok, ko)));
        };
    }""", frammento)


def test_g30_01_passo4_salta_non_si_sovrappone_ad_avanti(pagina, tmp_path):
    """G30-01 (audit giro 30): sul commit congelato, al passo 4, mentre «Avanti» salvava la cartella, «Salta» e
    «Verifica» restavano attivi: premendo «Salta» il programma diceva «La condivisione resta spenta» e poi il
    salvataggio precedente attivava la cartella. Ora le operazioni del passo sono serializzate."""
    cart = tmp_path / "scambio"
    cart.mkdir()
    post(pagina, "/api/profilo", {"ruolo": "tutor", "nome": "Maria Rossi"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Nuovo percorso", exact=True).click()
    pagina.get_by_label("Nome del neoassunto").fill("Luca")
    pagina.get_by_role("button", name="Avanti").click()
    expect(pagina.get_by_role("heading", name="4. Cartella di scambio con il collega")).to_be_visible()
    pagina.get_by_label("Cartella di scambio").fill(str(cart))
    pagina.get_by_role("button", name="Verifica").click()
    expect(pagina.get_by_role("button", name="Avanti")).to_be_enabled()
    _trattieni_api(pagina, "/api/percorsi/")
    pagina.get_by_role("button", name="Avanti").click()
    salta = pagina.get_by_role("button", name="Salta: la condivisione resta spenta")
    try:
        salta.click(timeout=1500)
        premuto = True
    except PlaywrightTimeout:
        premuto = False
        expect(salta).to_be_disabled()
        expect(pagina.get_by_role("button", name="Verifica")).to_be_disabled()
    _rilascia_api(pagina)
    expect(pagina.get_by_role("heading", name=re.compile("^5\\."))).to_be_visible()
    salvata = _percorsi(pagina)[0]["cartella_scambio"]
    detta_spenta = pagina.get_by_text("La condivisione resta spenta").count() > 0
    if premuto and detta_spenta:
        assert not salvata, ("condivisione attiva dopo «Salta»", salvata)
    assert salvata == str(cart)


def test_g30_02_risposta_vecchia_non_ripresenta_la_proposta_approvata(pagina):
    """G30-02 (audit giro 30): sul commit congelato una lettura delle proposte partita prima dell'approvazione e
    arrivata dopo ripresentava come modificabile la proposta già approvata. Ora vale solo la lettura più recente."""
    pid = prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "ponte"})
    post(pagina, f"/api/percorsi/{pid}/ai/ponte/importa", {"subagente": "pianificatore", "testo": _punto_json("Prima?")})
    post(pagina, f"/api/percorsi/{pid}/ai/ponte/importa", {"subagente": "pianificatore", "testo": _punto_json("Seconda?")})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    prop = pagina.locator(".proposta")
    expect(prop.get_by_label("Domanda")).to_have_value("Prima?")
    _ritarda_letture(pagina, "/ai/proposte")
    pagina.get_by_label("Cosa deve fare l'assistente").select_option("pianificatore")
    pagina.get_by_label("Risposta della chat").fill(_punto_json("Terza?"))
    pagina.get_by_role("button", name="Importa la risposta").click()     # lettura A: vede ancora «Prima?»
    pagina.wait_for_function("() => window.__sospese.length === 1")
    prop.get_by_role("button", name="Approva").click()                   # lettura B, dopo l'approvazione
    pagina.wait_for_function("() => window.__sospese.length === 2")
    pagina.evaluate("""async () => {
        const attendi = ms => new Promise(r => setTimeout(r, ms));
        window.__sospese[1](); await attendi(600);   // prima la lettura più recente
        window.__sospese[0](); await attendi(600);   // poi quella vecchia
        window.api = window.__originaleApi;
    }""")
    expect(prop.get_by_label("Domanda")).to_have_value("Seconda?")
    expect(prop).to_contain_text("Proposta 1 di 2")


def test_g30_01_condivisione_spegni_non_si_sovrappone_a_salva(pagina, tmp_path):
    """G30-01, stessa forma trovata dall'autore (§4.2): sul commit congelato, in Condivisione, mentre «Salva la
    cartella» era in corso «Spegni la condivisione» restava attivo: lo spegnimento poteva arrivare prima e il
    salvataggio più vecchio riattivava la condivisione. Ora le due operazioni sono serializzate."""
    vecchia, nuova = tmp_path / "vecchia", tmp_path / "nuova"
    vecchia.mkdir()
    nuova.mkdir()
    prepara(pagina, "tutor", cartella_scambio=str(vecchia))
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Condivisione").click()
    pagina.get_by_label("Cartella di scambio").fill(str(nuova))
    pagina.evaluate("""() => {
        const originale = api; window.__originaleApi = originale; window.__sospese = [];
        window.api = (metodo, url, corpo) => metodo === "PATCH" && corpo && corpo.cartella_scambio
            ? new Promise((ok, ko) => window.__sospese.push(() => originale(metodo, url, corpo).then(ok, ko)))
            : originale(metodo, url, corpo);
    }""")
    pagina.get_by_role("button", name="Salva la cartella").click()
    pagina.wait_for_function("() => window.__sospese.length === 1")
    spegni = pagina.get_by_role("button", name="Spegni la condivisione")
    try:
        spegni.click(timeout=1500)
        premuto = True
    except PlaywrightTimeout:
        premuto = False
        expect(spegni).to_be_disabled()
    if premuto:
        pagina.wait_for_timeout(800)  # lo spegnimento (non trattenuto) arriva prima del salvataggio
    _rilascia_api(pagina)
    salvata = _percorsi(pagina)[0]["cartella_scambio"]
    if premuto:
        assert not salvata, ("condivisione riattivata dopo lo spegnimento", salvata)
    assert salvata == str(nuova)


# ---------------------------------------------------------------- audit giro 31 (all'interfaccia, §4.1)

def test_g31_01_elimina_chiave_non_si_sovrappone_al_salvataggio(pagina):
    """G31-01 (audit giro 31): sul commit congelato, mentre una chiave si stava salvando, «Elimina la chiave» restava
    attivo: l'eliminazione poteva arrivare prima e il salvataggio più vecchio rimetteva la chiave. Ora salvataggio ed
    eliminazione si escludono."""
    prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "openai"})
    post(pagina, "/api/chiavi/openai", {"chiave": "vecchia-chiave-di-prova"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    expect(pagina.get_by_text(SOLO_SESSIONE)).to_be_visible()   # G60-02: qui non c'è un portachiavi sicuro
    pagina.get_by_label("Chiave API").fill("nuova-chiave-di-prova")
    pagina.evaluate("""() => {
        const originale = api; window.__originaleApi = originale; window.__sospese = [];
        window.api = (metodo, url, corpo) => metodo === "POST" && url.startsWith("/api/chiavi/")
            ? new Promise((ok, ko) => window.__sospese.push(() => originale(metodo, url, corpo).then(ok, ko)))
            : originale(metodo, url, corpo);
    }""")
    pagina.get_by_role("button", name="Salva la chiave").click()
    pagina.wait_for_function("() => window.__sospese.length === 1")
    elimina = pagina.get_by_role("button", name="Elimina la chiave")
    try:
        elimina.click(timeout=1500)
        premuto = True
        pagina.wait_for_timeout(800)  # l'eliminazione (non trattenuta) arriva prima del salvataggio
    except PlaywrightTimeout:
        premuto = False
        expect(elimina).to_be_disabled()
    _rilascia_api(pagina)
    presente = pagina.request.get(pagina.url_base + "/api/chiavi").json()["openai"]
    if premuto:
        assert not presente, "chiave ancora salvata dopo «Elimina la chiave»"
    assert presente


def test_g31_02_rilettura_vecchia_non_sovrascrive_lo_stato(pagina):
    """G31-02 (audit giro 31): sul commit congelato `ricarica()` teneva l'ultima risposta arrivata, non quella
    dell'ultima richiesta: una rilettura partita prima dello spegnimento dell'assistente e arrivata dopo lo faceva
    risultare di nuovo acceso. Ora vale l'ultima richiesta avviata."""
    prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "ponte"})
    pagina.goto(pagina.url_base + "/")
    expect(pagina.get_by_role("heading", name="Scadenzario")).to_be_visible()
    _ritarda_letture(pagina, "/api/stato")
    attiva = pagina.evaluate("""async () => {
        const attendi = ms => new Promise(r => setTimeout(r, ms));
        const vecchia = ricarica();                                        // vede l'assistente acceso
        await attendi(300);
        await window.__originaleApi("POST", "/api/impostazioni", { ai_attiva: false });
        const recente = ricarica();                                        // vede l'assistente spento
        await attendi(300);
        window.__sospese[1](); await recente;                              // prima la risposta recente
        window.__sospese[0](); await vecchia;                              // poi quella vecchia
        window.api = window.__originaleApi;
        return S.stato.impostazioni.ai_attiva;
    }""")
    assert attiva is False, "lo stato mostra l'assistente acceso dopo lo spegnimento"


def test_g31_02_rilettura_vecchia_dei_compiti_non_ridisegna(pagina):
    """G31-02, stessa forma trovata dall'autore (§4.2): sul commit congelato, nello scadenzario, la rilettura dei
    compiti seguita al cambio di stato di un compito, arrivata dopo quella seguita al cambio di un secondo compito,
    ridisegnava la tabella con lo stato vecchio del secondo. Ora vale la rilettura avviata per ultima."""
    pid = prepara(pagina, "tutor")
    miei = [c for c in compiti(pagina, pid) if c["puo_cambiare_stato"]][:2]
    pagina.goto(pagina.url_base + "/")
    expect(pagina.get_by_role("heading", name="Scadenzario")).to_be_visible()
    _ritarda_letture(pagina, f"/api/percorsi/{pid}/compiti")
    pagina.get_by_label(f"Stato di «{miei[0]['titolo']}»").select_option("in_corso")
    pagina.wait_for_function("() => window.__sospese.length === 1")
    pagina.get_by_label(f"Stato di «{miei[1]['titolo']}»").select_option("fatto")
    pagina.wait_for_function("() => window.__sospese.length === 2")
    pagina.evaluate("""async () => {
        const attendi = ms => new Promise(r => setTimeout(r, ms));
        window.__sospese[1](); await attendi(600);   // prima la rilettura più recente
        window.__sospese[0](); await attendi(600);   // poi quella vecchia
        window.api = window.__originaleApi;
    }""")
    expect(pagina.get_by_label(f"Stato di «{miei[1]['titolo']}»")).to_have_value("fatto")
    expect(pagina.get_by_label(f"Stato di «{miei[0]['titolo']}»")).to_have_value("in_corso")


# ---------------------------------------------------------------- audit giro 32 (all'interfaccia, §4.1)

def _trattieni_scritture(pagina, frammento):
    """Trattiene tutte le scritture il cui indirizzo contiene `frammento` e le conta (`window.__sospese.length`)."""
    pagina.evaluate("""(frammento) => {
        const originale = api; window.__originaleApi = originale; window.__sospese = [];
        window.api = (metodo, url, corpo) => metodo !== "GET" && url.includes(frammento)
            ? new Promise((ok, ko) => window.__sospese.push(() => originale(metodo, url, corpo).then(ok, ko)))
            : originale(metodo, url, corpo);
    }""", frammento)


def test_g32_01_filtro_non_sblocca_il_cambio_di_stato(pagina):
    """G32-01 (audit giro 32): sul commit congelato, durante il salvataggio dello stato di un compito, un filtro
    ridisegnava la tabella con un selettore di nuovo attivo, e un secondo cambio partiva prima che il primo fosse
    salvato (l'ordine delle scelte non era più garantito). Ora il blocco appartiene all'operazione su quel compito."""
    pid = prepara(pagina, "tutor")
    mio = next(c for c in compiti(pagina, pid) if c["puo_cambiare_stato"])
    pagina.goto(pagina.url_base + "/")
    expect(pagina.get_by_role("heading", name="Scadenzario")).to_be_visible()
    _trattieni_scritture(pagina, f"/api/compiti/{mio['id']}/stato")
    pagina.get_by_label(f"Stato di «{mio['titolo']}»").select_option("in_corso")
    pagina.wait_for_function("() => window.__sospese.length === 1")
    pagina.get_by_label("Solo quelli che aggiorno io").check()
    selettore = pagina.get_by_label(f"Stato di «{mio['titolo']}»")
    try:
        selettore.select_option("fatto", timeout=1500)
        scelto = True
    except PlaywrightTimeout:
        scelto = False
        expect(selettore).to_be_disabled()
        expect(pagina.get_by_text("Salvataggio dello stato in corso…")).to_be_visible()
    partite = pagina.evaluate("() => window.__sospese.length")
    _rilascia_api(pagina)
    assert partite == 1, f"{partite} cambi di stato partiti prima che il primo fosse salvato"
    expect(pagina.get_by_label(f"Stato di «{mio['titolo']}»")).to_be_enabled()
    salvato = next(c for c in compiti(pagina, pid) if c["id"] == mio["id"])["stato_tutor"]
    if scelto:  # se il programma ha accettato la seconda scelta, deve averla salvata (nessun rifiuto silenzioso)
        assert salvato == "fatto", ("scelta dell'utente persa in silenzio", salvato)
    assert salvato == "in_corso"


def test_g32_02_due_salvataggi_della_scelta_non_si_sovrappongono(pagina):
    """G32-02 (audit giro 32): sul commit congelato «Salva la scelta» restava attivo durante il salvataggio: una
    seconda scelta poteva partire prima che la prima fosse salvata e arrivare in ordine inverso. Ora le scritture delle
    impostazioni dell'assistente sono una sola per volta, fino alla rilettura."""
    prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "ponte"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    servizio = pagina.locator("select").filter(has=pagina.locator('option[value="openai"]'))
    servizio.select_option("openai")
    _trattieni_scritture(pagina, "/api/impostazioni")
    pagina.get_by_role("button", name="Salva la scelta").click()
    pagina.wait_for_function("() => window.__sospese.length === 1")
    try:
        servizio.select_option("anthropic", timeout=1500)
        pagina.get_by_role("button", name="Salva la scelta").click(timeout=1500)
    except PlaywrightTimeout:
        expect(pagina.get_by_role("button", name="Salva la scelta")).to_be_disabled()
    partite = pagina.evaluate("() => window.__sospese.length")
    _rilascia_api(pagina)
    assert partite == 1, f"{partite} salvataggi della scelta partiti prima che il primo fosse salvato"


def test_g32_proposta_ridisegnata_durante_l_approvazione_resta_bloccata(pagina):
    """G32, stessa forma trovata dall'autore (§4.2): sul commit congelato, se durante l'approvazione di una proposta
    arrivavano nuove proposte, la scheda veniva ridisegnata con «Approva» di nuovo attivo e una seconda approvazione
    della stessa proposta poteva partire. Ora la scheda ridisegnata nasce bloccata."""
    pid = prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "ponte"})
    post(pagina, f"/api/percorsi/{pid}/ai/ponte/importa", {"subagente": "pianificatore", "testo": _punto_json("Prima?")})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    prop = pagina.locator(".proposta")
    expect(prop.get_by_label("Domanda")).to_have_value("Prima?")
    _trattieni_scritture(pagina, "/approva")
    prop.get_by_role("button", name="Approva").click()
    pagina.wait_for_function("() => window.__sospese.length === 1")
    pagina.get_by_label("Cosa deve fare l'assistente").select_option("pianificatore")
    pagina.get_by_label("Risposta della chat").fill(_punto_json("Seconda?"))
    pagina.get_by_role("button", name="Importa la risposta").click()
    expect(prop).to_contain_text("Proposta 1 di 2")           # scheda ridisegnata, ancora sulla prima proposta
    try:
        prop.get_by_role("button", name="Approva").click(timeout=1500)
    except PlaywrightTimeout:
        expect(prop.get_by_role("button", name="Approva")).to_be_disabled()
    partite = pagina.evaluate("() => window.__sospese.length")
    _rilascia_api(pagina)
    assert partite == 1, f"{partite} approvazioni della stessa proposta partite"
    expect(prop.get_by_label("Domanda")).to_have_value("Seconda?")


# ---------------------------------------------------------------- audit giro 33 (all'interfaccia, §4.1)

def test_g33_01_salvataggio_della_scelta_blocca_tutti_i_comandi_dell_assistente(pagina):
    """G33-01 (audit giro 33): sul commit congelato il registro dei controlli perdeva gli elementi non ancora inseriti
    nella pagina: durante «Salva la scelta» «Servizio», «Modello» e «Spegni l'assistente» restavano attivi, e uno
    spegnimento premuto in quel momento veniva ignorato in silenzio. Ora sono tutti bloccati."""
    prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "openai"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    _trattieni_scritture(pagina, "/api/impostazioni")
    pagina.get_by_role("button", name="Salva la scelta").click()
    pagina.wait_for_function("() => window.__sospese.length === 1")
    spegni = pagina.get_by_role("button", name="Spegni l'assistente")
    try:
        spegni.click(timeout=1500)
        premuto = True
    except PlaywrightTimeout:
        premuto = False
        expect(spegni).to_be_disabled()
        expect(pagina.locator("select").filter(has=pagina.locator('option[value="openai"]'))).to_be_disabled()
        expect(pagina.get_by_label("Modello (puoi cambiarlo se il fornitore lo rinomina)")).to_be_disabled()
    _rilascia_api(pagina)
    attiva = pagina.request.get(pagina.url_base + "/api/stato").json()["impostazioni"]["ai_attiva"]
    if premuto:  # se lo spegnimento è stato accettato dall'interfaccia, deve essere avvenuto
        assert attiva is False, "spegnimento dell'assistente ignorato in silenzio"
    assert attiva is True


def test_g33_02_vista_ridisegnata_durante_il_salvataggio_conserva_i_comandi(pagina, tmp_path):
    """G33-02 (audit giro 33): sul commit congelato, se la vista Condivisione veniva ridisegnata mentre si salvava la
    cartella, `legaVista` spostava i comandi in contenitori mai inseriti nella pagina: i pulsanti sparivano e non
    tornavano. Ora restano al loro posto, bloccati durante l'operazione e attivi dopo."""
    vecchia, nuova = tmp_path / "vecchia", tmp_path / "nuova"
    vecchia.mkdir()
    nuova.mkdir()
    prepara(pagina, "tutor", cartella_scambio=str(vecchia))
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Condivisione").click()
    pagina.get_by_label("Cartella di scambio").fill(str(nuova))
    pagina.evaluate("""() => {
        const originale = api; window.__originaleApi = originale; window.__sospese = [];
        window.api = (metodo, url, corpo) => metodo === "PATCH" && corpo && corpo.cartella_scambio
            ? new Promise((ok, ko) => window.__sospese.push(() => originale(metodo, url, corpo).then(ok, ko)))
            : originale(metodo, url, corpo);
    }""")
    pagina.get_by_role("button", name="Salva la cartella").click()
    pagina.wait_for_function("() => window.__sospese.length === 1")
    pagina.evaluate("() => mostraVista()")                     # ridisegno durante l'operazione
    salva = pagina.get_by_role("button", name="Salva la cartella")
    expect(salva).to_be_visible()
    expect(salva).to_be_disabled()
    expect(pagina.get_by_role("button", name="Spegni la condivisione")).to_be_visible()
    _rilascia_api(pagina)
    expect(salva).to_be_visible()
    expect(salva).to_be_enabled()
    assert _percorsi(pagina)[0]["cartella_scambio"] == str(nuova)
    # G34-02 (audit giro 34): il campo mostra il valore salvato, non quello letto prima della scrittura
    expect(pagina.get_by_label("Cartella di scambio")).to_have_value(str(nuova))


# ---------------------------------------------------------------- audit giro 34 (all'interfaccia, §4.1)

def test_g34_01_vista_ridisegnata_durante_il_salvataggio_non_ripristina_il_valore_vecchio(pagina, tmp_path):
    """G34-01 (audit giro 34): sul commit congelato, se la vista Condivisione veniva ridisegnata durante il
    salvataggio della cartella, alla fine tornava operativa con il valore letto prima della scrittura: un secondo
    «Salva la cartella» senza toccare il campo rimetteva la cartella vecchia. Ora la vista superata si rilegge."""
    vecchia, nuova = tmp_path / "vecchia", tmp_path / "nuova"
    vecchia.mkdir()
    nuova.mkdir()
    prepara(pagina, "tutor", cartella_scambio=str(vecchia))
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Condivisione").click()
    pagina.get_by_label("Cartella di scambio").fill(str(nuova))
    pagina.evaluate("""() => {
        const originale = api; window.__originaleApi = originale; window.__sospese = [];
        window.__salvati = 0;
        const conta = p => p.then(r => { window.__salvati++; return r; });
        window.api = (metodo, url, corpo) => {
            const salvataggio = metodo === "PATCH" && corpo && corpo.cartella_scambio;
            if (salvataggio && !window.__lasciaPassare)
                return new Promise((ok, ko) => window.__sospese.push(() => conta(originale(metodo, url, corpo)).then(ok, ko)));
            return salvataggio ? conta(originale(metodo, url, corpo)) : originale(metodo, url, corpo);
        };
    }""")
    pagina.get_by_role("button", name="Salva la cartella").click()
    pagina.wait_for_function("() => window.__sospese.length === 1")
    pagina.evaluate("() => mostraVista()")                     # la vista rilegge mentre la scrittura è in corso
    expect(pagina.get_by_role("button", name="Salva la cartella")).to_be_disabled()
    pagina.evaluate("async () => { window.__lasciaPassare = true; window.__sospese[0](); await new Promise(r => setTimeout(r, 1200)); }")
    salva = pagina.get_by_role("button", name="Salva la cartella")
    expect(salva).to_be_enabled()
    salva.click()                                              # secondo salvataggio senza toccare il campo
    pagina.wait_for_function("() => window.__salvati === 2")
    pagina.wait_for_load_state("networkidle")
    assert _percorsi(pagina)[0]["cartella_scambio"] == str(nuova), "il secondo salvataggio ha rimesso la cartella vecchia"


# ---------------------------------------------------------------- audit giro 35 (all'interfaccia, §4.1)

def test_g35_01_annulla_dopo_continua_non_invia_all_assistente(pagina):
    """G35-01 (audit giro 35): sul commit congelato, premuto «Ho capito, continua» nell'avviso sulla privacy, mentre il
    consenso si salvava «Annulla» restava attivo: chiudeva la finestra, ma alla risposta la richiesta partiva lo stesso
    verso il servizio esterno. Ora conferma e annullamento si escludono."""
    prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "openai"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    pagina.get_by_label("Cosa vuoi chiedere?").fill("Elenca le scadenze")
    pagina.evaluate("""() => {
        const originale = api; window.__originaleApi = originale; window.__sospese = []; window.__invii = 0;
        window.api = (metodo, url, corpo) => {
            if (url.endsWith("/ai/esegui")) { window.__invii++; return Promise.reject(new Error("invio di prova")); }
            if (metodo === "POST" && url === "/api/impostazioni")
                return new Promise((ok, ko) => window.__sospese.push(() => originale(metodo, url, corpo).then(ok, ko)));
            return originale(metodo, url, corpo);
        };
    }""")
    pagina.get_by_role("button", name="Invia la richiesta all'assistente").click()
    dlg = pagina.get_by_role("dialog")
    dlg.get_by_role("button", name="Ho capito, continua").click()
    pagina.wait_for_function("() => window.__sospese.length === 1")
    annulla = dlg.get_by_role("button", name="Annulla")
    try:
        annulla.click(timeout=1500)
        annullato = True
    except PlaywrightTimeout:
        annullato = False
        expect(annulla).to_be_disabled()
        pagina.keyboard.press("Escape")
        expect(dlg).to_be_visible()                      # Esc non chiude durante il salvataggio
    _rilascia_api(pagina)
    invii = pagina.evaluate("() => window.__invii")
    if annullato:
        assert invii == 0, "richiesta inviata all'assistente dopo «Annulla»"
    assert invii == 1


def test_g35_01_esc_non_chiude_la_finestra_del_compito_durante_il_salvataggio(pagina):
    """G35-01, stessa forma trovata dall'autore (§4.2): sul commit congelato il tasto Esc chiudeva la finestra
    «Nuovo compito» mentre il salvataggio era in corso, e il compito veniva creato lo stesso. Ora durante il salvataggio
    la finestra resta aperta."""
    pid = prepara(pagina, "tutor")
    prima = len(compiti(pagina, pid))
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Nuovo compito").click()
    dlg = pagina.get_by_role("dialog")
    dlg.get_by_label("Titolo").fill("Compito di prova")
    _trattieni_scritture(pagina, "/compiti")
    dlg.get_by_role("button", name="Salva").click()
    pagina.wait_for_function("() => window.__sospese.length === 1")
    pagina.keyboard.press("Escape")
    chiusa_durante = not dlg.is_visible()
    _rilascia_api(pagina)
    assert not chiusa_durante, "la finestra si è chiusa durante il salvataggio, che è proseguito"
    assert len(compiti(pagina, pid)) == prima + 1


def test_g35_02_scrittura_rifiutata_non_annuncia_il_salvataggio(pagina):
    """G35-02 (audit giro 35): sul commit congelato, se una scrittura con chiave falliva dopo che la sezione era stata
    ridisegnata e l'utente stava scrivendo, compariva «Salvataggio completato». Ora la rilettura (e il suo messaggio)
    avviene solo se la scrittura è riuscita."""
    prepara(pagina, "tutor")
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Documenti").click()
    pagina.locator("#chi-ptof").fill("segreteria")
    pagina.evaluate("""() => {
        const originale = api; window.__originaleApi = originale; window.__sospese = [];
        window.api = (metodo, url, corpo) => metodo === "POST" && url.endsWith("/checklist")
            ? new Promise((ok, ko) => window.__sospese.push(() => ko(new Error("Rifiutato dal server di prova."))))
            : originale(metodo, url, corpo);
    }""")
    pagina.locator('fieldset[data-tipo="ptof"]').get_by_role("button", name="Segna non disponibile").click()
    pagina.wait_for_function("() => window.__sospese.length === 1")
    pagina.evaluate("() => mostraVista()")                     # la sezione viene ridisegnata
    expect(pagina.locator("#chi-decreto_nomina")).to_be_visible()
    pagina.locator("#chi-decreto_nomina").fill("bozza in un'altra voce")
    _rilascia_api(pagina)
    pagina.wait_for_timeout(800)
    messaggi = pagina.evaluate("() => document.getElementById('messaggi').innerText")
    assert "Salvataggio completato" not in messaggi, ("successo annunciato dopo un rifiuto", messaggi)
    # stessa forma (§4.2): l'errore della voce ridisegnata compare comunque, non resta in un riquadro fuori dalla pagina
    expect(pagina.get_by_text("Rifiutato dal server di prova.")).to_be_visible()


# ---------------------------------------------------------------- audit giro 36 (all'interfaccia, §4.1)

def test_g36_01_errore_dell_assistente_visibile_dopo_cambio_di_sezione(pagina):
    """G36-01 (audit giro 36): sul commit congelato, se l'utente cambiava sezione mentre la richiesta all'assistente
    era in corso, l'errore veniva scritto in un riquadro non più presente nella pagina e nessuno lo vedeva. Ora compare
    come avviso."""
    prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "openai", "ai_privacy_ok": {"openai": True}})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    pagina.get_by_label("Cosa vuoi chiedere?").fill("Elenca le scadenze")
    pagina.evaluate("""() => {
        const originale = api; window.__originaleApi = originale; window.__sospese = [];
        window.api = (metodo, url, corpo) => url.endsWith("/ai/esegui")
            ? new Promise((ok, ko) => window.__sospese.push(() => ko(new Error("Quota esaurita: prova controllata."))))
            : originale(metodo, url, corpo);
    }""")
    pagina.get_by_role("button", name="Invia la richiesta all'assistente").click()
    pagina.wait_for_function("() => window.__sospese.length === 1")
    pagina.get_by_role("button", name="Scadenzario").click()
    expect(pagina.get_by_role("heading", name="Scadenzario")).to_be_visible()
    _rilascia_api(pagina)
    expect(pagina.get_by_text("Quota esaurita: prova controllata.")).to_be_visible()


def test_g36_02_preparazione_vecchia_non_sostituisce_la_recente(pagina):
    """G36-02 (audit giro 36): sul commit congelato «Prepara messaggio» restava attivo: una seconda preparazione
    (istruzione diversa) poteva partire e, se la prima arrivava dopo, il messaggio da copiare tornava quello vecchio.
    Ora durante la preparazione le scelte sono bloccate e vale solo l'ultima."""
    prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "ponte", "ai_privacy_ok": {"ponte": True}})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    pagina.evaluate("""() => {
        const originale = api; window.__originaleApi = originale; window.__sospese = [];
        window.api = (metodo, url, corpo) => {
            if (!url.endsWith("/ai/ponte/prepara")) return originale(metodo, url, corpo);
            const p = originale(metodo, url, corpo);       // parte subito, la risposta arriva al rilascio
            return new Promise((ok, ko) => window.__sospese.push(() => p.then(ok, ko)));
        };
    }""")
    pagina.get_by_label("Cosa deve fare l'assistente").select_option("pianificatore")   # non richiede documenti
    istruzione = pagina.get_by_label("Istruzione (facoltativa)")
    istruzione.fill("ISTRUZIONE PRIMA")
    pagina.get_by_role("button", name="Prepara messaggio").click()
    pagina.wait_for_function("() => window.__sospese.length === 1")
    try:
        istruzione.fill("ISTRUZIONE SECONDA", timeout=1500)
        pagina.get_by_role("button", name="Prepara messaggio").click(timeout=1500)
        pagina.wait_for_function("() => window.__sospese.length === 2")
        seconda = True
    except PlaywrightTimeout:
        seconda = False
        expect(pagina.get_by_role("button", name="Prepara messaggio")).to_be_disabled()
    pagina.evaluate("""async (seconda) => {
        const attendi = ms => new Promise(r => setTimeout(r, ms));
        if (seconda) { window.__sospese[1](); await attendi(600); }
        window.__sospese[0](); await attendi(600);
        window.api = window.__originaleApi;
    }""", seconda)
    messaggio = pagina.locator("#messaggio-ponte").input_value()
    if seconda:
        assert "ISTRUZIONE SECONDA" in messaggio, "il messaggio da copiare è quello della preparazione precedente"
    assert "ISTRUZIONE PRIMA" in messaggio


# ---------------------------------------------------------------- audit giro 37 (all'interfaccia, §4.1)

def _trattieni_esegui(pagina):
    """Trattiene le richieste dirette all'assistente, le conta (`__invii`) e al rilascio risponde con un esito simulato
    di una proposta (la proposta vera, se serve, la crea il test sul server)."""
    pagina.evaluate("""() => {
        const originale = api; window.__originaleApi = originale; window.__sospese = []; window.__invii = 0;
        window.api = (metodo, url, corpo) => {
            if (!url.endsWith("/ai/esegui")) return originale(metodo, url, corpo);
            window.__invii++;
            return new Promise(ok => window.__sospese.push(() => ok({ proposte: [{}], errori: [], dichiarazioni: [] })));
        };
    }""")


def test_g37_01_richiesta_diretta_bloccata_anche_nella_vista_ridisegnata(pagina):
    """G37-01 (audit giro 37): sul commit congelato il blocco della richiesta diretta valeva solo per la scheda da cui
    era partita: cambiando sezione e tornando all'Assistente, una seconda richiesta partiva mentre la prima era in
    corso. Ora la richiesta è legata per chiave e la vista ridisegnata nasce bloccata, con il motivo (F3)."""
    prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "openai", "ai_privacy_ok": {"openai": True}})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    pagina.get_by_label("Cosa vuoi chiedere?").fill("prima")
    _trattieni_esegui(pagina)
    pagina.get_by_role("button", name="Invia la richiesta all'assistente").click()
    pagina.wait_for_function("() => window.__invii === 1")
    pagina.get_by_role("button", name="Scadenzario").click()
    expect(pagina.get_by_role("heading", name="Scadenzario")).to_be_visible()
    pagina.get_by_role("button", name="Assistente AI").click()
    expect(pagina.get_by_role("heading", name="Chiedi all'assistente")).to_be_visible()
    try:
        pagina.get_by_label("Cosa vuoi chiedere?").fill("seconda", timeout=1500)
        pagina.get_by_role("button", name="Invia la richiesta all'assistente").click(timeout=1500)
        pagina.wait_for_timeout(800)
    except PlaywrightTimeout:
        pass
    assert pagina.evaluate("() => window.__invii") == 1, "una seconda richiesta è partita mentre la prima era in corso"
    expect(pagina.get_by_role("button", name="Invia la richiesta all'assistente")).to_be_disabled()
    expect(pagina.get_by_text("Richiesta all'assistente in corso").first).to_be_visible()
    _rilascia_api(pagina)
    expect(pagina.get_by_role("button", name="Invia la richiesta all'assistente")).to_be_enabled()


@pytest.mark.parametrize("prima", ["importa", "prepara"])
def test_g37_02_preparazione_e_importazione_del_ponte_si_escludono(pagina, prima):
    """G37-02 (audit giro 37): sul commit congelato preparazione e importazione del ponte potevano essere in corso
    insieme; finite entrambe (in un ordine o nell'altro) il selettore «Cosa deve fare l'assistente» restava disabilitato
    senza alcuna spiegazione (F3). Ora condividono la chiave del percorso: mentre una è in corso l'altra non parte, e
    alla fine tutti i comandi tornano attivi."""
    prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "ponte", "ai_privacy_ok": {"ponte": True}})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    sub = pagina.get_by_label("Cosa deve fare l'assistente")
    sub.select_option("pianificatore")
    pagina.get_by_label("Risposta della chat").fill(_punto_json("Domanda del ponte?"))
    _trattieni_scritture(pagina, "/ai/ponte/")
    pulsanti = {"importa": "Importa la risposta", "prepara": "Prepara messaggio"}
    seconda = "prepara" if prima == "importa" else "importa"
    pagina.get_by_role("button", name=pulsanti[prima]).click()
    pagina.wait_for_function("() => window.__sospese.length === 1")
    try:
        pagina.get_by_role("button", name=pulsanti[seconda]).click(timeout=1500)
        pagina.wait_for_function("() => window.__sospese.length === 2", timeout=1500)
        partita_seconda = True
    except PlaywrightTimeout:
        partita_seconda = False
        expect(pagina.get_by_role("button", name=pulsanti[seconda])).to_be_disabled()
    pagina.evaluate("""async () => {
        const attendi = ms => new Promise(r => setTimeout(r, ms));
        for (const f of window.__sospese) { f(); await attendi(700); }
        window.api = window.__originaleApi;
    }""")
    expect(sub).to_be_enabled()
    for nome in pulsanti.values():
        expect(pagina.get_by_role("button", name=nome)).to_be_enabled()
    expect(pagina.locator(".stato-blocco")).to_have_count(0)
    assert not partita_seconda, "la seconda operazione del ponte è partita mentre la prima era in corso"


def test_g37_02_blocchi_sovrapposti_si_contano(pagina):
    """G37-02, la classe (§4.2): due blocchi diversi sullo stesso controllo non si restituiscono a vicenda uno stato
    intermedio. Finito il primo, il controllo resta bloccato finché non finisce anche il secondo, e alla fine torna come
    era prima di entrambi. Prova al livello del meccanismo `bloccaDurante`, perché dopo G37-01/02 nessuna operazione
    dell'interfaccia sovrappone più blocchi diversi sullo stesso controllo."""
    prepara(pagina, "tutor")
    pagina.goto(pagina.url_base + "/")
    expect(pagina.get_by_role("heading", name="Scadenzario")).to_be_visible()
    stati = pagina.evaluate("""async () => {
        const b = document.createElement("button"); document.getElementById("contenuto").append(b);
        const fine = [];
        const attesa = () => new Promise(r => fine.push(r));
        const prima = bloccaDurante([b], attesa, "uno");
        const seconda = bloccaDurante([b], attesa, "due");
        const esiti = [b.disabled];
        fine[0](); await prima; esiti.push(b.disabled);
        fine[1](); await seconda; esiti.push(b.disabled);
        b.disabled = true;
        const terza = bloccaDurante([b], attesa, "tre"); fine[2](); await terza; esiti.push(b.disabled);
        b.remove();
        return esiti;
    }""")
    assert stati[1], "finito il primo blocco il controllo si è riattivato mentre il secondo era ancora in corso"
    assert stati == [True, True, False, True], stati


def test_g37_03_proposta_creata_compare_nella_vista_ridisegnata(pagina):
    """G37-03 (audit giro 37): sul commit congelato, se l'utente cambiava sezione e tornava all'Assistente durante la
    richiesta, alla risposta l'avviso diceva «1 proposte create» mentre la sezione mostrava «Nessuna proposta in
    attesa». Ora, finita la richiesta, la vista ridisegnata viene riletta e la proposta compare."""
    pid = prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "openai", "ai_privacy_ok": {"openai": True}})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    expect(pagina.get_by_text("Nessuna proposta in attesa.")).to_be_visible()
    pagina.get_by_label("Cosa vuoi chiedere?").fill("Elenca i punti da chiarire")
    _trattieni_esegui(pagina)
    pagina.get_by_role("button", name="Invia la richiesta all'assistente").click()
    pagina.wait_for_function("() => window.__invii === 1")
    pagina.get_by_role("button", name="Scadenzario").click()
    expect(pagina.get_by_role("heading", name="Scadenzario")).to_be_visible()
    pagina.get_by_role("button", name="Assistente AI").click()
    expect(pagina.get_by_text("Nessuna proposta in attesa.")).to_be_visible()
    post(pagina, f"/api/percorsi/{pid}/ai/ponte/importa", {"subagente": "pianificatore", "testo": _punto_json("Domanda creata?")})
    _rilascia_api(pagina)
    expect(pagina.locator(".proposta").get_by_label("Domanda")).to_have_value("Domanda creata?")
    assert "Nessuna proposta in attesa." not in pagina.locator("#contenuto").inner_text()


# ---------------------------------------------------------------- audit giro 38 (all'interfaccia, §4.1)

def test_g38_01_messaggio_del_ponte_non_si_perde_col_ridisegno(pagina):
    """G38-01 (audit giro 38): sul commit congelato, se la vista dell'assistente veniva ridisegnata durante la
    preparazione, il messaggio del ponte finiva in una zona non più presente nella pagina e spariva senza avviso. Ora
    si conserva per percorso: compare nella vista ridisegnata, e se il ponte non è aperto un avviso dice dove trovarlo."""
    prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "ponte", "ai_privacy_ok": {"ponte": True}})
    pagina.goto(pagina.url_base + "/")

    def prepara_trattenuto(istruzione):
        pagina.get_by_role("button", name="Assistente AI").click()
        pagina.get_by_label("Cosa deve fare l'assistente").select_option("pianificatore")
        pagina.get_by_label("Istruzione (facoltativa)").fill(istruzione)
        _trattieni_scritture(pagina, "/ai/ponte/prepara")
        pagina.get_by_role("button", name="Prepara messaggio").click()
        _attendi_sospesa(pagina)
        pagina.get_by_role("button", name="Scadenzario").click()
        expect(pagina.get_by_role("heading", name="Scadenzario")).to_be_visible()

    # 1) ridisegno: si torna all'Assistente prima della risposta
    prepara_trattenuto("ISTRUZIONE RIDISEGNO")
    pagina.get_by_role("button", name="Assistente AI").click()
    expect(pagina.get_by_role("heading", name="Ponte copia-incolla")).to_be_visible()
    _rilascia_api(pagina)
    expect(pagina.locator("#messaggio-ponte")).to_contain_text("ISTRUZIONE RIDISEGNO")
    # 2) la risposta arriva mentre si è in un'altra sezione: avviso, e il messaggio è lì quando si torna
    prepara_trattenuto("ISTRUZIONE ALTROVE")
    _rilascia_api(pagina)
    expect(pagina.get_by_text("Messaggio del ponte pronto")).to_be_visible()
    pagina.get_by_role("button", name="Assistente AI").click()
    expect(pagina.locator("#messaggio-ponte")).to_contain_text("ISTRUZIONE ALTROVE")


def test_g38_02_concludi_resta_bloccato_durante_la_conclusione(pagina):
    """G38-02 (audit giro 38): sul commit congelato, se una voce della checklist finiva di salvarsi mentre la
    conclusione del primo avvio era in corso, il ridisegno della checklist riattivava «Concludi» (e la voce ridisegnata
    nasceva attiva): una seconda conclusione poteva partire. Ora la conclusione ha la sua chiave, che portano anche le
    voci, e chi aggiorna «Concludi» non scavalca il blocco."""
    pid = prepara(pagina, "tutor", completa=False)
    for t in OBBLIGATORI:
        post(pagina, f"/api/percorsi/{pid}/checklist", {"tipo": t, "esito": "non_pertinente", "nota": "preparazione del test"})
    facoltativo = next(t for t, i in mn.TIPI_DOCUMENTO.items() if not i["obbligatorio"])
    pagina.goto(pagina.url_base + "/")
    expect(pagina.get_by_role("heading", name="5. Documenti della scuola")).to_be_visible()
    concludi = pagina.get_by_role("button", name="Concludi")
    expect(concludi).to_be_enabled()
    pagina.evaluate("""() => {
        const originale = api; window.__originaleApi = originale; window.__sospese = []; window.__conclusioni = 0;
        window.api = (metodo, url, corpo) => {
            if (metodo === "GET" || !(url.includes("/checklist") || url.includes("/avvio-completato"))) return originale(metodo, url, corpo);
            if (url.includes("/avvio-completato")) window.__conclusioni++;
            return new Promise((ok, ko) => window.__sospese.push(() => originale(metodo, url, corpo).then(ok, ko)));
        };
    }""")
    voce = pagina.locator(f"fieldset[data-tipo='{facoltativo}']")
    voce.get_by_label("Se non lo hai: a chi richiederlo, oppure perché non serve").fill("segreteria")
    voce.get_by_role("button", name="Segna non disponibile").click()
    pagina.wait_for_function("() => window.__sospese.length === 1")
    concludi.click()
    pagina.wait_for_function("() => window.__conclusioni === 1")
    pagina.evaluate("async () => { window.__sospese[0](); await new Promise(r => setTimeout(r, 1000)); }")
    expect(voce).to_contain_text("Non disponibile — da richiedere a segreteria")   # la voce è stata ridisegnata
    try:
        concludi.click(timeout=1500)
        pagina.wait_for_timeout(500)
    except PlaywrightTimeout:
        pass
    assert pagina.evaluate("() => window.__conclusioni") == 1, "una seconda conclusione è partita mentre la prima era in corso"
    expect(concludi).to_be_disabled()
    expect(voce.get_by_role("button", name="Segna non disponibile")).to_be_disabled()   # la voce ridisegnata nasce bloccata
    altra = pagina.locator(f"fieldset[data-tipo='{OBBLIGATORI[0]}']")
    expect(altra.get_by_role("button", name="Non pertinente")).to_be_disabled()         # e le altre voci restano bloccate
    expect(pagina.get_by_text("Conclusione del primo avvio in corso").first).to_be_visible()
    pagina.evaluate("async () => { window.__sospese[1](); await new Promise(r => setTimeout(r, 1000)); window.api = window.__originaleApi; }")
    expect(pagina.get_by_role("heading", name="Scadenzario")).to_be_visible()


def test_g38_01_messaggio_del_ponte_resta_nel_suo_percorso(pagina):
    """G38-01, ciclo di vita del messaggio conservato: appartiene al percorso in cui è stato preparato (non compare in
    un altro), si presenta come «ultimo messaggio preparato» quando si riapre l'assistente e sparisce quando
    l'assistente viene spento."""
    prepara(pagina, "tutor")
    pid_b = post(pagina, "/api/percorsi", {"anno_scolastico": "2026/27", "tipo_posto": "sostegno", "data_presa_servizio": "2026-09-01",
                                           "nome_tutor": "Tutor P", "nome_neoassunto": "Neo B"})["id"]
    for t in OBBLIGATORI:
        post(pagina, f"/api/percorsi/{pid_b}/checklist", {"tipo": t, "esito": "non_pertinente", "nota": "preparazione del test"})
    post(pagina, f"/api/percorsi/{pid_b}/avvio-completato")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "ponte", "ai_privacy_ok": {"ponte": True}})
    pagina.goto(pagina.url_base + "/")
    expect(pagina.get_by_role("heading", name="Scadenzario")).to_be_visible()   # S.pid è impostato
    pid_a = pagina.evaluate("() => S.pid")
    assert pid_a
    pagina.get_by_role("button", name="Assistente AI").click()
    pagina.get_by_label("Cosa deve fare l'assistente").select_option("pianificatore")
    pagina.get_by_label("Istruzione (facoltativa)").fill("ISTRUZIONE DI A")
    pagina.get_by_role("button", name="Prepara messaggio").click()
    expect(pagina.locator("#messaggio-ponte")).to_contain_text("ISTRUZIONE DI A")
    altro = next(p["id"] for p in _percorsi(pagina) if p["id"] != pid_a)
    pagina.get_by_label("Percorso").select_option(altro)
    pagina.get_by_role("button", name="Assistente AI").click()
    expect(pagina.get_by_role("heading", name="Ponte copia-incolla")).to_be_visible()
    expect(pagina.locator("#messaggio-ponte")).to_have_count(0)
    pagina.get_by_label("Percorso").select_option(pid_a)
    pagina.get_by_role("button", name="Assistente AI").click()
    expect(pagina.locator("#messaggio-ponte")).to_contain_text("ISTRUZIONE DI A")
    expect(pagina.get_by_text("Ultimo messaggio preparato per questo percorso")).to_be_visible()
    pagina.get_by_role("button", name="Spegni l'assistente").click()
    pagina.get_by_role("button", name="Accendi l'assistente").click()
    expect(pagina.get_by_role("heading", name="Ponte copia-incolla")).to_be_visible()
    expect(pagina.locator("#messaggio-ponte")).to_have_count(0)


# ---------------------------------------------------------------- audit giro 39 (all'interfaccia, §4.1)

def test_g39_01_preparazione_tardiva_non_riporta_il_messaggio_dopo_lo_spegnimento(pagina):
    """G39-01 (audit giro 39): sul commit congelato, se l'assistente veniva spento mentre una preparazione del ponte
    era in corso, la risposta tardiva conservava di nuovo il messaggio, che ricompariva riaccendendo l'assistente. Ora
    la preparazione di un'epoca precedente allo spegnimento non conserva né mostra nulla."""
    prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "ponte", "ai_privacy_ok": {"ponte": True}})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    pagina.get_by_label("Cosa deve fare l'assistente").select_option("pianificatore")
    pagina.get_by_label("Istruzione (facoltativa)").fill("DOCUMENTO RISERVATO DI PROVA")
    pagina.evaluate("""() => {
        const originale = api; window.__originaleApi = originale; window.__sospese = [];
        window.api = (metodo, url, corpo) => {
            if (!url.endsWith("/ai/ponte/prepara")) return originale(metodo, url, corpo);
            const p = originale(metodo, url, corpo);       // il server risponde subito (assistente acceso), la risposta arriva al rilascio
            return new Promise((ok, ko) => window.__sospese.push(() => p.then(ok, ko)));
        };
    }""")
    pagina.get_by_role("button", name="Prepara messaggio").click()
    _attendi_sospesa(pagina)
    pagina.wait_for_timeout(500)   # il server ha già risposto: la risposta è trattenuta solo nel browser
    pagina.get_by_role("button", name="Spegni l'assistente").click()
    pagina.wait_for_function("() => S.stato.impostazioni.ai_attiva === false")
    pagina.get_by_role("button", name="Assistente AI").click()   # l'istruzione scritta è una bozza: la sezione si riapre
    expect(pagina.get_by_role("button", name="Accendi l'assistente")).to_be_visible()
    _rilascia_api(pagina)
    assert pagina.evaluate("() => messaggiPonte.size") == 0, "la risposta tardiva ha conservato il messaggio dopo lo spegnimento"
    pagina.get_by_role("button", name="Accendi l'assistente").click()
    expect(pagina.get_by_role("heading", name="Ponte copia-incolla")).to_be_visible()
    expect(pagina.locator("#messaggio-ponte")).to_have_count(0)


def test_g39_02_messaggio_conservato_con_il_suo_subagente(pagina):
    """G39-02 (audit giro 39): sul commit congelato, riaprendo l'assistente il messaggio conservato ricompariva ma il
    selettore tornava al primo subagente: la risposta, conforme allo schema del subagente usato, veniva respinta
    all'importazione. Ora il messaggio dice per quale subagente è stato preparato e la vista lo ripropone."""
    prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "ponte", "ai_privacy_ok": {"ponte": True}})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    pagina.get_by_label("Cosa deve fare l'assistente").select_option("pianificatore")
    pagina.get_by_role("button", name="Prepara messaggio").click()
    expect(pagina.locator("#messaggio-ponte")).to_be_visible()
    pagina.get_by_role("button", name="Scadenzario").click()
    expect(pagina.get_by_role("heading", name="Scadenzario")).to_be_visible()
    pagina.get_by_role("button", name="Assistente AI").click()
    expect(pagina.get_by_label("Cosa deve fare l'assistente")).to_have_value("pianificatore")
    pagina.get_by_label("Risposta della chat").fill(_punto_json("Domanda dal messaggio conservato?"))
    pagina.get_by_role("button", name="Importa la risposta").click()
    expect(pagina.get_by_text("1 proposte importate")).to_be_visible()
    expect(pagina.get_by_text("Ultimo messaggio preparato per questo percorso, per «pianificatore»")).to_be_visible()


# ---------------------------------------------------------------- audit giro 41 (all'interfaccia, §4.1)

def test_g41_01_ore_fuori_anno_segnalate_e_non_conteggiate(pagina):
    """G41-01 (audit giro 41): sul commit congelato 12 ore di laboratorio di un anno scolastico precedente davano
    «Soglia raggiunta.» senza alcun avviso. Ora non si contano, la riga è segnata e un avviso dice perché."""
    pid = prepara(pagina, "neoassunto")
    post(pagina, f"/api/percorsi/{pid}/ore", {"categoria": "laboratori", "data": "2026-11-01", "ore": 12, "descrizione": "anno prima"})
    # v27 (D-078): fuori dall'anno non si inserisce; ci si arriva cambiando l'anno scolastico del percorso
    r = pagina.request.patch(pagina.url_base + f"/api/percorsi/{pid}", data={"anno_scolastico": "2027/28"}, headers=H)
    assert r.ok, r.text()
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Ore").click()
    lab = pagina.locator("[data-categoria='laboratori']")
    expect(lab).to_contain_text("Mancano 12 ore alla soglia.")
    expect(pagina.locator("#ore-fuori-anno")).to_contain_text("fuori dall'anno scolastico 2027/28")
    expect(pagina.get_by_text("Fuori dall'anno scolastico: non conteggiata.")).to_be_visible()


def test_g41_02_ponte_mostra_cio_che_l_estrattore_non_ha_trovato(pagina):
    """G41-02 (audit giro 41): sul commit congelato importando una risposta dell'estrattore con «non_trovato» si
    leggeva solo «0 proposte importate». Ora compare anche ciò che l'assistente riferisce di non aver trovato."""
    prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "ponte", "ai_privacy_ok": {"ponte": True}})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    pagina.get_by_label("Cosa deve fare l'assistente").select_option("estrattore_scadenze")
    risposta = {"compiti": [], "non_trovato": ["scadenza della relazione finale"], "pagine_lette": [1]}
    pagina.get_by_label("Risposta della chat").fill(json.dumps(risposta))
    pagina.get_by_role("button", name="Importa la risposta").click()
    expect(pagina.get_by_text("0 proposte importate")).to_be_visible()
    expect(pagina.get_by_text("L'assistente riferisce di non aver trovato (da controllare sul documento): scadenza della relazione finale")).to_be_visible()


# ---------------------------------------------------------------- audit giro 42 (all'interfaccia, §4.1)

def test_g42_02_04_barra_ore_accessibile_e_ore_minime(pagina):
    """G42-04 (audit giro 42): sul commit congelato, con 7 ore di incontri la barra dichiarava aria-valuenow="7" su
    aria-valuemax="6" (valore fuori intervallo, non valido per WAI-ARIA). Ora il valore è limitato al massimo e
    aria-valuetext dice le ore effettive. G42-02, stessa forma: un'attività di 0,001 ore non compare come «0»."""
    pid = prepara(pagina, "neoassunto")
    post(pagina, f"/api/percorsi/{pid}/ore", {"categoria": "incontri", "data": "2026-10-01", "ore": 7, "descrizione": "incontro"})
    post(pagina, f"/api/percorsi/{pid}/ore", {"categoria": "laboratori", "data": "2026-10-02", "ore": 0.001, "descrizione": "minima"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Ore").click()
    barra = pagina.locator("[data-categoria='incontri'] [role='progressbar']")
    expect(barra).to_have_attribute("aria-valuemax", "6")
    expect(barra).to_have_attribute("aria-valuenow", "6")
    expect(barra).to_have_attribute("aria-valuetext", "7 ore registrate; limite ordinario 6 ore")
    riga = pagina.locator("tr", has_text="minima")
    # dal giro 44 (G44-02) una singola attività si mostra al millesimo: 0,001 resta «0,001», mai «0»
    expect(riga.locator("td").nth(2)).to_have_text("0,001")


# ---------------------------------------------------------------- audit giro 43 (all'interfaccia, §4.1)

def test_g43_02_contatore_mostra_ore_minime(pagina):
    """G43-02 (audit giro 43): sul commit congelato 0,001 ore di laboratorio comparivano come «0 ore su 12» perché il
    contatore le arrotondava a zero prima che l'interfaccia le formattasse. Ora: «meno di 0,01 ore su 12»."""
    pid = prepara(pagina, "neoassunto")
    post(pagina, f"/api/percorsi/{pid}/ore", {"categoria": "laboratori", "data": "2026-10-02", "ore": 0.001, "descrizione": "minima"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Ore").click()
    expect(pagina.locator("[data-categoria='laboratori']")).to_contain_text("meno di 0,01 ore su 12")


# ---------------------------------------------------------------- audit giro 44 (all'interfaccia, §4.1)

def test_g44_02_mancanti_e_attivita_esatte(pagina):
    """G44-02 (audit giro 44): sul commit congelato 11,99 ore di laboratorio davano «Mancano meno di 0,01 ore» (il
    deficit è 0,01) e un'attività di 11,999 ore compariva come «12» accanto a «soglia non raggiunta»."""
    pid = prepara(pagina, "neoassunto")
    post(pagina, f"/api/percorsi/{pid}/ore", {"categoria": "laboratori", "data": "2026-10-02", "ore": 11.99, "descrizione": "lab"})
    post(pagina, f"/api/percorsi/{pid}/ore", {"categoria": "online", "data": "2026-10-02", "ore": 11.999, "descrizione": "quasi dodici"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Ore").click()
    expect(pagina.locator("[data-categoria='laboratori']")).to_contain_text("Mancano 0,01 ore alla soglia.")
    expect(pagina.locator("tr", has_text="quasi dodici")).to_contain_text("11,999")


# ---------------------------------------------------------------- audit giro 45 (all'interfaccia, §4.1)

def test_g45_02_ore_mostrate_senza_secondo_arrotondamento(pagina):
    """G45-02 (audit giro 45): sul commit congelato un'attività di 11,9999 ore compariva come «12», e ore mancanti
    di 0,011 come «0,01». Ora la durata e le ore mancanti si mostrano come sono."""
    pid = prepara(pagina, "neoassunto")
    post(pagina, f"/api/percorsi/{pid}/ore", {"categoria": "online", "data": "2026-10-02", "ore": 11.9999, "descrizione": "quasi"})
    post(pagina, f"/api/percorsi/{pid}/ore", {"categoria": "laboratori", "data": "2026-10-02", "ore": 11.989, "descrizione": "lab"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Ore").click()
    expect(pagina.locator("tr", has_text="quasi").locator("td").nth(2)).to_have_text("11,9999")
    expect(pagina.locator("[data-categoria='laboratori']")).to_contain_text("Mancano 0,011 ore alla soglia.")


# ---------------------------------------------------------------- audit giro 48 (all'interfaccia, §4.1)

def _backup_di_un_altro_computer(tmp_path):
    from tutorprova import esporta
    altro = Archivio(tmp_path / "altro.sqlite3")
    dominio.imposta_profilo(altro, "tutor", "Maria Rossi")
    p = dominio.crea_percorso(altro, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                               "nome_neoassunto": "Luca Bianchi"})
    for tipo in OBBLIGATORI:
        dominio.imposta_checklist(altro, p["id"], tipo, "non_disponibile", "da richiedere")
    dominio.completa_avvio(altro, p["id"])
    f = tmp_path / "backup.json"
    f.write_text(json.dumps(esporta.backup_json(altro), ensure_ascii=False), encoding="utf-8")
    altro.chiudi()
    return f


def test_g48_04_ripristino_blocca_l_intera_schermata(pagina, tmp_path):
    """G48-04 (audit giro 48): sul commit congelato, durante il ripristino di un backup il nome del profilo restava
    scrivibile e quello che vi si scriveva spariva all'arrivo della risposta (I13). Ora tutta la schermata è bloccata
    fino al cambio di schermata."""
    f = _backup_di_un_altro_computer(tmp_path)
    pagina.goto(pagina.url_base + "/")
    expect(pagina.get_by_role("heading", name="1. Chi sei?")).to_be_visible()
    scheda = pagina.locator(".scheda", has_text="Oppure: ripristina un backup")
    scheda.locator("input[type=file]").set_input_files(str(f))
    _trattieni_api(pagina, "/api/ripristina")
    scheda.get_by_role("button", name="Ripristina").click()
    expect(pagina.locator("#nome")).to_be_disabled()
    expect(pagina.get_by_label("Tutor", exact=True)).to_be_disabled()
    expect(pagina.get_by_role("button", name="Avanti")).to_be_disabled()
    assert not _scrivi_durante_attesa(pagina.locator("#nome"), "scritto durante il ripristino")
    _rilascia_api(pagina)
    expect(pagina.get_by_text("Tutor: Maria Rossi")).to_be_visible()


def test_g48_04_creazione_del_profilo_blocca_il_ripristino(pagina):
    """G48-04, stessa forma: mentre si crea il profilo il riquadro del ripristino non è utilizzabile."""
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_label("Tutor", exact=True).check()
    pagina.get_by_label("Il tuo nome").fill("Maria")
    _trattieni_api(pagina, "/api/profilo")
    pagina.get_by_role("button", name="Avanti").click()
    scheda = pagina.locator(".scheda", has_text="Oppure: ripristina un backup")
    expect(scheda.get_by_role("button", name="Ripristina")).to_be_disabled()
    expect(scheda.locator("input[type=file]")).to_be_disabled()
    _rilascia_api(pagina)
    expect(pagina.get_by_role("heading", name="2. Da dove si parte?")).to_be_visible()


def test_g48_04_importazione_blocca_nuovo_percorso(pagina, tmp_path):
    """G48-04, altra occorrenza indicata dal revisore: durante l'importazione dal collega «Nuovo percorso» (fuori dal
    riquadro dell'importazione) non è utilizzabile."""
    pagina.rifiuti_attesi = True
    post(pagina, "/api/profilo", {"ruolo": "neoassunto", "nome": "Io"})
    pagina.goto(pagina.url_base + "/")
    expect(pagina.get_by_role("heading", name="2. Da dove si parte?")).to_be_visible()
    pagina.get_by_role("button", name="Ho ricevuto un percorso dal collega").click()
    pagina.get_by_label("Cartella di scambio").fill(str(tmp_path / "vuota"))
    _trattieni_api(pagina, "/api/scambio/importa")
    pagina.get_by_role("button", name="Importa il percorso").click()
    expect(pagina.get_by_role("button", name="Nuovo percorso", exact=True)).to_be_disabled()
    _rilascia_api(pagina)
    expect(pagina.locator("p.errore[role=alert]").last).to_contain_text("La cartella")
    expect(pagina.get_by_role("button", name="Nuovo percorso", exact=True)).to_be_enabled()


def test_g48_04_conclusione_blocca_le_note_delle_voci(pagina):
    """G48-04, stessa forma al passo 5: durante «Concludi» nessun campo delle voci accetta testo."""
    pid = prepara(pagina, "tutor", completa=False)
    for t in OBBLIGATORI:
        post(pagina, f"/api/percorsi/{pid}/checklist", {"tipo": t, "esito": "non_pertinente", "nota": "preparazione"})
    pagina.goto(pagina.url_base + "/")
    expect(pagina.get_by_role("heading", name="5. Documenti della scuola")).to_be_visible()
    concludi = pagina.get_by_role("button", name="Concludi")
    expect(concludi).to_be_enabled()
    campi = pagina.locator("#contenuto input[type=text], #contenuto textarea")
    assert campi.count() > 0
    _trattieni_api(pagina, "/avvio-completato")
    concludi.click()
    for i in range(campi.count()):
        expect(campi.nth(i)).to_be_disabled()
    _rilascia_api(pagina)
    expect(pagina.get_by_role("heading", name="Scadenzario")).to_be_visible()


def test_g48_05_ripristino_dice_cosa_non_recupera(pagina):
    """G48-05 (audit giro 48): sul commit congelato il testo diceva che il programma ripartiva «con tutti i tuoi dati»,
    mentre il backup non contiene i file dei documenti."""
    pagina.goto(pagina.url_base + "/")
    scheda = pagina.locator(".scheda", has_text="Oppure: ripristina un backup")
    expect(scheda).to_contain_text("ma non i file originali dei documenti")
    expect(scheda).not_to_contain_text("tutti i tuoi dati")


def test_g48_un_controllo_porta_piu_chiavi(pagina):
    """D-072 (b), meccanismo isolato: un controllo legato a due operazioni è bloccato da ciascuna. Dal giro 48
    «Concludi» blocca tutta la schermata (G48-04), quindi il test end-to-end di G38-02 non distingue più se un
    controllo conserva tutte le sue chiavi: questo sì."""
    prepara(pagina, "tutor")
    pagina.goto(pagina.url_base + "/")
    expect(pagina.get_by_role("heading", name="Scadenzario")).to_be_visible()
    esito = pagina.evaluate("""async () => {
        const b = h("button", {}, "prova"); document.body.append(b);
        legaControllo("prova-1", b); legaControllo("prova-2", b);
        const durante = [];
        for (const k of ["prova-1", "prova-2"]) await bloccaDurante([], async () => { durante.push(b.disabled); }, "t", k);
        b.remove();
        return [b.dataset.chiaveOp, durante];
    }""")
    assert esito == ["prova-1 prova-2", [True, True]], esito


class _PortachiaviSicuroFinto:
    """Un portachiavi che conserva davvero le chiavi (in memoria), dichiarato sicuro dal test."""

    def __init__(self):
        self.dati = {}

    def set_password(self, s, u, p):
        self.dati[(s, u)] = p

    def get_password(self, s, u):
        return self.dati.get((s, u))

    def delete_password(self, s, u):
        self.dati.pop((s, u), None)


def _apri_assistente(pagina):
    prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "openai"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()


def test_g60_02_chiave_di_sessione_non_dichiarata_salvata(pagina, monkeypatch):
    """G60-02 (audit giro 60): sul commit congelato una chiave rimasta solo nella memoria della sessione era presentata
    come «Una chiave è salvata»."""
    monkeypatch.setattr(chiavi, "_kr", lambda: None)
    _apri_assistente(pagina)
    pagina.get_by_label("Chiave API").fill("sk-prova-di-sessione")
    pagina.get_by_role("button", name="Salva la chiave").click()
    expect(pagina.get_by_text(SOLO_SESSIONE)).to_be_visible()
    expect(pagina.get_by_text("Una chiave è salvata (non viene mai mostrata).")).to_have_count(0)


def test_g60_02_chiave_nel_portachiavi_dichiarata_salvata(pagina, monkeypatch):
    """Protettivo: con un portachiavi sicuro che conserva la chiave, la frase resta «Una chiave è salvata»."""
    kr = _PortachiaviSicuroFinto()
    monkeypatch.setattr(chiavi, "_kr", lambda: kr)
    _apri_assistente(pagina)
    pagina.get_by_label("Chiave API").fill("sk-prova-salvata")
    pagina.get_by_role("button", name="Salva la chiave").click()
    expect(pagina.get_by_text("Una chiave è salvata (non viene mai mostrata).")).to_be_visible()
    expect(pagina.get_by_text(SOLO_SESSIONE)).to_have_count(0)
    assert list(kr.dati.values()) == ["sk-prova-salvata"]


def test_g60_01_elimina_senza_portachiavi_avvisa(pagina, monkeypatch):
    """G60-01 (audit giro 60): sul commit congelato, senza portachiavi raggiungibile, «Elimina la chiave» toglieva la
    chiave della sessione e non diceva nulla di una chiave salvata in precedenza, che può tornare."""
    monkeypatch.setattr(chiavi, "_kr", lambda: None)
    _apri_assistente(pagina)
    pagina.get_by_label("Chiave API").fill("sk-prova-da-eliminare")
    pagina.get_by_role("button", name="Salva la chiave").click()
    expect(pagina.get_by_text(SOLO_SESSIONE)).to_be_visible()
    # anche l'avviso del salvataggio contiene la frase: lo si toglie, così resta solo quello dell'eliminazione
    pagina.evaluate("document.getElementById('messaggi').replaceChildren()")
    pagina.get_by_role("button", name="Elimina la chiave").click()
    expect(pagina.get_by_role("alert").filter(has_text="potrebbe essere ancora lì")).to_be_visible()
    # G61-02: senza portachiavi non si dichiara «Nessuna chiave salvata», ma che non si può verificare
    expect(pagina.get_by_text(NON_VERIFICABILE)).to_be_visible()


class _PortachiaviIrraggiungibile:
    """Il portachiavi c'è ma ogni lettura fallisce (bloccato, servizio fermo)."""

    def set_password(self, s, u, p):
        raise RuntimeError("portachiavi non raggiungibile")

    def get_password(self, s, u):
        raise RuntimeError("portachiavi non raggiungibile")

    def delete_password(self, s, u):
        raise RuntimeError("portachiavi non raggiungibile")


def test_g61_02_portachiavi_non_leggibile_non_e_nessuna_chiave(pagina, monkeypatch):
    """G61-02 (audit giro 61): sul commit congelato, se il portachiavi non si poteva leggere, l'interfaccia scriveva
    «Nessuna chiave salvata.» e nascondeva «Elimina la chiave», mentre una chiave salvata prima poteva esserci."""
    monkeypatch.setattr(chiavi, "_kr", lambda: _PortachiaviIrraggiungibile())
    _apri_assistente(pagina)
    expect(pagina.get_by_text(NON_VERIFICABILE)).to_be_visible()
    expect(pagina.get_by_text("potrebbe essere ancora nel portachiavi")).to_be_visible()
    expect(pagina.get_by_text("Nessuna chiave salvata.")).to_have_count(0)
    expect(pagina.get_by_role("button", name="Elimina la chiave")).to_be_visible()


def test_g61_02_assenza_verificata_resta_nessuna_chiave(pagina, monkeypatch):
    """Protettivo: con il portachiavi leggibile e vuoto, «Nessuna chiave salvata.» e nessun comando di eliminazione."""
    kr = _PortachiaviSicuroFinto()
    monkeypatch.setattr(chiavi, "_kr", lambda: kr)
    _apri_assistente(pagina)
    expect(pagina.get_by_text("Nessuna chiave salvata.")).to_be_visible()
    expect(pagina.get_by_text(NON_VERIFICABILE)).to_have_count(0)
    expect(pagina.get_by_role("button", name="Elimina la chiave")).to_have_count(0)


def test_g61_02_sessione_con_chiave_salvata_avvisa_che_tornera(pagina, monkeypatch):
    """G61-02, stessa forma: con una chiave di sessione e un'altra ancora salvata nel portachiavi, si dice che quella
    salvata tornerà attiva alla chiusura."""
    kr = _PortachiaviSicuroFinto()
    kr.dati[(chiavi.APP_SLUG, "openai")] = "sk-prova-salvata-prima"
    monkeypatch.setattr(chiavi, "_kr", lambda: kr)
    chiavi._SESSIONE["openai"] = "sk-prova-di-sessione"
    _apri_assistente(pagina)
    expect(pagina.get_by_text(SOLO_SESSIONE)).to_be_visible()
    expect(pagina.get_by_text("tornerà attiva alla chiusura del programma")).to_be_visible()


class _CancellaPoiNonLegge:
    """Il portachiavi cancella la chiave, poi ogni lettura fallisce: l'eliminazione risponde 503, ma lo stato è
    cambiato."""

    def __init__(self):
        self.valore = "sk-prova-salvata"
        self.rotto = False

    def get_password(self, s, u):
        if self.rotto:
            raise RuntimeError("lettura non riuscita")
        return self.valore

    def set_password(self, s, u, p):
        self.valore = p

    def delete_password(self, s, u):
        self.valore = None
        self.rotto = True


def test_g62_01_eliminazione_fallita_rilegge_lo_stato(pagina, monkeypatch):
    """G62-01 (audit giro 62): sul commit congelato, dopo un'eliminazione fallita (503) la sezione non si rileggeva e
    continuava a dire «Una chiave è salvata», anche se lo stato era cambiato."""
    kr = _CancellaPoiNonLegge()
    monkeypatch.setattr(chiavi, "_kr", lambda: kr)
    pagina.stati_attesi = (503,)   # il 503 è voluto
    _apri_assistente(pagina)
    expect(pagina.get_by_text("Una chiave è salvata (non viene mai mostrata).")).to_be_visible()
    pagina.get_by_role("button", name="Elimina la chiave").click()
    expect(pagina.get_by_role("alert").filter(has_text="Non riesco a confermare l'eliminazione")).to_be_visible()
    expect(pagina.get_by_text(NON_VERIFICABILE)).to_be_visible()
    expect(pagina.get_by_text("Una chiave è salvata (non viene mai mostrata).")).to_have_count(0)


def test_g68_01_voce_vuota_non_nasconde_la_chiave_salvata(pagina):
    """G68-01 (audit giro 68): sul commit congelato, con una voce vuota nel primo portachiavi e una chiave nel secondo,
    l'interfaccia scriveva «Nessuna chiave salvata.» e non offriva «Elimina la chiave». Percorso reale: il portachiavi
    attivo si imposta con keyring.set_keyring, senza sostituire `_kr`."""
    import keyring
    from keyring.backend import KeyringBackend
    from keyring.backends.chainer import ChainerBackend

    class Sistema(KeyringBackend):
        priority = 1

        def __init__(self, valore=None):
            super().__init__()
            self.valore = valore

        def get_password(self, s, u):
            return self.valore

        def set_password(self, s, u, p):
            self.valore = p

        def delete_password(self, s, u):
            self.valore = None
    Sistema.__module__ = "keyring.backends.SecretService"

    class Catena(ChainerBackend):
        def __init__(self, figli):
            self._figli = figli

        @property
        def backends(self):
            return self._figli

    originale = keyring.get_keyring()
    keyring.set_keyring(Catena([Sistema(""), Sistema("sk-nel-secondo")]))
    try:
        _apri_assistente(pagina)
        expect(pagina.get_by_text("c'è una voce salvata per questo servizio")).to_be_visible()
        expect(pagina.get_by_text("Nessuna chiave salvata.")).to_have_count(0)
        expect(pagina.get_by_role("button", name="Elimina la chiave")).to_be_visible()
    finally:
        keyring.set_keyring(originale)


def test_g69_03_avviso_privacy_di_ollama_distingue_locale_e_cloud(pagina):
    """G69-03 (audit giro 69): sul commit congelato l'avviso diceva che Ollama è «un servizio esterno su internet»."""
    prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "ollama"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    pagina.get_by_label("Cosa vuoi chiedere?").fill("Elenca le scadenze")
    pagina.get_by_role("button", name="Invia la richiesta all'assistente").click()
    dlg = pagina.get_by_role("dialog")
    expect(dlg).to_contain_text("vengono elaborati sul tuo computer")
    # G70-02 (audit giro 70): anche l'avvertenza sui modelli «cloud» deve esserci
    expect(dlg).to_contain_text("se scegli un modello «cloud» di Ollama, invece, vengono inviati ai server di Ollama")
    expect(dlg).not_to_contain_text("un servizio esterno su internet")


def test_g69_01_sessione_con_voce_salvata_inutilizzabile_non_tornera(pagina):
    """G69-01 (audit giro 69): con una chiave di sessione e una voce salvata non utilizzabile (caratteri non ammessi)
    non si deve dire che quella salvata «tornerà attiva». Percorso reale (keyring.set_keyring)."""
    import keyring
    from keyring.backend import KeyringBackend

    class Sistema(KeyringBackend):
        priority = 1

        def __init__(self, valore=None):
            super().__init__()
            self.valore = valore

        def get_password(self, s, u):
            return self.valore

        def set_password(self, s, u, p):
            self.valore = p

        def delete_password(self, s, u):
            self.valore = None
    Sistema.__module__ = "keyring.backends.SecretService"

    originale = keyring.get_keyring()
    keyring.set_keyring(Sistema("sk-prova con spazio"))
    chiavi._SESSIONE["openai"] = "sk-di-sessione-1234567890"
    try:
        _apri_assistente(pagina)
        expect(pagina.get_by_text(SOLO_SESSIONE)).to_be_visible()
        expect(pagina.get_by_text("che il programma non riesce a usare: eliminala, poi salva")).to_be_visible()
        expect(pagina.get_by_text("tornerà attiva alla chiusura del programma")).to_have_count(0)
    finally:
        keyring.set_keyring(originale)
        chiavi._SESSIONE.clear()


def test_collaudo_g7_indirizzo_di_ollama_dall_interfaccia(pagina):
    """Collaudo B, riga G7 (5/12/2026; D-109): l'indirizzo di Ollama non era impostabile dall'interfaccia (solo API).
    Ora c'è il campo, con la regola del server: un indirizzo di rete è rifiutato con il motivo, uno locale è salvato."""
    pagina.rifiuti_attesi = True   # il rifiuto dell'indirizzo di rete è una risposta 400 attesa
    prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "ollama"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    campo = pagina.get_by_label("Indirizzo di Ollama")
    expect(campo).to_have_value("http://127.0.0.1:11434")

    def url_salvato():
        return pagina.request.get(pagina.url_base + "/api/stato").json()["impostazioni"]["ollama_url"]

    campo.fill("http://192.168.1.10:11434")
    pagina.get_by_role("button", name="Salva la scelta").click()
    expect(pagina.get_by_text("indica un indirizzo sul tuo computer").first).to_be_visible()
    assert url_salvato() == "http://127.0.0.1:11434"

    pagina.get_by_label("Indirizzo di Ollama").fill("http://127.0.0.1:11500")
    pagina.get_by_role("button", name="Salva la scelta").click()
    expect(pagina.get_by_text("Scelta salvata.").first).to_be_visible()
    assert url_salvato() == "http://127.0.0.1:11500"
    expect(pagina.get_by_label("Indirizzo di Ollama")).to_have_value("http://127.0.0.1:11500")


def test_collaudo_g7_campo_indirizzo_solo_per_ollama(pagina):
    """Collaudo B, riga G7: il campo dell'indirizzo compare solo quando il servizio salvato è Ollama."""
    prepara(pagina, "tutor")
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "openai"})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    expect(pagina.get_by_role("heading", name="Chiave API di OpenAI")).to_be_visible()
    expect(pagina.get_by_label("Indirizzo di Ollama")).to_have_count(0)


def test_collaudo_c5_filtro_quelli_che_aggiorno_io(pagina):
    """Collaudo C5 (D-111): il filtro si chiama «Solo quelli che aggiorno io» e, per il tutor, mostra i compiti di cui
    può cambiare lo stato: Tutor, Entrambi e Scuola; non quelli del neoassunto. Il vecchio nome non c'è più."""
    pid = prepara(pagina, "tutor")
    lista = compiti(pagina, pid)
    pagina.goto(pagina.url_base + "/")
    expect(pagina.get_by_label("Solo i miei")).to_have_count(0)
    pagina.get_by_label("Solo quelli che aggiorno io").check()
    for c in lista:
        atteso = c["proprietario"] in ("tutor", "entrambi", "scuola")
        assert (riga(pagina, c["id"]).count() == 1) == atteso, (c["titolo"], c["proprietario"])
    assert any(c["proprietario"] == "scuola" for c in lista), "il modello nazionale deve avere compiti della Scuola"


def _proposta_con_scadenza(pagina, pid, scadenza, titolo="Illustrare in plenaria il processo di valutazione"):
    post(pagina, "/api/impostazioni", {"ai_attiva": True, "ai_servizio": "ponte"})
    risposta = {"compiti": [{"titolo": titolo, "descrizione": "", "proprietario": "scuola", "fase": "avvio",
                             "scadenza": scadenza, "consegna_a": "", "citazione": None}],
                "non_trovato": [], "pagine_lette": []}
    post(pagina, f"/api/percorsi/{pid}/ai/ponte/importa", {"subagente": "estrattore_scadenze", "testo": json.dumps(risposta)})
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Assistente AI").click()
    return pagina.locator(".proposta")


def test_collaudo_g2_proposta_con_scadenza_fuori_anno_segnalata(pagina):
    """Collaudo C, riga G2 (7/12/2026; D-113): un modulo dell'anno prima porta una data del 2025 in un percorso 2026/27.
    La proposta lo segnala accanto alla scadenza (senza bloccare), l'avviso segue la data corretta a mano, e dopo
    l'approvazione la riga dello Scadenzario lo ripete; un compito con data nell'anno non ha l'avviso."""
    pid = prepara(pagina, "tutor")
    prop = _proposta_con_scadenza(pagina, pid, "2025-12-22")
    avviso = prop.locator(".avviso-fuori-anno")
    expect(avviso).to_be_visible()
    expect(avviso).to_contain_text("fuori dall'anno scolastico 2026/27 del percorso")
    prop.get_by_label("Scadenza").fill("15/03/2027")
    expect(avviso).to_be_hidden()
    prop.get_by_label("Scadenza").fill("22/12/2025")
    expect(avviso).to_be_visible()
    prop.get_by_role("button", name="Approva").click()
    for _ in range(50):   # l'approvazione è asincrona: si attende che il compito sia nei dati
        lista = compiti(pagina, pid)
        nuovo = next((c for c in lista if c["titolo"].startswith("Illustrare in plenaria")), None)
        if nuovo:
            break
        pagina.wait_for_timeout(100)
    assert nuovo, "la proposta approvata non è diventata un compito"
    assert nuovo["scadenza"] == "2025-12-22"   # non bloccata: solo segnalata
    pagina.get_by_role("button", name="Scadenzario").click()
    expect(riga(pagina, nuovo["id"]).locator(".avviso-fuori-anno")).to_contain_text("Fuori dall'anno scolastico")
    dentro = next(c for c in lista if c["scadenza"] == "2027-08-31")
    expect(riga(pagina, dentro["id"])).to_be_visible()
    expect(riga(pagina, dentro["id"]).locator(".avviso-fuori-anno")).to_have_count(0)


def test_collaudo_g2_compito_a_mano_con_data_fuori_anno_segnalato(pagina):
    """D-113, stessa regola per il compito inserito a mano: avviso mentre si scrive la data, nessun blocco."""
    prepara(pagina, "tutor")
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Nuovo compito").click()
    dlg = pagina.get_by_role("dialog")
    scad = dlg.get_by_label("Scadenza (lascia vuoto se non è indicata)")
    avviso = dlg.locator(".avviso-fuori-anno")
    expect(avviso).to_be_hidden()
    scad.fill("10/09/2027")
    expect(avviso).to_be_visible()
    scad.fill("10/09/2026")
    expect(avviso).to_be_hidden()
    scad.fill("31/08/2027")
    expect(avviso).to_be_hidden()


def test_d116_informazioni_mostrano_la_cartella_dei_dati(pagina):
    """D-116 (prova MSIX): Impostazioni → Informazioni dice dove stanno i dati (nel pacchetto dello Store è una
    cartella nascosta che l'utente non troverebbe da solo)."""
    prepara(pagina, "tutor")
    attesa = pagina.request.get(pagina.url_base + "/api/stato").json()["cartella_dati"]
    pagina.goto(pagina.url_base + "/")
    pagina.get_by_role("button", name="Impostazioni").click()
    expect(pagina.get_by_text("Cartella dei dati")).to_be_visible()
    expect(pagina.locator(".percorso-dati")).to_have_text(attesa)
    assert attesa
