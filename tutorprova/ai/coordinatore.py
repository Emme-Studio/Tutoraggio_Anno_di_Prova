"""Il coordinatore ("project manager" dentro il programma): pianifica, valida il piano, esegue i subagenti,
crea PROPOSTE (mai dati definitivi). C25: il piano si valida prima di eseguire qualunque passo."""

from __future__ import annotations

import json
from datetime import date

from .. import dominio
from ..db import Archivio
from ..dominio import ErroreDominio
from . import chiavi, proposte, servizi, subagenti

MAX_PASSI = 4

_SISTEMA_PIANO = (
    "Sei il coordinatore di un assistente che aiuta un docente nell'anno di formazione e prova. Dato il "
    "bisogno dell'utente, i subagenti disponibili e i documenti disponibili, componi un piano di al massimo "
    f"{MAX_PASSI} passi. Usa solo i subagenti elencati e solo gli identificativi dei documenti elencati. "
    "Un passo di un subagente che non legge documenti ha 'documenti' vuoto. Rispondi solo con un oggetto JSON "
    'della forma {"passi":[{"subagente":"<nome>","documenti":["<id>"],"istruzione":"<cosa deve fare>"}]}, '
    "senza testo prima o dopo."
)


def _descrizione_subagenti() -> str:
    return "\n".join(f"- {n}: {s['descrizione']} ({'legge documenti' if s['usa_documenti'] else 'non legge documenti'})"
                     for n, s in subagenti.SUBAGENTI.items())


def valida_piano(piano, documenti_disponibili: set[str]) -> list[dict]:
    """Rifiuta con messaggio leggibile un piano non valido; restituisce i passi normalizzati."""
    if not isinstance(piano, dict) or not isinstance(piano.get("passi"), list):
        raise ErroreDominio("Il piano proposto dal modello non è valido: manca l'elenco 'passi'. Nessun passo eseguito.")
    passi = piano["passi"]
    if not passi:
        raise ErroreDominio("Il piano proposto dal modello è vuoto: nessun passo da eseguire.")
    if len(passi) > MAX_PASSI:
        raise ErroreDominio(f"Il piano proposto dal modello ha {len(passi)} passi: il massimo è {MAX_PASSI}. "
                            "Nessun passo eseguito.")
    out = []
    for i, p in enumerate(passi, 1):
        if not isinstance(p, dict):
            raise ErroreDominio(f"Passo {i} del piano non valido. Nessun passo eseguito.")
        nome = p.get("subagente")
        if not isinstance(nome, str):  # G7-05 (audit giro 7): una lista o un dizionario non sono un nome
            raise ErroreDominio(f"Passo {i} del piano: il nome del subagente deve essere un testo. Nessun passo eseguito.")
        if nome not in subagenti.SUBAGENTI:
            raise ErroreDominio(f"Il piano nomina un subagente inesistente ('{nome}') al passo {i}. "
                                f"Quelli disponibili sono: {', '.join(subagenti.SUBAGENTI)}. Nessun passo eseguito.")
        docs = p.get("documenti", [])
        if not isinstance(docs, list) or not all(isinstance(d, str) for d in docs):
            raise ErroreDominio(f"Passo {i} del piano: l'elenco dei documenti non è valido. Nessun passo eseguito.")
        ignoti = [d for d in docs if d not in documenti_disponibili]
        if ignoti:
            raise ErroreDominio(f"Il piano cita un documento inesistente o non disponibile ({ignoti[0]}) al passo {i}. "
                                "Nessun passo eseguito.")
        usa = subagenti.SUBAGENTI[nome]["usa_documenti"]
        if usa and not docs:
            raise ErroreDominio(f"Passo {i} del piano: il subagente '{nome}' ha bisogno di almeno un documento. "
                                "Nessun passo eseguito.")
        istr = p.get("istruzione", "")
        if not isinstance(istr, str):
            raise ErroreDominio(f"Passo {i} del piano: l'istruzione non è un testo. Nessun passo eseguito.")
        out.append({"subagente": nome, "documenti": list(dict.fromkeys(docs)) if usa else [], "istruzione": istr.strip()})
    return out


def _servizio_pronto() -> tuple[dict, str, str, str | None]:
    imp = servizi.richiedi_ai_attiva()
    servizio = imp.get("ai_servizio")
    if servizio == "ponte":
        raise ErroreDominio("Con il ponte copia-incolla usa ponte.prepara: il coordinatore automatico richiede "
                            "un servizio con chiave (OpenAI, Anthropic, Gemini) oppure Ollama.")
    if servizio not in servizi.SERVIZI:
        raise ErroreDominio(f"Servizio AI non valido nelle impostazioni: '{servizio}'.")
    modello = (imp.get("ai_modello") or {}).get(servizio)
    return imp, servizio, modello, chiavi.leggi_chiave(servizio)


def esegui(a: Archivio, ruolo: str, percorso_id: str, richiesta: str, documenti_ids: list[str] | None = None, *,
           servizio_atteso: str | None = None) -> dict:
    imp, servizio, modello, chiave = _servizio_pronto()
    if servizio_atteso is not None and servizio != servizio_atteso:
        # G25-03 (audit giro 25): il servizio delle impostazioni non è quello che l'utente ha visto: nessun invio
        raise ErroreDominio("Il servizio dell'assistente è cambiato nelle impostazioni (forse da un'altra finestra): "
                            "nulla è stato inviato. Riapri la sezione Assistente AI e controlla a chi vanno i dati.",
                            409)
    if ruolo not in dominio.RUOLI:
        raise ErroreDominio("Ruolo non valido.")
    # G10-04 (audit giro 10): regole uniche, prima di qualunque chiamata al servizio
    richiesta = dominio.valida_testo(richiesta, "richiesta", "Scrivi cosa vuoi chiedere all'assistente.")
    documenti_ids = dominio.valida_elenco_documenti(documenti_ids)
    dominio.leggi_percorso(a, percorso_id)
    disponibili = subagenti.elenco_documenti(a, percorso_id)
    if documenti_ids is not None:
        scelti = set(documenti_ids)
        ignoti = scelti - {d["id"] for d in disponibili}
        if ignoti:
            raise ErroreDominio("Uno dei documenti scelti non appartiene a questo percorso.", 404)
        disponibili = [d for d in disponibili if d["id"] in scelti]
    max_car = int(imp.get("max_caratteri_documento") or 60000)

    # 1. piano
    elenco_doc = "\n".join(f"- id={d['id']} tipo={d['tipo']} nome={d['nome']} pagine={d['pagine']}" for d in disponibili) \
        or "(nessun documento disponibile)"
    utente = (f"RICHIESTA DELL'UTENTE:\n{richiesta.strip()}\n\nSUBAGENTI DISPONIBILI:\n{_descrizione_subagenti()}\n\n"
              f"DOCUMENTI DISPONIBILI:\n{elenco_doc}\n")
    grezzo = servizi.chiama(servizio, _SISTEMA_PIANO, utente, modello, chiave)
    try:
        piano_json = subagenti.estrai_json(grezzo)
    except ErroreDominio as e:
        raise ErroreDominio("Il piano proposto dal modello non è JSON valido: " + e.messaggio + " Nessun passo eseguito.")
    passi = valida_piano(piano_json, {d["id"] for d in disponibili})

    # 2. esecuzione dei passi
    proposte_create, errori, dichiarazioni, copertura, avvisi = [], [], [], {}, []
    oggi = date.today().isoformat()
    for i, passo in enumerate(passi, 1):
        nome, sub = passo["subagente"], subagenti.SUBAGENTI[passo["subagente"]]
        parti = [f"RICHIESTA DELL'UTENTE:\n{richiesta.strip()}", f"ISTRUZIONE PER QUESTO PASSO:\n{passo['istruzione']}",
                 f"DATA DI OGGI: {oggi}",
                 "SCHEMA JSON DELLA RISPOSTA:\n" + json.dumps(sub["schema"], ensure_ascii=False)]
        cop_passo = []
        try:
            if sub["usa_documenti"]:
                testo, cop_passo = subagenti.blocco_documenti(a, percorso_id, passo["documenti"], max_car)
                parti.append("DOCUMENTI:\n" + testo)
            else:
                parti.append("COMPITI DEL PERCORSO (json):\n" + json.dumps(
                    subagenti.compiti_per_prompt(a, percorso_id), ensure_ascii=False))
            for c in cop_passo:
                copertura.setdefault(c["documento_id"], c)
            risposta = servizi.chiama(servizio, sub["prompt_sistema"], "\n\n".join(parti), modello, chiave)
            dati = subagenti.estrai_json(risposta)
            err = subagenti.valida_uscita(nome, dati)
            if err:
                raise ErroreDominio("la risposta non rispetta lo schema: " + " ".join(err))
            if nome == "pianificatore":
                scarto = subagenti.filtra_piano(a, percorso_id, dati)  # G29-04: lo scarto si dice
                if scarto:
                    errori.append(f"Passo {i} ({nome}): {scarto}")
            if sub["usa_documenti"]:
                tutte = {p for c in cop_passo for p in c["pagine_incluse"]}
                fuori = sorted(set(dati.get("pagine_lette", [])) - tutte) if nome == "estrattore_scadenze" else []
                if fuori:
                    errori.append(f"Passo {i} ({nome}): il modello dichiara di aver letto pagine che non gli sono "
                                  f"state inviate ({', '.join(map(str, fuori))}): la dichiarazione non è affidabile.")
            nuove = proposte.proposte_da_uscita(a, percorso_id, nome, dati)
        except ErroreDominio as e:
            errori.append(f"Passo {i} ({nome}): {e.messaggio}")
            continue
        proposte_create.extend(nuove)
        avvisi.extend(f"Passo {i} ({nome}): {x}" for x in subagenti.avvisi_estrazione(dati))  # G41-02
        dichiarazioni.append({"passo": i, "subagente": nome,
                              "pagine_lette": dati.get("pagine_lette"), "non_trovato": dati.get("non_trovato"),
                              "non_riscontrato": dati.get("non_riscontrato"),
                              "copertura": [subagenti.dichiarazione_copertura(
                                  next((d["nome"] for d in disponibili if d["id"] == c["documento_id"]), c["documento_id"]),
                                  c) for c in cop_passo]})
    return {"piano": passi, "proposte": proposte_create, "copertura": list(copertura.values()),
            "errori": errori, "avvisi": avvisi, "dichiarazioni": dichiarazioni}
