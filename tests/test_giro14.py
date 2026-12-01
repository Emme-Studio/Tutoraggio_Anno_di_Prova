"""Regressioni dell'audit giro 14: citazioni trovate solo come unità intere (niente «2 dicembre» dentro
«12 dicembre», niente equivalenze di compatibilità che cambiano il valore), revisioni che non escono mai dal
massimo neppure con gli incrementi, ordine dei compiti calcolato e validato prima dell'inserimento.

Ogni test è stato eseguito sul commit be3fa84 (codice di 81d0b6b) prima della correzione e lì falliva per la ragione
descritta nel suo commento, salvo quelli dichiarati protettivi (vedi LAVORI/AUDIT/giro14/RIMEDIAZIONE.md)."""

import pytest

from tutorprova import config, documenti, dominio, esporta
from tutorprova.ai import proposte
from tutorprova.db import Archivio
from tutorprova.dominio import MAX_INTERO_SQLITE, MAX_REVISIONE, ErroreDominio


# ---------------------------------------------------------------- G14-01

@pytest.mark.parametrize("originale,citato", [
    ("Scadenza 12 dicembre 2026", "2 dicembre 2026"),
    ("Scadenza 1-2 dicembre 2026", "2 dicembre 2026"),
    ("Scadenza 1-\n2 dicembre 2026", "2 dicembre 2026"),
    ("Scadenza 1.2 dicembre 2026", "2 dicembre 2026"),
    ("Il valore è ²0 ore", "Il valore è 20 ore"),
    ("Il valore è 20² ore", "Il valore è 20"),
    ("Consegna entro il 31 ottobre 2026-2027", "Consegna entro il 31 ottobre 2026"),
    ("Il valore è 12,5 ore", "Il valore è 12"),
    ("Il punteggio minimo è -12 punti per classe", "12 punti per classe"),
    ("Consegnato il ½ dicembre 2026", "Consegnato il 1\u20442 dicembre 2026"),
    ("Le classi riconsegnate entro marzo", "consegnate entro marzo"),
])
def test_g14_01_citazione_come_unita_intera(originale, citato):
    """Sul commit be3fa84 _contiene cercava una sottostringa: «2 dicembre 2026» era «trovato» dentro «12 dicembre»,
    «1-2 dicembre» e «1-\\n2 dicembre»; con NFKC «²0» e «20» coincidevano, e «½» era «1⁄2»."""
    assert not proposte._contiene(originale, citato)


@pytest.mark.parametrize("originale,citato", [
    ("Scadenza 2 dicembre 2026", "2 dicembre 2026"),
    ("Scadenza: 2 dicembre 2026.", "2 dicembre 2026"),
    ("Il ﬁne del bilancio è la ﬂessibilità", "il fine del bilancio è la flessibilità"),
    ("Consegna entro il 31 ottobre", "consegna entro il 31 ottobre"),
    ("Consegna entro il ３１ ottobre", "consegna entro il 31 ottobre"),
    ("- 12 dicembre: consegna del bilancio", "12 dicembre: consegna del bilancio"),
    ("Il bilancio iniziale delle competenze va con-\nsegnato entro il\n31 ottobre", "va consegnato entro il 31 ottobre"),
    ("Il «patto per lo sviluppo professionale» si firma dopo.", "il \"patto per lo sviluppo professionale\" si firma"),
    ("Consegna entro 1–2 dicembre 2026", "Consegna entro 1-2 dicembre 2026"),
    ("(entro il 31 ottobre 2026)", "entro il 31 ottobre 2026"),
])
def test_g14_01_unita_intere_e_tipografia_restano_trovate(originale, citato):
    """Protettivo: una citazione intera fra punteggiatura o spazi, legature, spazi non separabili, cifre a larghezza
    piena, un trattino d'elenco, sillabazione di parole, virgolette e trattini tipografici restano «trovate»."""
    assert proposte._contiene(originale, citato)


@pytest.mark.parametrize("scadenza,brano", [
    ("2026-12-02", "Consegna entro 1-2 dicembre 2026"),
    ("2026-12-02", "Consegna entro 1.2 dicembre 2026"),
    ("2026-10-31", "Consegna entro il 31 ottobre 2026-2027"),
    ("2026-12-12", "Consegna entro il -12 dicembre 2026"),
    ("2026-02-01", "Riferimento 1/2/2026²"),
])
def test_g14_01_data_nella_citazione_come_unita_intera(scadenza, brano):
    """Stessa forma trovata dall'autore (§4.2): sul commit be3fa84 data_nella_citazione guardava solo le cifre ASCII
    adiacenti: «2 dicembre 2026» risultava nel brano «1-2 dicembre 2026» (e così con «1.2», «2026-2027», «-12»,
    un apice dopo l'anno)."""
    assert not proposte.data_nella_citazione(scadenza, brano)


@pytest.mark.parametrize("scadenza,brano", [
    ("2026-10-31", "si consegna entro il 31/10/2026."),
    ("2026-12-02", "(scadenza: 2 dicembre 2026)"),
    ("2026-10-01", "entro il 1° ottobre 2026, in segreteria"),
    ("2026-10-01", "entro il 1º ottobre 2026"),
    ("2026-10-31", "Entro il 31 Ottobre 2026"),
    ("2026-10-31", "termine 2026-10-31 ore 12"),
])
def test_g14_01_data_nella_citazione_forme_ammesse(scadenza, brano):
    """Protettivo: le forme riconosciute (R02) fra punteggiatura, parentesi e spazi restano riconosciute."""
    assert proposte.data_nella_citazione(scadenza, brano)


def test_g14_01_approvazione_non_attribuisce_al_documento_una_data_falsa(cartella_dati, archivio, percorso_tutor,
                                                                         tmp_path):
    """Sul commit be3fa84 la proposta con «2 dicembre 2026» su un documento che dice «12 dicembre 2026» risultava
    «trovata» e, approvata con conferma, il compito aveva scadenza 02/12/2026 con natura «documento»."""
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte", "ai_privacy_ok": {"ponte": True}})
    pid = percorso_tutor["id"]
    f = tmp_path / "ptof.txt"
    f.write_text("Scadenza del bilancio: 12 dicembre 2026", encoding="utf-8")
    d = documenti.carica_documento(archivio, "tutor", pid, "ptof", f)
    q = proposte.crea(archivio, pid, "estrattore_scadenze", "nuovo_compito",
                      {"fase": "avvio", "titolo": "Bilancio", "proprietario": "neoassunto", "scadenza": "2026-12-02"},
                      {"documento_id": d["id"], "pagina": 1, "testo": "2 dicembre 2026"})
    assert q["verifica_citazione"] == "non_trovata"
    c = proposte.approva(archivio, "tutor", q["id"], {"conferma_data_documentale": True})["creato"]
    assert c["natura_scadenza"] == "utente" and c["fonte"].endswith(proposte.MARCATORE_NON_VERIFICATA)


# ---------------------------------------------------------------- G14-02

def _archivio(tmp_path, ruolo):
    a = Archivio(tmp_path / f"{ruolo}.sqlite3")
    dominio.imposta_profilo(a, ruolo, ruolo)
    p = dominio.crea_percorso(a, ruolo, {"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                         "data_presa_servizio": "2026-09-01", "nome_tutor": "T",
                                         "nome_neoassunto": "N"})
    return a, p["id"]


def _compito(a, pid):
    return dominio.crea_compito(a, "tutor", pid, {"fase": "avvio", "titolo": "Prova", "proprietario": "tutor"})["id"]


def _stimato(a, pid):
    return a.riga("SELECT id FROM compito WHERE percorso_id = ? AND natura_scadenza = 'stimata' AND creato_da = 'tutor'",
                  (pid,))["id"]


def _norma(a, pid):
    return a.riga("SELECT id FROM compito WHERE percorso_id = ? AND natura_scadenza = 'norma' AND creato_da = 'tutor' "
                  "AND codice_modello IS NOT NULL ORDER BY ordine DESC LIMIT 1", (pid,))["id"]


def _prepara(famiglia, a, pid):
    """(tabella, colonna, id della riga, operazione che incrementa quella revisione)."""
    if famiglia == "percorso":
        return "percorso", "rev", pid, lambda: dominio.aggiorna_percorso(a, "tutor", pid, {"scuola": "Altra scuola"})
    if famiglia == "definizione":
        cid = _compito(a, pid)
        return "compito", "rev_definizione", cid, lambda: dominio.modifica_compito(a, "tutor", cid, {"titolo": "Nuovo"})
    if famiglia == "definizione_stimata":
        cid = _stimato(a, pid)
        return "compito", "rev_definizione", cid, lambda: dominio.aggiorna_percorso(
            a, "tutor", pid, {"data_presa_servizio": "2026-09-15"})
    if famiglia == "definizione_norma":
        cid = _norma(a, pid)
        return "compito", "rev_definizione", cid, lambda: dominio.aggiorna_percorso(
            a, "tutor", pid, {"anno_scolastico": "2027/28"})
    if famiglia == "stato":
        cid = _compito(a, pid)
        dominio.cambia_stato(a, "tutor", cid, "in_corso")  # uno stato già impostato: revisione > 0 coerente
        return "compito", "rev_stato_tutor", cid, lambda: dominio.cambia_stato(a, "tutor", cid, "fatto")
    if famiglia == "attivita":
        aid = dominio.aggiungi_attivita(a, "tutor", pid, "peer_to_peer", "2026-10-10", 3)["id"]
        return "attivita_oraria", "rev", aid, lambda: dominio.elimina_attivita(a, "tutor", aid)
    if famiglia == "punto":
        qid = dominio.crea_punto(a, "tutor", pid, {"domanda": "Chi firma?"})["id"]
        return "punto_aperto", "rev", qid, lambda: dominio.modifica_punto(a, "tutor", qid, {"risposta": "La dirigente"})
    raise AssertionError(famiglia)


FAMIGLIE_TUTOR = ["percorso", "definizione", "definizione_stimata", "definizione_norma", "stato", "attivita", "punto"]


def _imposta(a, tabella, colonna, rid, valore):
    a.esegui(f"UPDATE {tabella} SET {colonna} = ? WHERE id = ?", (valore, rid))


@pytest.mark.parametrize("famiglia", FAMIGLIE_TUTOR)
def test_g14_02_incremento_rifiutato_al_massimo(tmp_path, famiglia):
    """Sul commit be3fa84 ogni modifica faceva rev + 1 senza controllo: da MAX_REVISIONE la revisione usciva dalla
    regola unica e il controllo d'integrità (quindi il ripristino del backup) rifiutava l'archivio."""
    a, pid = _archivio(tmp_path, "tutor")
    tabella, colonna, rid, operazione = _prepara(famiglia, a, pid)
    _imposta(a, tabella, colonna, rid, MAX_REVISIONE)
    assert dominio.valida_integrita(a) == []
    prima = esporta.confronto_canonico(a)
    with pytest.raises(ErroreDominio) as e:
        operazione()
    assert e.value.codice == 409
    assert esporta.confronto_canonico(a) == prima
    assert dominio.valida_integrita(a) == []
    a.chiudi()


@pytest.mark.parametrize("famiglia", FAMIGLIE_TUTOR)
def test_g14_02_ultimo_incremento_ammesso(tmp_path, famiglia):
    """Protettivo: da MAX_REVISIONE - 1 l'incremento arriva esattamente al massimo e l'archivio resta valido."""
    a, pid = _archivio(tmp_path, "tutor")
    tabella, colonna, rid, operazione = _prepara(famiglia, a, pid)
    _imposta(a, tabella, colonna, rid, MAX_REVISIONE - 1)
    operazione()
    assert a.riga(f"SELECT {colonna} AS r FROM {tabella} WHERE id = ?", (rid,))["r"] == MAX_REVISIONE
    assert dominio.valida_integrita(a) == []
    a.chiudi()


@pytest.mark.parametrize("operazione", ["reimposta", "elimina"])
def test_g14_02_giorni_al_massimo(tmp_path, operazione):
    """Sul commit be3fa84 anche i giorni di servizio facevano rev = rev + 1 oltre il massimo."""
    a, pid = _archivio(tmp_path, "neoassunto")
    g = dominio.imposta_giorni_mese(a, "neoassunto", pid, "2026-10", 20, 15)
    rid = a.riga("SELECT id FROM giorni_servizio WHERE percorso_id = ? AND mese = '2026-10'", (pid,))["id"]
    _imposta(a, "giorni_servizio", "rev", rid, MAX_REVISIONE)
    assert g and dominio.valida_integrita(a) == []
    prima = esporta.confronto_canonico(a)
    with pytest.raises(ErroreDominio) as e:
        if operazione == "reimposta":
            dominio.imposta_giorni_mese(a, "neoassunto", pid, "2026-10", 21, 16)
        else:
            dominio.elimina_giorni_mese(a, "neoassunto", pid, "2026-10")
    assert e.value.codice == 409
    assert esporta.confronto_canonico(a) == prima
    a.chiudi()


@pytest.mark.parametrize("tabella", ["giorni_servizio", "attivita_oraria", "punto_aperto"])
def test_g14_02_integrita_controlla_il_massimo(tmp_path, tabella):
    """Sul commit be3fa84 _valida_altre_entita controllava solo rev < 1 per giorni, attività e punti: una revisione
    oltre MAX_REVISIONE (anche oltre gli interi rappresentabili dopo un incremento) passava il controllo."""
    ruolo = "neoassunto" if tabella == "giorni_servizio" else "tutor"
    a, pid = _archivio(tmp_path, ruolo)
    if tabella == "giorni_servizio":
        dominio.imposta_giorni_mese(a, "neoassunto", pid, "2026-10", 20, 15)
    elif tabella == "attivita_oraria":
        dominio.aggiungi_attivita(a, "tutor", pid, "peer_to_peer", "2026-10-10", 3)
    else:
        dominio.crea_punto(a, "tutor", pid, {"domanda": "Chi firma?"})
    assert dominio.valida_integrita(a) == []
    a.esegui(f"UPDATE {tabella} SET rev = ?", (MAX_REVISIONE + 1,))
    assert dominio.valida_integrita(a) != []
    a.chiudi()


# ---------------------------------------------------------------- G14-03

def test_g14_03_ordine_al_massimo(tmp_path):
    """Sul commit be3fa84 crea_compito calcolava MAX(ordine) + 1 in SQL: con un ordine al massimo degli interi SQLite
    il nuovo ordine diventava un numero decimale (9.223372036854776e18) e il compito entrava con un ordine non valido."""
    a, pid = _archivio(tmp_path, "tutor")
    cid = _compito(a, pid)
    a.esegui("UPDATE compito SET ordine = ? WHERE id = ?", (MAX_INTERO_SQLITE, cid))
    assert dominio.valida_integrita(a) == []
    prima = esporta.confronto_canonico(a)
    with pytest.raises(ErroreDominio) as e:
        _compito(a, pid)
    assert e.value.codice == 409
    assert esporta.confronto_canonico(a) == prima
    assert dominio.valida_integrita(a) == []
    a.chiudi()


def test_g14_03_ultimo_ordine_ammesso(tmp_path):
    """Protettivo: da MAX_INTERO_SQLITE - 1 il nuovo compito prende esattamente il massimo, intero."""
    a, pid = _archivio(tmp_path, "tutor")
    cid = _compito(a, pid)
    a.esegui("UPDATE compito SET ordine = ? WHERE id = ?", (MAX_INTERO_SQLITE - 1, cid))
    nuovo = _compito(a, pid)
    r = a.riga("SELECT ordine, typeof(ordine) AS t FROM compito WHERE id = ?", (nuovo,))
    assert r["ordine"] == MAX_INTERO_SQLITE and r["t"] == "integer"
    assert dominio.valida_integrita(a) == []
    a.chiudi()
