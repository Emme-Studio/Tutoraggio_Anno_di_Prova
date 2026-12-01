"""Regressioni dell'audit giro 31 (parte del dominio; G31-01 all'interfaccia e G31-02 sono in tests/test_ui.py).

- G31-01: un'eliminazione della chiave non può essere seguita, a metà, dal completamento di un salvataggio iniziato
  prima: le operazioni sulle chiavi sono serializzate.

Eseguito sul commit congelato del giro 31 prima della correzione: lì falliva per la ragione descritta."""

import threading
import time

from tutorprova.ai import chiavi


class _PortachiaviLento:
    """Portachiavi finto: `set_password` si ferma finché il test non lo lascia proseguire."""

    def __init__(self):
        self.dati = {}
        self.entrato = threading.Event()
        self.procedi = threading.Event()

    def set_password(self, app, servizio, valore):
        self.entrato.set()
        self.procedi.wait(5)
        self.dati[servizio] = valore

    def get_password(self, app, servizio):
        return self.dati.get(servizio)

    def delete_password(self, app, servizio):
        self.dati.pop(servizio, None)


def test_g31_01_eliminazione_non_annullata_da_un_salvataggio_precedente(monkeypatch):
    """Sul commit congelato: salvataggio iniziato, eliminazione eseguita mentre il salvataggio era a metà, poi il
    salvataggio terminava e la chiave «eliminata» risultava salvata."""
    kr = _PortachiaviLento()
    kr.dati["openai"] = "vecchia-chiave-di-prova"
    monkeypatch.setattr(chiavi, "_kr", lambda: kr)
    chiavi._SESSIONE.clear()
    salva = threading.Thread(target=chiavi.imposta_chiave, args=("openai", "nuova-chiave-di-prova"))
    salva.start()
    assert kr.entrato.wait(5)
    elimina = threading.Thread(target=chiavi.elimina_chiave, args=("openai",))
    elimina.start()
    time.sleep(0.3)          # l'eliminazione, se non è serializzata, avviene adesso, a salvataggio in corso
    kr.procedi.set()
    salva.join(5)
    elimina.join(5)
    assert kr.get_password("tutorprova", "openai") is None, kr.dati
