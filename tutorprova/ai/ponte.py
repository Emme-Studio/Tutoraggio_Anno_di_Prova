"""Ponte copia-incolla: per chi ha solo un account gratuito di una chat e nessuna chiave API.
Nessuna rete: il programma prepara un testo da incollare nella chat e importa la risposta incollata."""

from __future__ import annotations

import json
from datetime import date

from .. import dominio
from ..db import Archivio
from ..dominio import ErroreDominio
from . import proposte, servizi, subagenti


def _sub(nome: str) -> dict:
    if not isinstance(nome, str) or nome not in subagenti.SUBAGENTI:  # G7-05: anche i tipi JSON inattesi
        raise ErroreDominio(f"Subagente sconosciuto: '{nome}'. Disponibili: {', '.join(subagenti.SUBAGENTI)}.")
    return subagenti.SUBAGENTI[nome]


def prepara(a: Archivio, percorso_id: str, subagente: str, istruzione: str, documenti_ids: list[str] | None) -> dict:
    imp = servizi.richiedi_ai_attiva()
    sub = _sub(subagente)
    dominio.leggi_percorso(a, percorso_id)
    istruzione = dominio.valida_testo(istruzione, "istruzione")  # G10-04 (audit giro 10): regole uniche
    documenti_ids = dominio.valida_elenco_documenti(documenti_ids)
    max_car = int(imp.get("max_caratteri_documento") or 60000)
    parti = [sub["prompt_sistema"], f"RICHIESTA:\n{istruzione or '(nessuna istruzione aggiuntiva)'}",
             f"DATA DI OGGI: {date.today().isoformat()}",
             "SCHEMA JSON DELLA RISPOSTA:\n" + json.dumps(sub["schema"], ensure_ascii=False, indent=2),
             "ESEMPIO DI RISPOSTA (solo per mostrare la forma: i contenuti vanno ricavati dai testi forniti):\n"
             + json.dumps(sub["esempio"], ensure_ascii=False, indent=2)]
    copertura = []
    if sub["usa_documenti"]:
        if not documenti_ids:
            raise ErroreDominio(f"Il subagente '{subagente}' ha bisogno di almeno un documento: scegline uno.")
        testo, copertura = subagenti.blocco_documenti(a, percorso_id, documenti_ids, max_car)
        # G40-01 (audit giro 40): la dichiarazione è quella costruita da blocco_documenti con lo stesso testo; non si
        # rilegge il documento, che nel frattempo potrebbe essere stato eliminato
        dichiarazioni = [c["dichiarazione"] for c in copertura]
        parti.append("COPERTURA DEI DOCUMENTI:\n" + "\n".join(dichiarazioni))
        parti.append("DOCUMENTI:\n" + testo)
    else:
        parti.append("COMPITI DEL PERCORSO (json):\n" + json.dumps(
            subagenti.compiti_per_prompt(a, percorso_id), ensure_ascii=False, indent=2))
    # D-086: il programma accetta solo il JSON, oppure un unico blocco ```json con testo intorno senza parentesi
    parti.append("Rispondi solo con l'oggetto JSON, senza testo prima o dopo e in un solo blocco.")
    return {"messaggio": "\n\n".join(parti), "copertura": copertura}


def importa(a: Archivio, ruolo: str, percorso_id: str, subagente: str, testo_incollato: str) -> dict:
    servizi.richiedi_ai_attiva()
    if ruolo not in dominio.RUOLI:
        raise ErroreDominio("Ruolo non valido.")
    _sub(subagente)
    dominio.leggi_percorso(a, percorso_id)
    dati = subagenti.estrai_json(testo_incollato)
    errori = subagenti.valida_uscita(subagente, dati)
    if errori:
        raise ErroreDominio("La risposta incollata non è conforme a quanto richiesto, quindi non è stata importata:\n- "
                            + "\n- ".join(errori), 422)
    avvisi = subagenti.avvisi_estrazione(dati)  # G41-02
    if subagente == "pianificatore":
        scarto = subagenti.filtra_piano(a, percorso_id, dati)  # G29-04: lo scarto si dice
        if scarto:
            avvisi.append(scarto)
    return {"proposte": proposte.proposte_da_uscita(a, percorso_id, subagente, dati), "avvisi": avvisi}
