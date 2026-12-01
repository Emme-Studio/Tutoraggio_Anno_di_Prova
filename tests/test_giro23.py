"""Regressioni dell'audit giro 23 (parte non grafica; G23-01 e G23-02 sono in tests/test_ui.py, allo strato
dell'interfaccia).

- G23-03: anni e mesi si scrivono con le cifre 0-9 (quelle del vincolo SQLite): «\uff12\uff10\uff12\uff16/\uff12\uff17» è rifiutato con un
  messaggio, non con un errore del database.
- G23-05: una scadenza prima del 1° marzo 1900 si esporta in Excel come testo AAAA-MM-GG, non come una data che Excel
  non sa rappresentare.
- G23-06: il percorso porta almeno il nome di chi lo crea (preso dal profilo se manca) e quel nome non si svuota.

Ogni test è stato eseguito sul commit 467b52c (codice di 6d81526, rev28) prima della correzione e lì falliva per la
ragione descritta nel suo commento, salvo quelli dichiarati protettivi (vedi LAVORI/AUDIT/giro23/RIMEDIAZIONE.md)."""

import sqlite3

import openpyxl
import pytest

from tutorprova import dominio, esporta
from tutorprova.dominio import ErroreDominio

LARGHE = "\uff12\uff10\uff12\uff16/\uff12\uff17"  # «2026/27» con le cifre a larghezza piena


# ---------------------------------------------------------------- G23-03

@pytest.mark.parametrize("anno", [LARGHE, "\u0662\u0660\u0662\u0666/\u0662\u0667", "2026/\uff12\uff17"])
def test_g23_03_anno_con_cifre_non_ascii(archivio, anno):
    """Sul commit 467b52c `_RE_ANNO` usava \\d: l'anno passava la validazione e il vincolo SQLite lo rifiutava con
    sqlite3.IntegrityError (nell'interfaccia: «errore imprevisto del programma»)."""
    dominio.imposta_profilo(archivio, "tutor", "T")
    try:
        dominio.crea_percorso(archivio, "tutor", {"anno_scolastico": anno, "tipo_posto": "comune"})
    except ErroreDominio as e:
        assert "AAAA/AA" in str(e)
    except sqlite3.Error as e:  # pragma: no cover - è il difetto
        pytest.fail(f"errore del database invece del messaggio: {e!r}")
    else:
        pytest.fail("anno con cifre non ASCII accettato")


@pytest.mark.parametrize("mese", ["\uff12\uff10\uff12\uff16-10", "2026-10\n"])
def test_g23_03_mese_con_cifre_non_ascii_o_a_capo(archivio, percorso_neo, mese):
    """Stessa forma (§4.2) per il mese dei giorni di servizio: cifre non ASCII e un «a capo» finale (che `$` lasciava
    passare con `match`) si rifiutano con un messaggio."""
    with pytest.raises(ErroreDominio):
        dominio.imposta_giorni_mese(archivio, "neoassunto", percorso_neo["id"], mese, 10, 5)


def test_g23_03_anno_valido_resta_valido(archivio):
    """Protettivo: un anno scritto con le cifre 0-9 (anche con spazi intorno) resta valido."""
    dominio.imposta_profilo(archivio, "tutor", "T")
    p = dominio.crea_percorso(archivio, "tutor", {"anno_scolastico": " 2026/27 ", "tipo_posto": "comune"})
    assert p["anno_scolastico"] == "2026/27"


# ---------------------------------------------------------------- G23-05

@pytest.mark.parametrize("scadenza,attesa", [("1899-12-30", "1899-12-30"), ("1900-02-28", "1900-02-28"),
                                             ("0001-01-01", "0001-01-01")])
def test_g23_05_data_prima_del_1900_resta_quella(archivio, percorso_tutor, tmp_path, scadenza, attesa):
    """Sul commit 467b52c «1899-12-30» diventava in Excel una cella di tipo data che, riaperta, valeva
    datetime.time(0, 0): la data era persa. Ora prima del 1° marzo 1900 la cella è il testo AAAA-MM-GG."""
    dominio.crea_compito(archivio, "tutor", percorso_tutor["id"],
                         {"titolo": "Antico", "fase": "avvio", "proprietario": "tutor", "scadenza": scadenza})
    f = esporta.scadenzario_xlsx(archivio, "tutor", percorso_tutor["id"], tmp_path / "s.xlsx")
    ws = openpyxl.load_workbook(f)["Scadenzario"]
    valori = [ws.cell(r, 5).value for r in range(esporta.PRIMA_RIGA_DATI, ws.max_row + 1)]
    assert attesa in valori, valori


def test_g23_05_date_normali_restano_date(archivio, percorso_tutor, tmp_path):
    """Protettivo: dal 1° marzo 1900 la scadenza resta una data di Excel."""
    dominio.crea_compito(archivio, "tutor", percorso_tutor["id"],
                         {"titolo": "Normale", "fase": "avvio", "proprietario": "tutor", "scadenza": "1900-03-01"})
    f = esporta.scadenzario_xlsx(archivio, "tutor", percorso_tutor["id"], tmp_path / "s.xlsx")
    ws = openpyxl.load_workbook(f)["Scadenzario"]
    righe = {ws.cell(r, 3).value: ws.cell(r, 5).value for r in range(esporta.PRIMA_RIGA_DATI, ws.max_row + 1)}
    assert righe["Normale"].date().isoformat() == "1900-03-01"


# ---------------------------------------------------------------- G23-06

@pytest.mark.parametrize("ruolo,chiave", [("tutor", "nome_tutor"), ("neoassunto", "nome_neoassunto")])
def test_g23_06_nome_del_creatore_dal_profilo(archivio, ruolo, chiave):
    """Sul commit 467b52c un percorso creato senza il nome del proprio ruolo restava con il nome vuoto (il contratto
    §1.2 lo chiede). Ora il nome mancante si prende dal profilo."""
    dominio.imposta_profilo(archivio, ruolo, "Nome Profilo")
    p = dominio.crea_percorso(archivio, ruolo, {"anno_scolastico": "2026/27", "tipo_posto": "comune", chiave: "  "})
    assert p[chiave] == "Nome Profilo"


def test_g23_06_senza_profilo_si_rifiuta(archivio):
    """Senza profilo (né nome) la creazione si rifiuta con un messaggio."""
    with pytest.raises(ErroreDominio, match="nome del tutor"):
        dominio.crea_percorso(archivio, "tutor", {"anno_scolastico": "2026/27", "tipo_posto": "comune"})


def test_g23_06_nome_del_creatore_non_si_svuota(archivio, percorso_tutor):
    """Sul commit 467b52c `aggiorna_percorso` accettava nome_tutor vuoto per un percorso del tutor."""
    with pytest.raises(ErroreDominio, match="non può restare vuoto"):
        dominio.aggiorna_percorso(archivio, "tutor", percorso_tutor["id"], {"nome_tutor": ""})


def test_g23_06_nome_dell_altro_ruolo_resta_facoltativo(archivio, percorso_tutor):
    """Protettivo: il nome del collega si può lasciare vuoto (si crea il percorso prima di conoscerlo)."""
    p = dominio.aggiorna_percorso(archivio, "tutor", percorso_tutor["id"], {"nome_neoassunto": ""})
    assert p["nome_neoassunto"] == "" and p["nome_tutor"] == "T"
