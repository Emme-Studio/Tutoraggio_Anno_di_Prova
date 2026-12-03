"""Esportazioni (xlsx, ics) e backup/ripristino JSON."""

from __future__ import annotations

import hashlib
import json
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

from . import APP_VERSION, dominio
from . import modello_nazionale as mn
from .db import SCHEMA_VERSIONE, Archivio, ErroreArchivio
from .dominio import ErroreDominio

COLONNE_SCADENZARIO = ["N.", "Fase", "Attività", "Chi", "Scadenza", "Natura scadenza", "Giorni mancanti", "Stato",
                       "Stato tutor", "Stato neoassunto", "Modulo", "Consegna a", "Fonte", "Note"]
COLORI_CHI = {"tutor": "C6EFCE", "neoassunto": "BDD7EE", "entrambi": "F8CBAD", "scuola": "D9D9D9"}
NATURE_ETICHETTA = {"documento": "letta in un documento", "norma": "dalla norma", "stimata": "stimata dal programma",
                    "utente": "inserita a mano", "nessuna": "non indicata"}
RIGA_INTESTAZIONE = 2  # la riga 1 porta la data di esportazione
PRIMA_RIGA_DATI = 3

TABELLE_BACKUP = ("profilo", "percorso", "compito", "storia_proprietario", "attivita_oraria", "giorni_servizio", "documento",
                  "testo_pagina", "checklist", "punto_aperto", "proposta_ai")  # ordine compatibile con le chiavi esterne
SCHEMA_BACKUP = f"tutorprova.backup/{SCHEMA_VERSIONE}"
SCHEMI_BACKUP_AMMESSI = (SCHEMA_BACKUP, "tutorprova.backup/2")
AVVERTENZA_BACKUP = ("Il backup contiene i dati e il testo estratto dei documenti, ma NON i file dei documenti "
                     "caricati (copie interne): vanno conservati a parte o ricaricati.")


# ---------------------------------------------------------------- xlsx

def _neutralizza_formule(wb) -> None:
    """R10 (audit giro 1): un testo che comincia come una formula (scritto dall'utente o proposto dall'AI)
    resta testo nel file Excel: openpyxl lo scriverebbe come formula eseguibile."""
    for ws in wb.worksheets:
        for riga in ws.iter_rows():
            for cella in riga:
                # G8-04 (audit giro 8): ogni testo resta testo (non solo quelli che sembrano formule: anche
                # «#N/A» e simili, che openpyxl scriverebbe come cella di errore); il programma non scrive formule
                if isinstance(cella.value, str):
                    cella.data_type = "s"


MAX_CARATTERI_CELLA = 32767  # limite di Excel per cella (openpyxl tronca oltre, senza avviso)


def _controlla_cella(valori: list, foglio: str, riga: int, intestazioni: list[str]) -> None:
    """G7-04 (audit giro 7): nessuna perdita silenziosa. Un testo che Excel non può contenere ferma l'esportazione con
    un messaggio che dice dove si trova."""
    for j, v in enumerate(valori):
        if isinstance(v, str) and dominio.RE_CONTROLLO.search(v):
            # G8-05 (audit giro 8): seconda difesa per dati scritti prima della regola d'ingresso
            raise ErroreDominio(f"Esportazione Excel non possibile: nel foglio «{foglio}», riga {riga}, colonna "
                                f"«{intestazioni[j]}» il testo contiene caratteri non ammessi (invisibili o di controllo). "
                                "Correggilo nel programma e riprova.")
        if isinstance(v, str) and len(v) > MAX_CARATTERI_CELLA:
            raise ErroreDominio(f"Esportazione Excel non possibile: nel foglio «{foglio}», riga {riga}, colonna "
                                f"«{intestazioni[j]}» c'è un testo di {len(v)} caratteri, ma Excel ne accetta al "
                                f"massimo {MAX_CARATTERI_CELLA} per cella. Accorcialo nel programma e riprova.")


def scadenzario_xlsx(a: Archivio, ruolo: str, percorso_id: str, destinazione: Path,
                     oggi: date | None = None) -> Path:
    oggi = oggi or date.today()
    percorso = dominio.leggi_percorso(a, percorso_id)
    compiti = dominio.elenco_compiti(a, ruolo, percorso_id, oggi=oggi)
    destinazione = Path(destinazione)

    wb = Workbook()
    ws = wb.active
    ws.title = "Scadenzario"
    ws.cell(1, 1, f"Esportato il {oggi.isoformat()}: giorni mancanti calcolati a quella data")
    ws.cell(1, 1).font = Font(italic=True)
    for j, nome in enumerate(COLONNE_SCADENZARIO, start=1):
        c = ws.cell(RIGA_INTESTAZIONE, j, nome)
        c.font = Font(bold=True)
        c.fill = PatternFill("solid", fgColor="FFFFFF")
    for i, t in enumerate(compiti, start=1):
        r = PRIMA_RIGA_DATI + i - 1
        prop = t["proprietario"]
        sig_t = prop in ("tutor", "entrambi", "scuola")
        sig_n = prop in ("neoassunto", "entrambi")
        valori = [
            i, mn.FASI.get(t["fase"], t["fase"]), t["titolo"], prop,
            _data_excel(t["scadenza"]),
            NATURE_ETICHETTA[t["natura_scadenza"]], t["giorni_mancanti"], t["stato_complessivo"],
            t["stato_tutor"] if sig_t else "", t["stato_neoassunto"] if sig_n else "",
            mn.TIPI_DOCUMENTO[t["documento_tipo"]]["nome"] if t["documento_tipo"] else "",
            t["consegna_a"], t["fonte"], t["note"],
        ]
        _controlla_cella(valori, ws.title, r, COLONNE_SCADENZARIO)
        for j, v in enumerate(valori, start=1):
            c = ws.cell(r, j, v)
            if j == 5 and v is not None:
                c.number_format = "YYYY-MM-DD" if isinstance(v, date) else "@"
            if j in (3, 13, 14):
                c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.cell(r, 4).fill = PatternFill("solid", fgColor=COLORI_CHI[prop])
    for lettera, larghezza in zip("ABCDEFGHIJKLMN", (5, 18, 50, 12, 12, 22, 10, 13, 13, 15, 30, 18, 45, 30)):
        ws.column_dimensions[lettera].width = larghezza
    ws.freeze_panes = ws.cell(PRIMA_RIGA_DATI, 4)

    wo = wb.create_sheet("Ore")
    # G46-02 (audit giro 46): «Ore registrate» resta numerica e sommabile (Excel ha 15 cifre di precisione); «Valore
    # esatto» riporta in testo la somma decimale con cui il programma ha deciso l'esito
    wo.append(["Categoria", "Ore registrate", "Soglia", "Regola", "Fonte", "Esito", "Valore esatto"])
    cont = dominio.contatore_ore(a, percorso_id)
    for c in cont["categorie"]:
        # G44-01 (audit giro 44): la colonna «Ore registrate» porta le ore effettive (sommabili), non quelle arrotondate
        wo.append([c["categoria"], c["ore_effettive"], c["soglia"], c["regola"], c["fonte"], _esito_ore(c), c["ore_esatte"]])
    # G6-05 (audit giro 6): la colonna è «Esito», quindi un esito in parole (non «sotto soglia: sì/no»)
    wo.append(["TOTALE", cont["totale_effettivo"], cont["soglia_totale"], "almeno 50 ore", "DM 226/2022 art. 1 c. 5",
               _esito_ore({"sotto_soglia": cont["sotto_soglia"], "tipo_soglia": "minimo"}), cont["totale_esatto"]])
    if cont["avviso_fuori_anno"]:  # G41-01 (audit giro 41): la stessa avvertenza dell'interfaccia
        wo.append(["ATTENZIONE", None, None, cont["avviso_fuori_anno"], "", "", ""])
    for c in wo[1]:
        c.font = Font(bold=True)

    wp = wb.create_sheet("Punti aperti")
    intest_punti = ["Domanda", "Cosa dicono i documenti", "A chi chiedere", "Risposta", "Stato", "Aperto da"]
    wp.append(intest_punti)
    for p in dominio.elenco_punti(a, percorso_id):
        riga_p = [p["domanda"], p["cosa_dicono_documenti"], p["a_chi_chiedere"], p["risposta"], p["stato"],
                  p["creato_da"]]
        _controlla_cella(riga_p, wp.title, wp.max_row + 1, intest_punti)
        wp.append(riga_p)
    for c in wp[1]:
        c.font = Font(bold=True)

    wb.properties.title = f"Scadenzario {percorso['anno_scolastico']}"
    destinazione.parent.mkdir(parents=True, exist_ok=True)
    _neutralizza_formule(wb)
    wb.save(destinazione)
    return destinazione


# ---------------------------------------------------------------- ics

def _escape_ics(testo: str) -> str:
    if dominio.RE_CONTROLLO.search(testo):  # G8-05 (audit giro 8): la RFC 5545 non li ammette nei testi
        raise ErroreDominio("Esportazione del calendario non possibile: un testo contiene caratteri non ammessi "
                            "(invisibili o di controllo). Correggilo nel programma e riprova.")
    return (testo.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,")
            .replace("\r\n", "\\n").replace("\n", "\\n").replace("\r", "\\n"))


def _piega(riga: str) -> list[str]:
    """RFC 5545 §3.1: righe di al più 75 ottetti (CRLF escluso); continuazione con uno spazio iniziale."""
    out, corrente, ottetti = [], "", 0
    limite = 75
    for ch in riga:
        n = len(ch.encode("utf-8"))
        if ottetti + n > limite:
            out.append(corrente)
            corrente, ottetti, limite = " ", 1, 75
        corrente += ch
        ottetti += n
    out.append(corrente)
    return out


def _esito_ore(c: dict) -> str:
    if c.get("oltre_soglia"):
        return "oltre il limite ordinario"
    if c.get("sotto_soglia"):
        return "sotto la soglia"
    return "nel limite" if c.get("tipo_soglia") == "massimo" else "soglia raggiunta"


PRIMA_DATA_EXCEL = date(1900, 3, 1)


def _data_excel(scadenza: str | None):
    """G23-05 (audit giro 23): Excel non rappresenta le date prima del 1900 e conta in modo diverso dagli altri
    programmi i primi due mesi del 1900 (il 29 febbraio 1900 che non esiste): prima del 1° marzo 1900 la data si scrive
    come testo AAAA-MM-GG, così resta quella; dal 1° marzo 1900 è una data di Excel."""
    if not scadenza:
        return None
    valore = date.fromisoformat(scadenza)
    return valore if valore >= PRIMA_DATA_EXCEL else valore.isoformat()


def scadenze_ics(a: Archivio, percorso_id: str, destinazione: Path, adesso: datetime | None = None) -> Path:
    dominio.leggi_percorso(a, percorso_id)
    stampa = (adesso or datetime.now(timezone.utc)).strftime("%Y%m%dT%H%M%SZ")
    righe = ["BEGIN:VCALENDAR", "VERSION:2.0", f"PRODID:-//Emme Studio//Tutor e Prova {APP_VERSION}//IT",
             "CALSCALE:GREGORIAN", "METHOD:PUBLISH"]
    for t in dominio.elenco_compiti(a, "tutor", percorso_id):
        if not t["scadenza"]:
            continue
        inizio = date.fromisoformat(t["scadenza"])
        # G11-03 (audit giro 10/11): date sempre a otto cifre (strftime non completa gli anni sotto il 1000 su ogni
        # sistema) e, per l'ultimo giorno rappresentabile, niente DTEND: per la RFC 5545 (§3.6.1) un evento con
        # DTSTART di tipo data senza DTEND dura un giorno. Negli altri casi DTEND è il giorno dopo (esclusivo).
        date_evento = [f"DTSTART;VALUE=DATE:{inizio.isoformat().replace('-', '')}"]
        if inizio < date.max:
            date_evento.append(f"DTEND;VALUE=DATE:{(inizio + timedelta(days=1)).isoformat().replace('-', '')}")
        descrizione = f"Fonte: {t['fonte']}\nNatura della scadenza: {NATURE_ETICHETTA[t['natura_scadenza']]}"
        righe += ["BEGIN:VEVENT", f"UID:{t['id']}@tutorprova", f"DTSTAMP:{stampa}",
                  *date_evento,
                  f"SUMMARY:{_escape_ics(t['titolo'] + ' (' + dominio.ETICHETTE_RUOLO[t['proprietario']] + ')')}",
                  f"DESCRIPTION:{_escape_ics(descrizione)}", "TRANSP:TRANSPARENT", "END:VEVENT"]
    righe.append("END:VCALENDAR")
    fisiche = [p for r in righe for p in _piega(r)]
    destinazione = Path(destinazione)
    destinazione.parent.mkdir(parents=True, exist_ok=True)
    destinazione.write_bytes(("\r\n".join(fisiche) + "\r\n").encode("utf-8"))
    return destinazione


# ---------------------------------------------------------------- backup / ripristino

def _righe_tabella(a: Archivio, tabella: str) -> list[dict]:
    return a.righe(f"SELECT * FROM {tabella}")  # nome da elenco fisso interno


def backup_json(a: Archivio) -> dict:
    """G4-04 (audit giro 4): tutte le tabelle si leggono nella stessa transazione, cioè nello stesso istante:
    nessuna scrittura concorrente può produrre un backup con righe figlie senza la riga padre."""
    with a.transazione():
        return {"schema": SCHEMA_BACKUP, "app_versione": APP_VERSION,
                "creato_il": dominio.adesso(), "avvertenza": AVVERTENZA_BACKUP,
                "tabelle": {t: _righe_tabella(a, t) for t in TABELLE_BACKUP}}


def _controlla_tipi(tabella: str, riga: dict, info: dict) -> None:
    """G3-04 (audit giro 3): ogni valore deve avere il tipo della sua colonna PRIMA dell'inserimento, perché SQLite
    converte in silenzio (true → 1, "50" → 50) e un booleano o un decimale non si riconoscerebbero più dopo."""
    import math
    for nome, valore in riga.items():
        tipo = info.get(nome, "")
        if valore is None:
            continue
        if isinstance(valore, bool):
            ok = False
        elif tipo == "INTEGER":
            ok = isinstance(valore, int)
        elif tipo == "REAL":
            ok = isinstance(valore, (int, float)) and math.isfinite(valore)
        elif tipo == "TEXT":
            ok = isinstance(valore, str)
        else:
            ok = isinstance(valore, (int, float, str))
        if not ok:
            raise ErroreDominio(f"Il backup contiene un valore di tipo errato ({tabella}.{nome} = {valore!r}): "
                                "ripristino annullato.")


def ripristina_json(a: Archivio, dati: dict) -> None:
    # G21-02: un backup dello schema 2 (senza gli avvisi dei documenti) resta ripristinabile, con avvisi vuoti
    if not isinstance(dati, dict) or dati.get("schema") not in SCHEMI_BACKUP_AMMESSI:
        raise ErroreDominio("Il file non è un backup di questa versione del programma "
                            f"(atteso schema '{SCHEMA_BACKUP}', trovato {dati.get('schema')!r}): ripristino annullato."
                            if isinstance(dati, dict) else "Il file di backup non è valido: ripristino annullato.")
    tabelle = dati.get("tabelle")
    if not isinstance(tabelle, dict) or set(tabelle) != set(TABELLE_BACKUP):
        raise ErroreDominio("Il backup è incompleto o ha tabelle sconosciute: ripristino annullato.")
    try:
        with a.transazione():
            # G4-04: il controllo "archivio vuoto" sta nella stessa transazione delle scritture
            pieni = [t for t in TABELLE_BACKUP if a.riga(f"SELECT 1 AS x FROM {t} LIMIT 1")]
            if pieni:
                raise ErroreDominio("L'archivio non è vuoto (contiene dati in: " + ", ".join(pieni) + "): il "
                                    "ripristino è consentito solo su un archivio vuoto, per non sovrascrivere nulla.",
                                    409)
            for t in TABELLE_BACKUP:
                info = {r["name"]: (r["type"] or "").upper() for r in a.righe(f"PRAGMA table_info({t})")}
                colonne = set(info)
                righe = tabelle[t]
                if not isinstance(righe, list):
                    raise ErroreDominio(f"Il backup è danneggiato nella tabella '{t}': ripristino annullato.")
                for r in righe:
                    if not isinstance(r, dict) or not r or not set(r) <= colonne:
                        raise ErroreDominio(f"Il backup contiene colonne sconosciute nella tabella '{t}': "
                                            "ripristino annullato.")
                    _controlla_tipi(t, r, info)  # G3-04: tipi JSON prima che SQLite li converta
                    if t == "documento":
                        from .documenti import percorso_interno
                        percorso_interno(r.get("file_interno"))  # R08: nessun percorso fuori dalla cartella
                    nomi = list(r)
                    a.esegui(f"INSERT INTO {t} ({', '.join(nomi)}) VALUES ({', '.join('?' * len(nomi))})",
                             tuple(r[n] for n in nomi))
            # G2-02 (audit giro 2): le regole di dominio valgono anche per i dati che arrivano da un backup;
            # la transazione si conferma solo se l'archivio ripristinato le rispetta tutte.
            errori = dominio.valida_integrita(a)
            if errori:
                raise ErroreDominio("Il backup contiene dati non validi: ripristino annullato, l'archivio è rimasto "
                                    "vuoto. Primi problemi: " + "; ".join(errori[:5]) + ".")
    except (ErroreDominio, ErroreArchivio):
        raise  # G58-01, stessa forma: l'errore dell'archivio arriva con il suo messaggio di recupero
    except Exception as e:  # noqa: BLE001 - qualunque errore del database diventa un messaggio, dati intatti
        raise ErroreDominio(f"Ripristino annullato, l'archivio è rimasto vuoto ({type(e).__name__}: {e}).")


def confronto_canonico(a: Archivio) -> str:
    """sha256 di una serializzazione canonica (tabelle in ordine fisso, righe ordinate) di tutte le tabelle."""
    canone = {}
    for t in TABELLE_BACKUP:
        righe = [json.dumps(r, sort_keys=True, ensure_ascii=False) for r in _righe_tabella(a, t)]
        canone[t] = sorted(righe)
    blob = json.dumps(canone, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()
