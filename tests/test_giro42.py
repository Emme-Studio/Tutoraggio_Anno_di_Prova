"""Regressioni dell'audit giro 42.

- G42-01: elenco delle attività e contatore delle ore nella stessa risposta descrivono lo stesso istante.
- G42-02: una quantità positiva di ore non si scrive «0» nell'avviso (né nell'Excel, che usa lo stesso testo).
- G42-03: l'avviso non suggerisce un'azione che non esiste (modificare la data).
- G42-05: la guida non indica più il vecchio metodo di apertura su macOS.
- G42-04 e la forma JavaScript di G42-02 sono in tests/test_ui.py.

Eseguito sul commit congelato del giro 42 prima della correzione: lì falliva per la ragione descritta."""

import threading
from pathlib import Path

from tutorprova import dominio
from tutorprova.db import Archivio
from tutorprova.server import create_app

H = {"X-TutorProva": "1"}
RADICE = Path(__file__).resolve().parents[1]


def test_g42_01_elenco_e_contatore_dallo_stesso_istante(tmp_path, cartella_dati, monkeypatch):
    """Sul commit congelato una registrazione arrivata fra la lettura dell'elenco e quella del contatore dava una
    risposta con 6 ore nell'elenco e 12 nel contatore. Ora la lettura avviene sotto il blocco dell'archivio: la
    registrazione concorrente arriva dopo la risposta."""
    a = Archivio(tmp_path / "a.sqlite3")
    c = create_app(a).test_client()
    assert c.post("/api/profilo", json={"ruolo": "neoassunto", "nome": "N"}, headers=H).status_code == 200
    pid = c.post("/api/percorsi", json={"anno_scolastico": "2026/27", "tipo_posto": "comune",
                                        "data_presa_servizio": "2026-09-01", "nome_tutor": "T", "nome_neoassunto": "N"},
                 headers=H).get_json()["id"]
    dominio.aggiungi_attivita(a, "neoassunto", pid, "laboratori", "2026-10-01", 6)
    originale = dominio.contatore_ore
    altro = []

    def contatore_con_scrittura_concorrente(arch, percorso_id):
        t = threading.Thread(target=dominio.aggiungi_attivita,
                             args=(arch, "neoassunto", percorso_id, "laboratori", "2026-10-02", 6))
        t.start()
        t.join(0.5)   # senza il blocco la registrazione si completa qui, fra elenco e contatore
        altro.append(t)
        return originale(arch, percorso_id)

    monkeypatch.setattr(dominio, "contatore_ore", contatore_con_scrittura_concorrente)
    d = c.get(f"/api/percorsi/{pid}/ore").get_json()
    altro[0].join(5)
    nell_elenco = sum(x["ore"] for x in d["attivita"])
    assert nell_elenco == d["contatore"]["totale"], (nell_elenco, d["contatore"]["totale"])
    a.chiudi()


def test_g42_02_ore_minime_non_scritte_come_zero(archivio, percorso_neo):
    pid = percorso_neo["id"]
    dominio.aggiungi_attivita(archivio, "neoassunto", pid, "laboratori", "2025-11-01", 0.001)
    avviso = dominio.contatore_ore(archivio, pid)["avviso_fuori_anno"]
    assert "meno di 0,01 ore non concorrono" in avviso, avviso
    assert ": 0 ore" not in avviso


def test_g42_03_avviso_senza_azioni_inesistenti(archivio, percorso_neo):
    pid = percorso_neo["id"]
    dominio.aggiungi_attivita(archivio, "neoassunto", pid, "laboratori", "2025-11-01", 2)
    avviso = dominio.contatore_ore(archivio, pid)["avviso_fuori_anno"]
    assert "Correggi la data" not in avviso, avviso
    assert "Chi ha registrato l'attività può eliminarla" in avviso


def test_g42_05_guida_mac_senza_il_metodo_superato():
    guida = (RADICE / "docs" / "GUIDA_UTENTE.md").read_text(encoding="utf-8")
    assert "con il tasto destro → *Apri* → *Apri*" not in guida
    assert "Privacy e sicurezza" in guida and "Apri comunque" in guida
