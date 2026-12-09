"""Rotte HTTP (JSON). Il ruolo viene sempre dalla tabella profilo, mai dal client.

Le rotte non contengono regole di dominio: chiamano `dominio`, `documenti`, `esporta`, `scambio` e
`ai.*`, che rifiutano con `ErroreDominio` (messaggio in italiano, già reso in JSON da `server.py`).
"""

from __future__ import annotations

import errno
import functools
import io
import json
import logging
import tempfile
from datetime import datetime, timezone
from pathlib import Path

from flask import jsonify, request, send_file
from werkzeug.exceptions import HTTPException

from . import APP_NAME, APP_VERSION, EDITORE, config, dominio, documenti, esporta, scambio
from . import modello_nazionale as mn
from .ai import chiavi, coordinatore, ponte, proposte, servizi, subagenti
from .db import Archivio
from .dominio import ErroreDominio

log = logging.getLogger("tutorprova")

LICENZA = "Licenza proprietaria Emme Studio (tutti i diritti riservati)."
SERVIZI_AI = [
    {"id": "ponte", "nome": "Ponte copia-incolla (nessuna chiave, nessun invio dal programma)", "in_rete": False,
     "avviso_copia": True},
    {"id": "openai", "nome": "OpenAI", "in_rete": True},
    {"id": "anthropic", "nome": "Anthropic", "in_rete": True},
    # G10-06 (audit giro 10): i termini aggiuntivi di Gemini API ammettono solo i servizi a pagamento per le
    # applicazioni messe a disposizione di utenti nel SEE, in Svizzera e nel Regno Unito
    {"id": "gemini", "nome": "Google Gemini (nel SEE i termini Google chiedono i servizi a pagamento: vedi la guida)",
     "in_rete": True},
    # G2-04 (audit giro 2): l'API locale di Ollama può usare anche modelli cloud, quindi l'avviso privacy vale
    # anche per Ollama: un indirizzo locale non garantisce che l'elaborazione resti sul computer.
    {"id": "ollama", "nome": "Ollama (installato sul tuo computer; i modelli «cloud» inviano i dati in rete)",
     "in_rete": True},
]
# Impostazioni modificabili dall'interfaccia e pubbliche. Le chiavi API non ci sono mai (C29).
def _consenso(imp: dict, servizio: str) -> bool:
    """G3-08: vale solo il booleano True salvato per quel servizio."""
    consensi = imp.get("ai_privacy_ok")
    return isinstance(consensi, dict) and consensi.get(servizio) is True


IMPOSTAZIONI_PUBBLICHE = ("ai_attiva", "ai_servizio", "ai_modello", "ollama_url", "ai_privacy_ok")


def _ora() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def _iso_mtime(p: Path) -> str | None:
    try:
        return datetime.fromtimestamp(p.stat().st_mtime, timezone.utc).replace(microsecond=0).isoformat()
    except OSError:
        return None


def registra(app) -> None:
    app.config.setdefault("SINCRONIZZAZIONE", {})

    def arch() -> Archivio:
        return app.config["ARCHIVIO"]

    def ruolo() -> str:
        return dominio.ruolo_corrente(arch())

    def corpo() -> dict:
        # G49-02 (audit giro 49): stessa decodifica rigorosa degli altri ingressi (dominio.carica_json), non quella
        # predefinita di Flask, che accetta chiavi ripetute, NaN e numeri infiniti
        grezzo = request.get_data(cache=True)
        if not grezzo:
            return {}
        if not request.is_json:
            raise ErroreDominio("La richiesta non è valida: era atteso un oggetto JSON.")
        try:
            d = dominio.carica_json(grezzo.decode("utf-8"))
        except (UnicodeDecodeError, ValueError):
            raise ErroreDominio("La richiesta contiene un JSON non valido o non univoco (per esempio una chiave "
                                "ripetuta).") from None
        if not isinstance(d, dict):
            raise ErroreDominio("La richiesta non è valida: era atteso un oggetto JSON.")
        return d

    # ------------------------------------------------------------ errori

    @app.errorhandler(Exception)
    def _imprevisto(e: Exception):
        if isinstance(e, HTTPException):
            messaggi = {404: "Pagina o risorsa non trovata.", 405: "Operazione non consentita su questo indirizzo.",
                        413: "Il file è troppo grande.", 400: "Richiesta non valida."}
            return jsonify(errore=messaggi.get(e.code, "Richiesta non gestibile.")), e.code or 400
        # G7-03 (audit giro 7): nel registro e nel log vanno il tipo dell'errore e i punti del codice, mai il testo
        # dell'eccezione (una libreria può metterci un'intestazione con la chiave API) né l'indirizzo con i parametri
        scritto = False
        try:
            import traceback
            from .avvio import scrivi_registro
            rotta = request.url_rule.rule if request.url_rule else "(rotta non riconosciuta)"
            # solo file, riga e funzione: anche la riga di codice può contenere un valore letterale
            punti = "".join(f'  File "{fs.filename}", line {fs.lineno}, in {fs.name}\n'
                            for fs in traceback.extract_tb(e.__traceback__))
            log.error("Errore imprevisto in %s %s: %s", request.method, rotta, type(e).__name__)
            scritto = scrivi_registro(f"Errore imprevisto in {request.method} {rotta}: {type(e).__name__} (testo "
                                      f"dell'errore omesso: può contenere dati riservati)\n{punti}")
        except Exception:  # noqa: BLE001 - il registro non deve mai peggiorare la risposta
            pass
        # G58-03 (audit giro 58): si dice che i dettagli sono nel registro solo se la scrittura è riuscita
        # D-116: si dice dove trovare la cartella dei dati (nel pacchetto dello Store è una cartella nascosta)
        dove = ("I dettagli sono stati scritti nel registro (registro.log nella cartella dei dati, indicata in "
                "Impostazioni → Informazioni)." if scritto is True
                else "Non è stato possibile scrivere i dettagli nel registro (registro.log nella cartella dei dati).")
        return jsonify(errore="Si è verificato un errore imprevisto del programma. " + dove), 500

    # ------------------------------------------------------------ stato, profilo

    def impostazioni_pubbliche() -> dict:
        imp = config.leggi_impostazioni()
        imp.setdefault("ai_privacy_ok", {})
        return {k: imp.get(k) for k in IMPOSTAZIONI_PUBBLICHE}

    def percorso_json(p: dict, r: str | None) -> dict:
        p = dict(p)
        p["puo_modificare_dati"] = r is not None and p["creato_da"] == r
        return p

    @app.get("/api/stato")
    def api_stato():
        a = arch()
        prof = dominio.leggi_profilo(a)
        r = prof["ruolo"] if prof else None
        return jsonify(
            app=APP_NAME, versione=APP_VERSION, editore=EDITORE, licenza=LICENZA,
            cartella_dati=str(config.percorso_reale(config.cartella_dati())),  # D-116: il percorso reale, anche nel pacchetto
            profilo=prof, percorsi=[percorso_json(p, r) for p in dominio.elenco_percorsi(a)],
            impostazioni=impostazioni_pubbliche(), servizi=SERVIZI_AI,
            subagenti=[{"nome": n, "descrizione": s["descrizione"], "usa_documenti": s["usa_documenti"]}
                       for n, s in subagenti.SUBAGENTI.items()],
            fasi=mn.FASI, proprietari=list(dominio.PROPRIETARI), stati=list(dominio.STATI),
            tipi_documento=mn.TIPI_DOCUMENTO,
            categorie_ore={c: {"regola": i["regola"], "ore": i["ore"]} for c, i in mn.ORE_NAZIONALI.items()},
            categorie_del_ruolo=sorted(dominio.CATEGORIE_DEL_RUOLO[r]) if r else [])

    @app.post("/api/profilo")
    def api_profilo():
        d = corpo()
        return jsonify(dominio.imposta_profilo(arch(), d.get("ruolo"), d.get("nome")))

    # ------------------------------------------------------------ percorsi

    @app.get("/api/percorsi")
    def api_percorsi():
        r = ruolo()
        return jsonify([percorso_json(p, r) for p in dominio.elenco_percorsi(arch())])

    @app.post("/api/percorsi")
    def api_percorso_crea():
        r = ruolo()
        return jsonify(percorso_json(dominio.crea_percorso(arch(), r, corpo()), r)), 201

    @app.get("/api/percorsi/<pid>")
    def api_percorso(pid):
        return jsonify(percorso_json(dominio.leggi_percorso(arch(), pid), ruolo()))

    @app.patch("/api/percorsi/<pid>")
    def api_percorso_aggiorna(pid):
        r = ruolo()
        return jsonify(percorso_json(dominio.aggiorna_percorso(arch(), r, pid, corpo()), r))

    # ------------------------------------------------------------ compiti

    @app.get("/api/percorsi/<pid>/compiti")
    def api_compiti(pid):
        a = arch()
        dominio.leggi_percorso(a, pid)
        return jsonify(dominio.elenco_compiti(a, ruolo(), pid))

    @app.post("/api/percorsi/<pid>/compiti")
    def api_compito_crea(pid):
        return jsonify(dominio.crea_compito(arch(), ruolo(), pid, corpo())), 201

    @app.patch("/api/compiti/<cid>")
    def api_compito_modifica(cid):
        return jsonify(dominio.modifica_compito(arch(), ruolo(), cid, corpo()))

    @app.post("/api/compiti/<cid>/stato")
    def api_compito_stato(cid):
        return jsonify(dominio.cambia_stato(arch(), ruolo(), cid, corpo().get("stato")))

    # ------------------------------------------------------------ ore

    @app.get("/api/percorsi/<pid>/ore")
    def api_ore(pid):
        a = arch()
        r = ruolo()
        p = dominio.leggi_percorso(a, pid)
        righe = a.righe("SELECT * FROM attivita_oraria WHERE percorso_id = ? AND eliminata = 0 "
                        "ORDER BY data, rowid", (pid,))
        for x in righe:
            x["puo_eliminare"] = x["registrata_da"] == r
            x["fuori_anno"] = not dominio.data_nell_anno(x["data"], p["anno_scolastico"])  # G41-01
        return jsonify(attivita=righe, contatore=dominio.contatore_ore(a, pid),
                       categorie_del_ruolo=sorted(dominio.CATEGORIE_DEL_RUOLO[r]))

    @app.post("/api/percorsi/<pid>/ore")
    def api_ore_aggiungi(pid):
        d = corpo()
        att = dominio.aggiungi_attivita(arch(), ruolo(), pid, d.get("categoria"), d.get("data"), d.get("ore"),
                                        d.get("descrizione", ""))
        return jsonify(att), 201

    @app.delete("/api/ore/<aid>")
    def api_ore_elimina(aid):
        dominio.elimina_attivita(arch(), ruolo(), aid)
        return jsonify(ok=True)

    # ------------------------------------------------------------ giorni

    @app.get("/api/percorsi/<pid>/giorni")
    def api_giorni(pid):
        a = arch()
        r = ruolo()
        riep = dominio.riepilogo_giorni(a, pid)
        riep["puo_modificare"] = r == "neoassunto"
        riep["motivo_modifica"] = "" if r == "neoassunto" else "I giorni di servizio li registra il neoassunto."
        return jsonify(riep)

    @app.put("/api/percorsi/<pid>/giorni/<mese>")
    def api_giorni_imposta(pid, mese):
        d = corpo()
        return jsonify(dominio.imposta_giorni_mese(arch(), ruolo(), pid, mese, d.get("giorni_servizio"),
                                                    d.get("giorni_didattici")))

    @app.delete("/api/percorsi/<pid>/giorni/<mese>")
    def api_giorni_elimina(pid, mese):
        # D-030: eliminare un mese serve anche a poter correggere l'anno scolastico del percorso
        return jsonify(dominio.elimina_giorni_mese(arch(), ruolo(), pid, mese))

    # ------------------------------------------------------------ punti aperti

    @app.get("/api/percorsi/<pid>/punti")
    def api_punti(pid):
        a = arch()
        r = ruolo()
        dominio.leggi_percorso(a, pid)
        punti = dominio.elenco_punti(a, pid)
        for p in punti:
            p["puo_modificare"] = p["creato_da"] == r
            p["motivo_modifica"] = "" if p["puo_modificare"] else f"Questo punto l'ha aperto il {p['creato_da']}: " \
                                                                  "solo lui può chiuderlo."
        return jsonify(punti)

    @app.post("/api/percorsi/<pid>/punti")
    def api_punto_crea(pid):
        return jsonify(dominio.crea_punto(arch(), ruolo(), pid, corpo())), 201

    @app.patch("/api/punti/<punto_id>")
    def api_punto_modifica(punto_id):
        return jsonify(dominio.modifica_punto(arch(), ruolo(), punto_id, corpo()))

    # ------------------------------------------------------------ checklist di avvio

    def checklist_json(pid: str) -> dict:
        a = arch()
        voci = dominio.stato_checklist(a, pid)
        mancanti = [v["nome"] for v in voci if v["obbligatorio"] and v["esito"] is None]
        return {"voci": voci, "mancanti": mancanti, "completo": not mancanti,
                "avvio_completato": bool(dominio.leggi_percorso(a, pid)["avvio_completato"])}

    @app.get("/api/percorsi/<pid>/checklist")
    def api_checklist(pid):
        dominio.leggi_percorso(arch(), pid)
        return jsonify(checklist_json(pid))

    @app.post("/api/percorsi/<pid>/checklist")
    def api_checklist_imposta(pid):
        d = corpo()
        dominio.imposta_checklist(arch(), pid, d.get("tipo"), d.get("esito"), d.get("nota", ""))
        return jsonify(checklist_json(pid))

    @app.post("/api/percorsi/<pid>/avvio-completato")
    def api_avvio_completato(pid):
        return jsonify(percorso_json(dominio.completa_avvio(arch(), pid), ruolo()))

    # ------------------------------------------------------------ documenti

    def documento_json(d: dict) -> dict:
        d = dict(d)
        d.pop("file_interno", None)
        tot, est = d.get("pagine_totali") or 0, d.get("pagine_estratte") or 0
        if d.get("pagine") is None and est:
            # R14 (audit giro 1): Word, testo e Markdown non hanno pagine fisse: niente "1 pagina su 1".
            # G6-04 (audit giro 6): per il Word si dice che cosa si legge (note e commenti no), non «per intero»
            if str(d.get("nome_originale") or "").lower().endswith(".docx"):
                d["copertura_testo"] = f"documento Word senza numeri di pagina: {documenti.AMBITO_WORD}"
            else:
                d["copertura_testo"] = "testo estratto per intero (file di testo senza numeri di pagina)"
        else:
            leggibile = str(d.get("nome_originale") or "").lower().endswith((".pdf", ".docx", ".txt", ".md"))
            d["copertura_testo"] = (f"testo estratto da {est} {'pagina' if est == 1 else 'pagine'} su {tot}" if tot
                                    # G7-02, stessa forma: un PDF o un Word illeggibile non è «senza estrazione»
                                    else "nessun testo estratto (file illeggibile, protetto o senza testo)" if leggibile
                                    else "testo non estratto (formato senza estrazione)")
        avvisi = list(d.get("avvisi") or [])
        if d.get("pagine") is not None and tot and est < tot and not any("pagin" in x for x in avvisi):
            avvisi.append(f"Il testo è stato estratto solo da {est} {'pagina' if est == 1 else 'pagine'} su {tot}: l'assistente non vedrà le altre.")
        d["avvisi"] = avvisi
        return d

    @app.get("/api/percorsi/<pid>/documenti")
    def api_documenti(pid):
        a = arch()
        r = ruolo()
        elenco = [documento_json(d) for d in documenti.elenco_documenti(a, pid)]
        for d in elenco:
            d["puo_eliminare"] = d["caricato_da"] == r
        return jsonify(elenco)

    @app.post("/api/percorsi/<pid>/documenti")
    def api_documento_carica(pid):
        r = ruolo()
        f = request.files.get("file")
        if f is None or not f.filename:
            raise ErroreDominio("Scegli il file da caricare.")
        doc = documenti.carica_da_bytes(arch(), r, pid, request.form.get("tipo", ""), f.filename, f.read())
        return jsonify(documento_json(doc)), 201

    @app.delete("/api/documenti/<did>")
    def api_documento_elimina(did):
        documenti.elimina_documento(arch(), ruolo(), did)
        return jsonify(ok=True)

    @app.get("/api/documenti/<did>/file")
    def api_documento_file(did):
        doc = arch().riga("SELECT * FROM documento WHERE id = ?", (did,))
        if not doc:
            raise ErroreDominio("Documento non trovato.", 404)
        p = documenti.percorso_interno(doc["file_interno"])  # R08: solo dentro la cartella documenti
        if not p.is_file():
            raise ErroreDominio("La copia interna del documento non è più disponibile.", 404)
        return send_file(p, as_attachment=True, download_name=doc["nome_originale"])

    # ------------------------------------------------------------ cartella di scambio, condivisione

    @app.post("/api/verifica-cartella")
    def api_verifica_cartella():
        # G10-04, stessa forma (§4.2): un valore non testuale non si converte in un percorso («[]»)
        testo = dominio.valida_testo(corpo().get("cartella"), "cartella").strip('"')
        if not testo:
            return jsonify(ok=False, messaggio="Scrivi o incolla il percorso della cartella.")
        p = Path(testo).expanduser()
        if not p.exists():
            return jsonify(ok=False, messaggio=f"La cartella '{p}' non esiste: controlla il percorso copiato "
                                               "(e che la cartella sia sincronizzata su questo computer).")
        if not p.is_dir():
            return jsonify(ok=False, messaggio=f"'{p}' non è una cartella ma un file.")
        try:
            with tempfile.NamedTemporaryFile(dir=p, prefix=".tutorprova_prova_", delete=True) as t:
                t.write(b"prova")
        except OSError as e:
            return jsonify(ok=False, messaggio=f"Nella cartella '{p}' non si può scrivere ({e.strerror or e}): "
                                               "serve un permesso di scrittura.")
        return jsonify(ok=True, messaggio="La cartella esiste ed è utilizzabile.", cartella=str(p))

    def registro_sync(pid: str) -> dict:
        return app.config["SINCRONIZZAZIONE"].setdefault(pid, {})

    @app.get("/api/percorsi/<pid>/condivisione")
    def api_condivisione(pid):
        a = arch()
        r = ruolo()
        p = dominio.leggi_percorso(a, pid)
        reg = registro_sync(pid)
        out = {"attiva": bool(p["cartella_scambio"]), "cartella": p["cartella_scambio"],
               "ultima_sincronizzazione": reg.get("ultima"), "avvisi": []}
        if not p["cartella_scambio"]:
            out["messaggio"] = ("La condivisione è spenta: nessuna cartella di scambio impostata. "
                                "Imposta la cartella nelle impostazioni del percorso per condividere con il collega.")
            return jsonify(out)
        cart = Path(p["cartella_scambio"])
        if not cart.is_dir():
            out["avvisi"].append(f"La cartella di scambio '{cart}' non è raggiungibile (la cartella condivisa è "
                                 "sincronizzata e disponibile sul computer?).")
        out["ultima_scrittura"] = _iso_mtime(cart / scambio.nome_file(pid, r))
        out["file_altro_ruolo"] = _iso_mtime(cart / scambio.nome_file(pid, scambio.altro_ruolo(r)))
        out["ultima_lettura"] = reg.get("ultima_lettura")
        return jsonify(out)

    @app.post("/api/percorsi/<pid>/sincronizza")
    def api_sincronizza(pid):
        a = arch()
        reg = registro_sync(pid)
        try:
            ris = scambio.sincronizza(a, pid)
        except ErroreDominio as e:
            reg["ultima"] = {"ok": False, "ora": _ora(), "messaggio": e.messaggio}
            raise
        if ris.get("esito") in ("applicato", "parziale"):  # G3-11: solo se il file del collega è stato letto
            reg["ultima_lettura"] = _ora()
        reg["ultima"] = {"ok": True, "ora": _ora(), "esito": ris.get("esito"), "messaggio": ris.get("messaggio", ""),
                         "sospesi": ris.get("sospesi", 0),
                         "inseriti": ris.get("inseriti", 0), "aggiornati": ris.get("aggiornati", 0),
                         "ignorati": ris.get("ignorati", 0), "avvisi": ris.get("avvisi", [])}
        return jsonify(ris | {"ultima": reg["ultima"]})

    @app.post("/api/scambio/importa")
    def api_scambio_importa():
        a = arch()
        r = ruolo()
        d = corpo()
        testo = dominio.valida_testo(d.get("cartella"), "cartella di scambio").strip('"')  # G10-04, §4.2
        if not testo:
            raise ErroreDominio("Scrivi o incolla il percorso della cartella di scambio.")
        nome_file = dominio.valida_testo(d.get("file"), "file da importare")
        motivazione = dominio.valida_testo(d.get("motivazione_deroga"), "motivazione della deroga")
        cart = Path(testo).expanduser()
        if not cart.is_dir():
            raise ErroreDominio(f"La cartella '{cart}' non esiste o non è raggiungibile.", 404)
        remoto = scambio.altro_ruolo(r)
        if nome_file:
            file = cart / Path(nome_file).name
        else:
            trovati = sorted(f for f in cart.glob(f"*__{remoto}.tpx.json")
                             if not a.riga("SELECT 1 FROM percorso WHERE id = ?", (f.name.split("__")[0],)))
            if not trovati:
                raise ErroreDominio(f"Nella cartella '{cart}' non ci sono file di scambio del {remoto} da importare "
                                    f"(cerco file *__{remoto}.tpx.json non ancora presenti in questo programma). "
                                    "Il collega ha già avviato il suo programma e scelto questa cartella?", 404)
            if len(trovati) > 1:
                raise ErroreDominio("Nella cartella ci sono più percorsi del collega: indica il nome del file da "
                                    "importare. Trovati: " + ", ".join(f.name for f in trovati), 409)
            file = trovati[0]
        ris = scambio.importa_percorso(a, cart, file, motivazione)
        return jsonify(ris), 201

    # ------------------------------------------------------------ esportazioni

    def _errore_file_temporaneo(e: OSError) -> ErroreDominio:
        # G71-03 (§4.2, trovato dall'autore): come per il caricamento dei documenti, un errore nella cartella
        # temporanea del sistema (disco pieno) diventa un errore che spiega, non un «errore imprevisto»
        causa = "il disco è pieno" if e.errno == errno.ENOSPC else f"il sistema ha risposto: {e.strerror or 'errore'}"
        return ErroreDominio(f"Non riesco a preparare il file da scaricare nella cartella temporanea del sistema "
                             f"({causa}). Libera spazio sul disco, poi riprova.", 503)

    def nome_base(pid: str) -> str:
        p = dominio.leggi_percorso(arch(), pid)
        return "scadenzario_" + p["anno_scolastico"].replace("/", "-")

    @app.get("/api/percorsi/<pid>/esporta/xlsx")
    def api_esporta_xlsx(pid):
        r = ruolo()
        nome = nome_base(pid) + ".xlsx"
        try:
            with tempfile.TemporaryDirectory(prefix="tutorprova_") as tmp:
                dest = esporta.scadenzario_xlsx(arch(), r, pid, Path(tmp) / "scadenzario.xlsx")
                dati = dest.read_bytes()
        except OSError as e:
            raise _errore_file_temporaneo(e) from None
        return send_file(io.BytesIO(dati), as_attachment=True, download_name=nome,
                         mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")

    @app.get("/api/percorsi/<pid>/esporta/ics")
    def api_esporta_ics(pid):
        ruolo()
        nome = nome_base(pid) + ".ics"
        try:
            with tempfile.TemporaryDirectory(prefix="tutorprova_") as tmp:
                dest = esporta.scadenze_ics(arch(), pid, Path(tmp) / "scadenze.ics")
                dati = dest.read_bytes()
        except OSError as e:
            raise _errore_file_temporaneo(e) from None
        return send_file(io.BytesIO(dati), as_attachment=True, download_name=nome, mimetype="text/calendar")

    @app.get("/api/backup")
    def api_backup():
        dati = json.dumps(esporta.backup_json(arch()), ensure_ascii=False, indent=1).encode("utf-8")
        nome = "tutorprova_backup_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".json"
        return send_file(io.BytesIO(dati), as_attachment=True, download_name=nome, mimetype="application/json")

    @app.post("/api/ripristina")
    def api_ripristina():
        f = request.files.get("file")
        if f is None or not f.filename:
            raise ErroreDominio("Scegli il file di backup da ripristinare.")
        try:
            dati = dominio.carica_json(f.read().decode("utf-8"))  # G48-02, G48-03, stessa forma
        except (UnicodeDecodeError, ValueError):
            raise ErroreDominio("Il file scelto non è un backup leggibile (non è JSON valido): ripristino annullato.")
        esporta.ripristina_json(arch(), dati)
        return jsonify(ok=True, messaggio="Backup ripristinato. I file dei documenti non sono inclusi nel backup: "
                                          "vanno ricaricati.")

    # ------------------------------------------------------------ impostazioni e chiavi

    @app.get("/api/impostazioni")
    def api_impostazioni():
        return jsonify(impostazioni_pubbliche())

    @app.post("/api/impostazioni")
    def api_impostazioni_scrivi():
        d = corpo()
        ignote = [k for k in d if k not in IMPOSTAZIONI_PUBBLICHE]
        if ignote:
            raise ErroreDominio("Impostazione non modificabile da qui: " + ", ".join(ignote) + ".")
        if "ai_attiva" in d and not isinstance(d["ai_attiva"], bool):
            raise ErroreDominio("L'interruttore dell'assistente deve essere acceso o spento.")
        if "ai_servizio" in d and d["ai_servizio"] not in [s["id"] for s in SERVIZI_AI]:
            raise ErroreDominio("Servizio AI non valido.")
        ids_servizi = {s["id"] for s in SERVIZI_AI}
        for k in ("ai_modello", "ai_privacy_ok"):
            if k in d and not isinstance(d[k], dict):
                raise ErroreDominio(f"Il valore di '{k}' non è valido.")
        # G3-08 (audit giro 3): un consenso è solo il valore booleano true/false di un servizio esistente
        # (la stringa "false" non deve valere come consenso dato)
        for serv, v in (d.get("ai_privacy_ok") or {}).items():
            if serv not in ids_servizi or type(v) is not bool:
                raise ErroreDominio("La conferma dell'avviso privacy deve essere sì/no per un servizio esistente.")
        for serv, v in (d.get("ai_modello") or {}).items():
            # G53-03 (audit giro 53): il modello si sceglie solo per i servizi che ne hanno uno (non per il ponte),
            # con la stessa regola della lettura (config._valore_salvato); il consenso resta per tutti i servizi
            if serv not in servizi.SERVIZI:
                raise ErroreDominio("Il modello si sceglie solo per OpenAI, Anthropic, Gemini e Ollama.")
            # G10-04 (audit giro 10): la regola unica dei testi (un surrogato rompeva la scrittura delle impostazioni)
            d["ai_modello"][serv] = dominio.valida_testo(v, "nome del modello", "Il nome del modello deve essere un "
                                                                               "testo, per un servizio esistente.")
        if "ollama_url" in d and not servizi.url_locale(d["ollama_url"]):
            raise ErroreDominio("Per Ollama indica un indirizzo sul tuo computer, per esempio http://127.0.0.1:11434 "
                                "(un indirizzo di rete invierebbe i documenti fuori dal computer).")
        config.scrivi_impostazioni(d)
        return jsonify(impostazioni_pubbliche())

    @app.get("/api/chiavi")
    def api_chiavi():
        # Solo la presenza: mai il valore (C29). G60-02 (audit giro 60): «solo_sessione» dice quali chiavi in uso non
        # sono salvate nel portachiavi e spariranno alla chiusura del programma
        # G61-02 (audit giro 61): «stato_portachiavi» distingue chiave assente da portachiavi non verificabile
        stati = {s: chiavi.stato_chiave(s) for s in servizi.SERVIZI_CON_CHIAVE}
        return jsonify({**{s: v["presente"] for s, v in stati.items()},
                        "solo_sessione": {s: v["solo_sessione"] for s, v in stati.items()},
                        "stato_portachiavi": {s: v["stato_portachiavi"] for s, v in stati.items()},
                        # G69-01 (audit giro 69): la voce del portachiavi che tornerebbe in uso è utilizzabile?
                        "salvata_utilizzabile": {s: v["salvata_utilizzabile"] for s, v in stati.items()}})

    @app.post("/api/chiavi/<servizio>")
    def api_chiave_imposta(servizio):
        ris = chiavi.imposta_chiave(servizio, corpo().get("chiave"))
        # G11-05 (audit giro 11): «presente» dice lo stato reale (un servizio senza chiave non ne salva nessuna)
        return jsonify(presente=chiavi.leggi_chiave(servizio) is not None, persistente=ris["persistente"],
                       avviso=ris["avviso"])

    @app.delete("/api/chiavi/<servizio>")
    def api_chiave_elimina(servizio):
        avviso = chiavi.elimina_chiave(servizio)
        return jsonify(presente=False, avviso=avviso)  # G60-01: l'avviso dice se l'eliminazione non è verificata

    # ------------------------------------------------------------ assistente

    @app.post("/api/percorsi/<pid>/ai/esegui")
    def api_ai_esegui(pid):
        d = corpo()
        servizi.richiedi_ai_attiva()  # assistente spento: lo si dice prima di ogni altro controllo
        imp = config.leggi_impostazioni()
        # G25-03 (audit giro 25): la richiesta dice a quale servizio l'utente ha visto destinare i dati; se le
        # impostazioni nel frattempo sono cambiate (per esempio da un'altra scheda) non parte nulla
        serv = d.get("servizio_atteso")
        if not isinstance(serv, str) or serv not in {x["id"] for x in SERVIZI_AI}:
            raise ErroreDominio("Richiesta all'assistente senza il servizio di destinazione: ricarica la pagina e "
                                "riprova.", 400)
        info = next((x for x in SERVIZI_AI if x["id"] == serv), None)
        if info and info["in_rete"] and not _consenso(imp, serv):
            # difesa lato server: l'avviso privacy non dipende solo dall'interfaccia
            raise ErroreDominio("Prima del primo invio a questo servizio conferma l'avviso sulla privacy "
                                "nella sezione Assistente AI.", 409)
        return jsonify(coordinatore.esegui(arch(), ruolo(), pid, d.get("richiesta"), d.get("documenti_ids"),
                                           servizio_atteso=serv))

    @app.post("/api/percorsi/<pid>/ai/ponte/prepara")
    def api_ai_prepara(pid):
        d = corpo()
        imp = config.leggi_impostazioni()
        if imp.get("ai_attiva") and not _consenso(imp, "ponte"):  # assistente spento: lo dice ponte.prepara
            # G3-08: il ponte non invia nulla, ma il messaggio è fatto per essere incollato in una chat esterna
            raise ErroreDominio("Prima di preparare il primo messaggio conferma l'avviso sulla privacy nella "
                                "sezione Assistente AI.", 409)
        return jsonify(ponte.prepara(arch(), pid, d.get("subagente"), d.get("istruzione", ""),
                                     d.get("documenti_ids")))

    @app.post("/api/percorsi/<pid>/ai/ponte/importa")
    def api_ai_importa(pid):
        d = corpo()
        return jsonify(ponte.importa(arch(), ruolo(), pid, d.get("subagente"), d.get("testo", "")))

    @app.get("/api/percorsi/<pid>/ai/proposte")
    def api_ai_proposte(pid):
        a = arch()
        dominio.leggi_percorso(a, pid)
        elenco = proposte.elenco(a, pid, request.args.get("stato"))
        for p in elenco:
            cit = p.get("citazione")
            if isinstance(cit, dict):
                doc = proposte.documento_citato(a, pid, cit)  # G25-04
                cit["documento_nome"] = doc["nome_originale"] if doc else None
        return jsonify(elenco)

    @app.post("/api/proposte/<prop_id>/approva")
    def api_ai_approva(prop_id):
        return jsonify(proposte.approva(arch(), ruolo(), prop_id, corpo().get("modifiche")))

    @app.post("/api/proposte/<prop_id>/rifiuta")
    def api_ai_rifiuta(prop_id):
        ruolo()
        return jsonify(proposte.rifiuta(arch(), prop_id))

    # ------------------------------------------------------------ uscita

    @app.post("/api/esci")
    def api_esci():
        arresto = app.config.get("ARRESTO")
        if not arresto:
            return jsonify(errore="Il programma non è stato avviato in modo da poter essere chiuso da qui: "
                                  "chiudi la finestra del terminale o dell'applicazione."), 501
        arresto()
        return jsonify(ok=True, messaggio="Programma in chiusura. Puoi chiudere questa scheda del browser.")

    # G42-01 (audit giro 42): le letture che compongono più interrogazioni (elenco e contatore delle ore, riepiloghi,
    # esportazioni) si eseguono sotto il blocco dell'archivio, lo stesso delle transazioni di scrittura: la risposta
    # descrive un solo istante, e una scrittura concorrente avviene prima o dopo, mai in mezzo. Restano fuori le letture
    # che toccano file esterni o il portachiavi (condivisione, file di un documento, chiavi, impostazioni, backup, che
    # ha già la sua transazione), per non trattenere il blocco su un'attesa esterna.
    for regola in list(app.url_map.iter_rules()):
        if regola.rule in LETTURE_COERENTI and "GET" in regola.methods:
            app.view_functions[regola.endpoint] = _lettura_coerente(app.view_functions[regola.endpoint], arch)


LETTURE_COERENTI = frozenset({
    "/api/stato", "/api/percorsi", "/api/percorsi/<pid>", "/api/percorsi/<pid>/compiti", "/api/percorsi/<pid>/ore",
    "/api/percorsi/<pid>/giorni", "/api/percorsi/<pid>/punti", "/api/percorsi/<pid>/checklist",
    "/api/percorsi/<pid>/documenti", "/api/percorsi/<pid>/esporta/xlsx", "/api/percorsi/<pid>/esporta/ics",
    "/api/percorsi/<pid>/ai/proposte",
})


def _lettura_coerente(vista, arch):
    @functools.wraps(vista)
    def avvolta(*args, **kwargs):
        with arch().esclusiva():
            return vista(*args, **kwargs)
    return avvolta
