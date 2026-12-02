"""Registro dei subagenti specializzati, validazione delle uscite e lettura del testo dei documenti."""

from __future__ import annotations

import re
from datetime import date

from .. import modello_nazionale as mn
from .. import dominio
from ..db import Archivio
from ..dominio import ErroreDominio

FASI = list(mn.FASI)
PROPRIETARI = ["tutor", "neoassunto", "entrambi", "scuola"]

_CITAZIONE = {
    "type": "object",
    "required": ["documento_id", "pagina", "testo"],
    "properties": {"documento_id": {"type": "string"}, "pagina": {"type": "integer"}, "testo": {"type": "string"}},
}

_REGOLE_COMUNI = (
    "Rispondi solo con un oggetto JSON conforme allo schema, senza testo prima o dopo. "
    "Scrivi in italiano. Non inventare nulla che non sia nel testo fornito."
)

SUBAGENTI: dict[str, dict] = {
    "estrattore_scadenze": {
        "descrizione": "Legge i documenti e ne estrae i compiti con l'eventuale scadenza, citando il brano.",
        "usa_documenti": True,
        "prompt_sistema": (
            "Sei un assistente che aiuta un docente a leggere i documenti della propria scuola per l'anno di "
            "formazione e prova. Estrai i compiti (cose da fare, consegnare, compilare) con l'eventuale scadenza.\n"
            "Regole:\n"
            "- NON inventare date. Se il documento non indica una data, 'scadenza' = null.\n"
            "- 'scadenza' va scritta come AAAA-MM-GG. Se il documento dà solo un mese o un periodo vago, usa null "
            "e scrivi l'indicazione nella descrizione.\n"
            "- 'citazione.testo' è un brano breve (massimo 200 caratteri) COPIATO ESATTAMENTE dal testo fornito, "
            "senza riassumere né correggere; 'citazione.pagina' è il numero della pagina in cui compare "
            "(le pagine sono marcate '[pagina N]'; un documento senza numeri di pagina è marcato '[testo unico …]' "
            "e si cita con pagina 1) e 'citazione.documento_id' l'identificativo del documento.\n"
            "- Dichiara in 'pagine_lette' le pagine che hai effettivamente letto fra quelle fornite.\n"
            "- Ciò che cercavi e non hai trovato va in 'non_trovato'. Se il testo non copre tutto il documento, "
            "non dire che manca: di' che non è riscontrato nelle pagine fornite.\n"
            "- 'fase' è una fra: " + ", ".join(FASI) + ". 'proprietario' è una fra: " + ", ".join(PROPRIETARI) + ".\n"
            + _REGOLE_COMUNI),
        "schema": {
            "type": "object",
            "required": ["compiti", "non_trovato", "pagine_lette"],
            "properties": {
                "compiti": {"type": "array", "items": {
                    "type": "object",
                    "required": ["titolo", "descrizione", "proprietario", "fase", "scadenza", "consegna_a", "citazione"],
                    "properties": {
                        "titolo": {"type": "string", "minLength": 1},
                        "descrizione": {"type": "string"},
                        "proprietario": {"type": "string", "enum": PROPRIETARI},
                        "fase": {"type": "string", "enum": FASI},
                        "scadenza": {"type": ["string", "null"], "format": "data"},
                        "consegna_a": {"type": "string"},
                        "citazione": {**_CITAZIONE, "type": ["object", "null"]},
                    }}},
                "non_trovato": {"type": "array", "items": {"type": "string"}},
                "pagine_lette": {"type": "array", "items": {"type": "integer"}},
            },
        },
        "esempio": {
            "compiti": [{
                "titolo": "Consegnare il bilancio iniziale delle competenze",
                "descrizione": "Compilare il modulo e consegnarlo in segreteria.",
                "proprietario": "neoassunto", "fase": "bilancio_patto", "scadenza": "2026-10-31",
                "consegna_a": "segreteria",
                "citazione": {"documento_id": "<id del documento>", "pagina": 2,
                              "testo": "il bilancio iniziale va consegnato entro il 31 ottobre"}}],
            "non_trovato": ["scadenza della relazione finale"],
            "pagine_lette": [1, 2],
        },
    },
    "lettore_documenti": {
        "descrizione": "Risponde a una domanda usando i documenti caricati, con citazioni.",
        "usa_documenti": True,
        "prompt_sistema": (
            "Sei un assistente che risponde a una domanda di un docente usando SOLO i documenti forniti.\n"
            "Regole:\n"
            "- Ogni affermazione importante ha una citazione: brano breve (massimo 200 caratteri) COPIATO "
            "ESATTAMENTE dal testo, con 'pagina' (marcata '[pagina N]') e 'documento_id'.\n"
            "- Se il testo fornito non copre tutto il documento NON dire 'non c'è': scrivi in 'non_riscontrato' "
            "'non riscontrato nelle pagine X su Y' con le pagine realmente fornite. Se la risposta non c'è nel "
            "testo fornito, dillo in 'non_riscontrato' e lascia 'risposta' prudente.\n"
            + _REGOLE_COMUNI),
        "schema": {
            "type": "object",
            "required": ["risposta", "citazioni", "non_riscontrato"],
            "properties": {
                "risposta": {"type": "string", "minLength": 1},
                "citazioni": {"type": "array", "items": _CITAZIONE},
                "non_riscontrato": {"type": "string"},
            },
        },
        "esempio": {
            "risposta": "Il peer to peer si registra sul registro apposito.",
            "citazioni": [{"documento_id": "<id del documento>", "pagina": 3,
                           "testo": "le attivita di peer to peer sono riportate nel registro"}],
            "non_riscontrato": "",
        },
    },
    "pianificatore": {
        "descrizione": "Dato l'elenco dei compiti e la data di oggi, propone punti aperti utili e un piano a 14 giorni.",
        "usa_documenti": False,
        "prompt_sistema": (
            "Sei un assistente che aiuta un docente a organizzare i prossimi 14 giorni dell'anno di formazione e "
            "prova. Ricevi l'elenco dei compiti (con identificativo, scadenza e stato) e la data di oggi. NON hai "
            "i documenti.\n"
            "Regole:\n"
            "- 'piano': per ciascun compito utile nei prossimi 14 giorni, 'compito_id' (uno di quelli dati) e una "
            "'nota' breve e concreta. Non cambiare né inventare scadenze.\n"
            "- 'punti_aperti': domande che il docente dovrebbe porre (es. scadenze mancanti), con "
            "'cosa_dicono_documenti' (scrivi che non hai letto i documenti, se è così) e 'a_chi_chiedere'.\n"
            + _REGOLE_COMUNI),
        "schema": {
            "type": "object",
            "required": ["piano", "punti_aperti"],
            "properties": {
                "piano": {"type": "array", "items": {
                    "type": "object", "required": ["compito_id", "nota"],
                    "properties": {"compito_id": {"type": "string"}, "nota": {"type": "string"}}}},
                "punti_aperti": {"type": "array", "items": {
                    "type": "object", "required": ["domanda", "cosa_dicono_documenti", "a_chi_chiedere"],
                    "properties": {"domanda": {"type": "string", "minLength": 1},
                                   "cosa_dicono_documenti": {"type": "string"},
                                   "a_chi_chiedere": {"type": "string"}}}},
            },
        },
        "esempio": {
            "piano": [{"compito_id": "<id del compito>", "nota": "Preparare il modulo prima dell'incontro."}],
            "punti_aperti": [{"domanda": "Entro quando va consegnato il registro peer to peer?",
                              "cosa_dicono_documenti": "Non ho letto i documenti.", "a_chi_chiedere": "il dirigente"}],
        },
    },
}


# ------------------------------------------------------------------ validazione a mano

_TIPI = {"object": dict, "array": list, "string": str, "integer": int, "null": type(None)}


def _tipo_ok(valore, nome: str) -> bool:
    if nome == "integer":
        return isinstance(valore, int) and not isinstance(valore, bool)
    return isinstance(valore, _TIPI[nome])


def _controlla(valore, schema: dict, percorso: str, errori: list[str]) -> None:
    tipi = schema.get("type")
    tipi = [tipi] if isinstance(tipi, str) else (tipi or [])
    if tipi and not any(_tipo_ok(valore, t) for t in tipi):
        previsto = " oppure ".join({"object": "un oggetto", "array": "un elenco", "string": "un testo",
                                    "integer": "un numero intero", "null": "vuoto (null)"}[t] for t in tipi)
        errori.append(f"{percorso}: deve essere {previsto}.")
        return
    if valore is None:
        return
    if "enum" in schema and valore not in schema["enum"]:
        errori.append(f"{percorso}: valore {valore!r} non ammesso (ammessi: {', '.join(schema['enum'])}).")
    if isinstance(valore, str):
        if dominio.RE_CONTROLLO.search(valore):  # G10-03 (audit giro 10): la regola unica dei testi
            errori.append(f"{percorso}: contiene caratteri non ammessi (invisibili o di controllo).")
            return
        if schema.get("minLength") and not valore.strip():
            errori.append(f"{percorso}: non può essere vuoto.")
        if schema.get("format") == "data":
            if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", valore):  # G23-03: solo cifre 0-9
                errori.append(f"{percorso}: la data va scritta AAAA-MM-GG (ricevuto {valore!r}).")
            else:
                try:
                    date.fromisoformat(valore)
                except ValueError:
                    errori.append(f"{percorso}: {valore!r} non è una data esistente.")
    if isinstance(valore, dict):
        for k in schema.get("required", []):
            if k not in valore:
                errori.append(f"{percorso}: manca il campo obbligatorio '{k}'.")
        for k, sub in schema.get("properties", {}).items():
            if k in valore:
                _controlla(valore[k], sub, f"{percorso}.{k}", errori)
    if isinstance(valore, list) and "items" in schema:
        for i, el in enumerate(valore):
            _controlla(el, schema["items"], f"{percorso}[{i}]", errori)


def valida_uscita(nome: str, dati) -> list[str]:
    """Errori leggibili (lista vuota se l'uscita è valida)."""
    if not isinstance(nome, str) or nome not in SUBAGENTI:  # G7-05 (audit giro 7)
        return [f"Subagente sconosciuto: '{nome}'."]
    errori: list[str] = []
    _controlla(dati, SUBAGENTI[nome]["schema"], "risposta", errori)
    return errori


# ------------------------------------------------------------------ JSON dalla risposta di una chat

_RE_RECINTO = re.compile(r"```[a-zA-Z]*\s*\n?(.*?)```", re.S)


_RE_CHIAVE_JSON = re.compile(r'["\u201c\u201d]\s*:')  # «"chiave":» o «“chiave”:»: un frammento che vuole essere JSON
_CHIUSURE = {"}": "{", "]": "["}


def _contenitori(testo: str):
    """G47-01 (audit giro 47): i contenitori di primo livello del testo, cioè i tratti fra '{' o '[' e la parentesi che
    li chiude. Restituisce (chiusi, aperto): l'elenco dei tratti chiusi come (inizio, fine) e l'inizio del contenitore
    rimasto aperto alla fine del testo (None se non ce n'è). Le parentesi fra virgolette non contano, anche fuori dai
    contenitori, come in «Testo "con {graffe tra virgolette"» (tolleranza di G46-03). Una chiusura che non corrisponde
    all'apertura (come in «[1, 2}») chiude il contenitore, che poi risulterà malformato."""
    chiusi, pila, inizio = [], [], None
    in_stringa = escape = False
    for i, ch in enumerate(testo):
        if in_stringa:
            if escape:
                escape = False
            elif ch == "\\":
                escape = True
            elif ch == '"':
                in_stringa = False
            continue
        if ch == '"':
            in_stringa = True
        elif ch in "{[":
            if not pila:
                inizio = i
            pila.append(ch)
        elif not pila:
            continue
        elif ch in "}]":
            if pila[-1] == _CHIUSURE[ch]:
                pila.pop()
            else:
                pila.clear()
            if not pila:
                chiusi.append((inizio, i + 1))
    if pila:
        return chiusi, inizio
    # G49-01 (audit giro 49): una virgoletta mai chiusa può nascondere un contenitore, come in «"{"x":»: la risposta
    # è tagliata o ambigua quanto con una parentesi aperta
    return chiusi, (len(testo) if in_stringa else None)


_RE_STRINGA_JSON = re.compile(r'"(?:[^"\\]|\\.)*"')
_RE_LETTERALI_JSON = re.compile(r"\b(?:true|false|null|NaN|Infinity)\b")
_RE_LETTERA = re.compile(r"[^\W\d_]")


def _sembra_json(tratto: str) -> bool:
    """G49-01 (audit giro 49): un tratto fra parentesi che non si decodifica è JSON malformato, non prosa, se contiene
    «"chiave":» oppure se, tolte le stringhe fra virgolette e le parole true, false e null, non contiene lettere:
    fuori dalle stringhe il JSON è fatto solo di parentesi, virgole, due punti, numeri e quelle parole. «[[1,]]» e
    «[1,]» sono JSON malformato; «{non è questo}» e «[pagina 3]» restano prosa."""
    if _RE_CHIAVE_JSON.search(tratto):
        return True
    resto = _RE_LETTERALI_JSON.sub(" ", _RE_STRINGA_JSON.sub(" ", tratto))
    resto = re.sub(r"(?<=\d)[eE](?=[+\-]?\d)", " ", resto)  # l'esponente di un numero non è una lettera
    return not _RE_LETTERA.search(resto)


def _e_json_strutturato(valore) -> bool:
    """Vero per un oggetto o per un elenco che contiene un oggetto o un altro elenco: è JSON, non un rimando della
    prosa come «[1]» o «[2, 3]». G48-03 (audit giro 48): si guarda solo il primo livello, senza ricorsione."""
    if isinstance(valore, dict):
        return True
    return isinstance(valore, list) and any(isinstance(e, (dict, list)) for e in valore)


def _json_nel_testo(testo: str):
    """G47-01: (valori, problema). `valori` sono i valori JSON di primo livello che sono oggetti o elenchi che
    contengono oggetti o altri elenchi (un elenco come «[1]» o un tratto come «{non è questo}» resta prosa).
    `problema` descrive il primo tratto che vuole essere JSON (contiene «"chiave":») ma non lo è, il primo che è JSON
    non univoco (chiave ripetuta, NaN, annidamento eccessivo: G48-02, G48-03) o un contenitore rimasto aperto,
    qualunque cosa contenga (G48-01: «{» da solo in fondo alla risposta è una risposta tagliata quanto
    «{"chiave":»); None se non ce n'è."""
    chiusi, aperto = _contenitori(testo)
    valori, problema = [], None
    for inizio, fine in chiusi:
        tratto = testo[inizio:fine]
        try:
            valore = dominio.carica_json(tratto)
        except dominio.JSONNonAmmesso as e:  # G48-02, G48-03: sintassi giusta ma non univoca: mai prosa
            problema = problema or str(e)
            continue
        except ValueError as e:
            if problema is None and _sembra_json(tratto):  # G49-01
                problema = str(e)
            continue
        if _e_json_strutturato(valore):
            valori.append(valore)
    if problema is None and aperto is not None:  # G48-01, G49-01
        problema = "manca una parentesi o una virgoletta di chiusura: la risposta sembra tagliata"
    return valori, problema


_PIU_RISPOSTE = ("La risposta contiene più di un blocco JSON: non so quale sia la risposta. Copia solo l'oggetto JSON "
                 "richiesto.")


def estrai_json(testo: str):
    """L'oggetto JSON della risposta, anche in un recinto ```json o preceduto da altro testo (che può contenere graffe
    chiuse, come «Ecco il JSON {non è questo} richiesto: {...}»). Solleva ErroreDominio se non c'è un oggetto JSON
    valido.

    G46-03 (audit giro 46): il contenuto di un recinto si decodifica per intero; se l'oggetto principale è malformato
    la risposta si rifiuta: non si recupera un oggetto annidato, che sarebbe un frammento della risposta.
    G47-01 (audit giro 47): si valida la risposta intera, non solo il frammento utile. Si rifiutano un recinto aperto
    e mai chiuso, più recinti, JSON anche fuori dal recinto, un contenitore troncato, un elenco al posto dell'oggetto
    e due o più blocchi JSON: in tutti questi casi non si sa quale sia la risposta, o si sa che è incompleta."""
    testo = dominio.valida_testo(testo, "risposta da importare")  # G10-04: un numero o una lista → messaggio
    if testo.count("```") % 2:
        raise ErroreDominio("La risposta contiene un blocco di codice (```) aperto e mai chiuso: sembra tagliata. "
                            "Copia di nuovo la risposta intera.")
    recinti = list(_RE_RECINTO.finditer(testo))
    if len(recinti) > 1:
        raise ErroreDominio("La risposta contiene più blocchi di codice (```): non so quale sia la risposta. Copia "
                            "solo il blocco JSON richiesto.")
    if recinti:
        recinto = recinti[0]
        corpo = recinto.group(1).strip()
        try:
            oggetto = dominio.carica_json(corpo)  # G48-02, G48-03
        except ValueError as e:
            raise ErroreDominio("Il blocco JSON della risposta non è valido (" + str(e) + "). Controlla che non siano "
                                "state sostituite le virgolette o tagliata la fine.") from None
        if not isinstance(oggetto, dict):
            raise ErroreDominio("Il blocco JSON della risposta non è un oggetto (manca la '{' iniziale).")
        valori, problema = _json_nel_testo(testo[:recinto.start()] + "\n" + testo[recinto.end():])
        if valori or problema:
            raise ErroreDominio("Oltre al blocco di codice la risposta contiene altro testo in forma JSON: non so "
                                "quale sia la risposta. Copia solo il blocco JSON richiesto.")
        return oggetto
    if "{" not in testo:
        raise ErroreDominio("Nella risposta non c'è nessun oggetto JSON (non trovo una '{').")
    valori, problema = _json_nel_testo(testo)
    if problema is not None or not valori:
        raise ErroreDominio("Nella risposta c'è del testo tra graffe ma non è JSON valido (" + (problema or "formato "
                            "errato") + "). Controlla che non siano state sostituite le virgolette o tagliata la fine.")
    if len(valori) > 1:
        raise ErroreDominio(_PIU_RISPOSTE)
    if not isinstance(valori[0], dict):
        raise ErroreDominio("Il JSON della risposta non è un oggetto: è un elenco (inizia con '[' invece che con '{').")
    return valori[0]


# ------------------------------------------------------------------ documenti

def elenco_documenti(a: Archivio, percorso_id: str) -> list[dict]:
    return a.righe(
        "SELECT d.id, d.tipo, d.nome_originale AS nome, COALESCE(d.pagine, (SELECT COUNT(*) FROM testo_pagina t "
        "WHERE t.documento_id = d.id)) AS pagine FROM documento d WHERE d.percorso_id = ? ORDER BY d.caricato_il, d.id",
        (percorso_id,))


def _testo_documento(a: Archivio, documento_id: str, max_caratteri: int) -> dict:
    """Testo del documento con intestazioni '[pagina N]', troncato a confine di pagina.
    Se già la prima pagina supera il limite viene inclusa tagliata ('ultima_pagina_parziale').
    G7-02 (audit giro 7): le pagine sono quelle della regola unica `dominio.limite_pagine_testo` (un PDF illeggibile
    non è un «testo unico»); una pagina senza testo non è «inclusa» ma elencata a parte; se non c'è testo il documento
    risulta non fornito (`testo_disponibile` falso)."""
    doc = a.riga("SELECT id, nome_originale, pagine FROM documento WHERE id = ?", (documento_id,))
    if not doc:
        raise ErroreDominio("Documento non trovato.", 404)
    limite = dominio.limite_pagine_testo(doc["pagine"], doc["nome_originale"])
    senza_pagine = doc["pagine"] is None and limite == 1
    righe = [r for r in a.righe("SELECT pagina, testo FROM testo_pagina WHERE documento_id = ? ORDER BY pagina",
                                (documento_id,)) if 1 <= r["pagina"] <= limite]
    from ..documenti import testo_leggibile
    con_testo = [r for r in righe if testo_leggibile(r["testo"])]  # G21-03: la regola unica del testo disponibile
    pagine_con_testo = {r["pagina"] for r in con_testo}
    senza_testo = [] if senza_pagine else [p for p in range(1, limite + 1) if p not in pagine_con_testo]
    blocchi, incluse, usati, parziale = [], [], 0, False
    troncato = False
    for r in con_testo:
        # G2-07 (audit giro 2): un documento senza pagine fisse (Word, testo) è un "testo unico"; per citarlo
        # il modello usa pagina 1, ma nessuno dei due lati lo presenta come "pagina 1".
        blocco = (f"[testo unico — per citarlo usa pagina {r['pagina']}]\n{r['testo']}\n" if senza_pagine
                  else f"[pagina {r['pagina']}]\n{r['testo']}\n")
        if usati + len(blocco) > max_caratteri:
            troncato = True
            if not incluse and max_caratteri > 0:
                blocchi.append(blocco[:max_caratteri])
                incluse.append(r["pagina"])
                parziale = True
            break
        blocchi.append(blocco)
        incluse.append(r["pagina"])
        usati += len(blocco)
    return {"testo": "\n".join(blocchi), "pagine_incluse": incluse, "pagine_totali": limite,
            "troncato": troncato, "ultima_pagina_parziale": parziale, "senza_pagine": senza_pagine,
            "pagine_senza_testo": senza_testo, "testo_disponibile": bool(con_testo)}


def _intervalli(pagine: list[int]) -> str:
    out, i = [], 0
    p = sorted(pagine)
    while i < len(p):
        j = i
        while j + 1 < len(p) and p[j + 1] == p[j] + 1:
            j += 1
        out.append(str(p[i]) if i == j else f"{p[i]}–{p[j]}")
        i = j + 1
    return ", ".join(out) if out else "nessuna"


def dichiarazione_copertura(nome: str, cop: dict) -> str:
    if cop.get("testo_disponibile") is False:  # G7-02 (audit giro 7): niente testo, niente «incluso»
        return (f"{nome}: nessun testo disponibile (non estratto o non estraibile, per esempio una scansione o un file "
                "illeggibile): il documento NON è stato fornito.")
    if cop.get("senza_pagine"):  # G2-07: documento senza pagine fisse
        frase = f"{nome}: testo unico (documento senza numeri di pagina)"
        if str(nome).lower().endswith(".docx"):
            # G8-01 (audit giro 8): del Word non si legge tutto (note e commenti): mai «per intero»
            from ..documenti import AMBITO_WORD
            frase += f"; {AMBITO_WORD}"
        elif not cop["troncato"]:
            frase += ", incluso per intero"
    else:
        frase = f"{nome}: incluse le pagine {_intervalli(cop['pagine_incluse'])} su {cop['pagine_totali']}"
        if cop.get("pagine_senza_testo"):
            frase += f"; pagine senza testo estraibile (forse scansioni): {_intervalli(cop['pagine_senza_testo'])}"
    if cop["troncato"]:
        frase += " (il testo è stato TRONCATO: il resto del documento non è stato fornito"
        frase += "; l'ultima pagina è tagliata)" if cop.get("ultima_pagina_parziale") else ")"
    return frase + "."


def blocco_documenti(a: Archivio, percorso_id: str, documenti_ids: list[str], max_caratteri: int) -> tuple[str, list[dict]]:
    """Testo dei documenti per il prompt (con dichiarazione di copertura) e la copertura per documento.
    Il limite (max_caratteri_documento) vale per ciascun documento."""
    testo, copertura = [], []
    for did in documenti_ids:
        doc = a.riga("SELECT id, tipo, nome_originale FROM documento WHERE id = ? AND percorso_id = ?", (did, percorso_id))
        if not doc:
            raise ErroreDominio(f"Il documento {did} non appartiene a questo percorso.", 404)
        t = _testo_documento(a, did, max_caratteri)
        cop = {"documento_id": did, **{k: v for k, v in t.items() if k != "testo"}}
        cop["dichiarazione"] = dichiarazione_copertura(doc["nome_originale"], cop)
        copertura.append(cop)
        testo.append(f"=== DOCUMENTO id={did} tipo={doc['tipo']} nome={doc['nome_originale']} ===\n"
                     f"{cop['dichiarazione']}\n\n{t['testo']}")
    return "\n\n".join(testo), copertura


def avvisi_estrazione(dati: dict) -> list[str]:
    """G41-02 (audit giro 41): ciò che l'estrattore riferisce di non aver trovato si mostra all'utente, con la cautela
    di D-058: è quello che dice l'assistente, non un'attestazione che nel documento manchi."""
    return [f"L'assistente riferisce di non aver trovato (da controllare sul documento): {x}"
            for x in (dati.get("non_trovato") or []) if isinstance(x, str) and x.strip()]


def compiti_per_prompt(a: Archivio, percorso_id: str) -> list[dict]:
    return a.righe("SELECT id, titolo, fase, proprietario, scadenza, natura_scadenza, stato_tutor, stato_neoassunto "
                   "FROM compito WHERE percorso_id = ? AND eliminato = 0 ORDER BY ordine", (percorso_id,))


def filtra_piano(a: Archivio, percorso_id: str, dati: dict) -> str | None:
    """Toglie dal piano del pianificatore le indicazioni su compiti che non esistono nel percorso.

    G29-04 (audit giro 29): lo scarto non è più silenzioso; restituisce l'avviso da mostrare all'utente, o None se
    non è stato scartato nulla."""
    ids = {c["id"] for c in compiti_per_prompt(a, percorso_id)}
    prima = len(dati["piano"])
    dati["piano"] = [x for x in dati["piano"] if x["compito_id"] in ids]
    scartati = prima - len(dati["piano"])
    if not scartati:
        return None
    if scartati == 1:
        return f"Scartata 1 indicazione del piano su {prima}: si riferiva a un compito che non esiste in questo percorso."
    return (f"Scartate {scartati} indicazioni del piano su {prima}: si riferivano a compiti che non esistono in questo "
            "percorso.")
