"""Regressioni dell'audit giro 46.

- G46-03: una risposta JSON malformata non si importa recuperando un oggetto annidato (ponte e richiesta diretta
  passano dalla stessa estrazione).
- G46-01: la somma decimale delle ore è esatta anche con addendi di molti ordini di grandezza diversi.
- G46-02: il foglio Ore porta, accanto alle ore numeriche, il valore esatto con cui il programma decide l'esito.

Eseguito sul commit congelato del giro 46 prima della correzione: lì falliva per la ragione descritta."""

import json

import pytest
from openpyxl import load_workbook

from tutorprova import config, dominio, esporta
from tutorprova.ai import ponte, proposte, subagenti
from tutorprova.dominio import ErroreDominio

TRONCATO = '{"risposta_incompleta": {"risposta": "Test", "citazioni": [], "non_riscontrato": ""}'


def _importa_e_verifica_rifiuto(archivio, percorso_tutor, incollato):
    pid = percorso_tutor["id"]
    config.scrivi_impostazioni({"ai_attiva": True, "ai_servizio": "ponte"})
    with pytest.raises(ErroreDominio, match="non è (JSON )?valido"):
        ponte.importa(archivio, "tutor", pid, "lettore_documenti", incollato)
    assert proposte.elenco(archivio, pid) == []


def test_g46_03_json_malformato_rifiutato(archivio, percorso_tutor):
    """Sul commit congelato l'oggetto esterno, troncato, falliva e si prendeva quello interno: la proposta nasceva da
    un frammento della risposta."""
    _importa_e_verifica_rifiuto(archivio, percorso_tutor, TRONCATO)


def test_g46_03_json_malformato_con_testo_intorno(archivio, percorso_tutor):
    _importa_e_verifica_rifiuto(archivio, percorso_tutor, "Ecco:\n" + TRONCATO + "\nFine.")


def test_g46_03_json_malformato_nel_recinto(archivio, percorso_tutor):
    _importa_e_verifica_rifiuto(archivio, percorso_tutor, "```json\n" + TRONCATO + "\n```")


def test_g46_03_testo_con_graffe_chiuse_prima_del_json_resta_accettato():
    """Dal giro 50 la tolleranza per la prosa intorno al JSON non c'è più (D-086, decisione del committente): senza un
    blocco di codice si accetta solo il JSON. Il nome del test resta per continuità con le prove di discriminazione."""
    for testo in ('Ecco il JSON {non è questo} richiesto:\n{"a": 1}\nFine.', 'Testo "con {graffe tra virgolette"\n{"b": 2}'):
        with pytest.raises(ErroreDominio, match="non è JSON valido da sola"):
            subagenti.estrai_json(testo)
    assert subagenti.estrai_json('Ecco il JSON richiesto:\n```json\n{"a": 1}\n```\nFine.') == {"a": 1}


def test_g46_01_somma_esatta_anche_con_addendi_minimi(archivio, percorso_neo):
    """Sul commit congelato 6 + 1e-30 ore di incontri davano 6 («entro il limite»): la precisione del contesto
    decimale (28 cifre) perdeva l'addendo."""
    pid = percorso_neo["id"]
    for ore in (6.0, 1e-30):
        dominio.aggiungi_attivita(archivio, "neoassunto", pid, "incontri", "2026-10-01", ore)
    inc = next(c for c in dominio.contatore_ore(archivio, pid)["categorie"] if c["categoria"] == "incontri")
    assert inc["oltre_soglia"] is True, inc
    assert inc["ore_esatte"] == "6," + "0" * 29 + "1", inc["ore_esatte"]


def test_g46_02_valore_esatto_nel_foglio_excel(archivio, percorso_neo, tmp_path):
    """Sul commit congelato 6 + 1e-16 ore davano nel foglio «6 | 6 | oltre il limite ordinario»: l'esito non si
    ricostruiva dal dato. Ora la colonna «Valore esatto» riporta 6,0000000000000001."""
    pid = percorso_neo["id"]
    for ore in (6.0, 1e-16):
        dominio.aggiungi_attivita(archivio, "neoassunto", pid, "incontri", "2026-10-01", ore)
    f = tmp_path / "s.xlsx"
    esporta.scadenzario_xlsx(archivio, "neoassunto", pid, f)
    righe = [[x.value for x in r] for r in load_workbook(f)["Ore"].iter_rows()]
    assert righe[0][-1] == "Valore esatto", righe[0]
    inc = next(r for r in righe if r[0] == "incontri")
    assert inc[5] == "oltre il limite ordinario" and inc[6] == "6,0000000000000001", inc
    tot = next(r for r in righe if r[0] == "TOTALE")
    assert tot[6] == "6,0000000000000001", tot
