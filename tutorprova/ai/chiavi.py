"""Chiavi API: portachiavi di sistema oppure sola memoria di sessione (C29, D-013). Mai su disco in chiaro."""

from __future__ import annotations

import threading

from .. import APP_SLUG
from ..dominio import ErroreDominio
from .servizi import ETICHETTE, SERVIZI_CON_CHIAVE, chiave_ammessa

_SESSIONE: dict[str, str] = {}
# G31-01 (audit giro 31): salvataggio, lettura ed eliminazione di una chiave sono serializzati: un'eliminazione non
# può essere seguita, a metà, dal completamento di un salvataggio iniziato prima
_BLOCCO_CHIAVI = threading.RLock()


def _controlla(servizio: str) -> bool:
    """True se il servizio usa una chiave."""
    if servizio in ("ollama", "ponte"):
        return False
    if servizio not in SERVIZI_CON_CHIAVE:
        raise ErroreDominio(f"Servizio AI sconosciuto: '{servizio}'.")
    return True


# G59-01 (audit giro 59): la chiave va solo nei portachiavi del sistema operativo, cifrati e protetti dall'account
# dell'utente. Un altro backend della libreria keyring (per esempio uno che salva in un file in chiaro, o uno che non
# conserva nulla) non è ammesso: la chiave resta solo nella memoria della sessione, con l'avviso.
MODULI_PORTACHIAVI_SICURI = ("keyring.backends.Windows", "keyring.backends.macOS", "keyring.backends.SecretService",
                             "keyring.backends.libsecret", "keyring.backends.kwallet")


# G60-01 (audit giro 60): senza portachiavi raggiungibile non si può sapere se vi è rimasta una chiave salvata prima
AVVISO_PRECEDENTE_NON_VERIFICABILE = ("Il portachiavi del sistema non è raggiungibile in questo momento: se una "
                                      "chiave era stata salvata in precedenza, potrebbe essere ancora lì e tornare "
                                      "attiva quando il portachiavi sarà di nuovo disponibile. Controlla in "
                                      "Gestione credenziali (Windows) o Accesso Portachiavi (Mac).")


def _backend_sicuro(backend) -> bool:
    try:
        from keyring.backends.chainer import ChainerBackend
        if isinstance(backend, ChainerBackend):
            figli = list(backend.backends)
            return bool(figli) and all(_backend_sicuro(f) for f in figli)
    except Exception:  # noqa: BLE001
        return False
    return type(backend).__module__ in MODULI_PORTACHIAVI_SICURI


def _kr_e_motivo():
    """(backend, None) se il portachiavi attivo è uno di quelli sicuri del sistema; altrimenti (None, motivo).
    G64-01 (audit giro 64): si restituisce il backend verificato, non il modulo keyring: le operazioni avvengono così
    sull'oggetto controllato, e un portachiavi composto si riconosce (prima `_componenti` riceveva il modulo e la
    scomposizione del giro 63 non avveniva mai)."""
    try:
        import keyring
        backend = keyring.get_keyring()
    except Exception:  # noqa: BLE001
        return None, "assente"
    if not _backend_sicuro(backend):
        return None, f"non sicuro:{type(backend).__name__}"
    return backend, None


def _kr():
    return _kr_e_motivo()[0]


def imposta_chiave(servizio: str, chiave: str) -> dict:
    if not _controlla(servizio):
        return {"persistente": False, "avviso": f"'{servizio}' non richiede una chiave: nessuna chiave salvata."}
    if chiave is not None and not isinstance(chiave, str):
        raise ErroreDominio("La chiave API deve essere un testo.")
    chiave = (chiave or "").strip()
    if not chiave:
        raise ErroreDominio("La chiave è vuota.")
    if not chiave_ammessa(chiave):
        raise ErroreDominio("La chiave API contiene caratteri non ammessi (spazi, a capo, lettere accentate o "
                            "caratteri invisibili): copiala di nuovo dalla pagina del servizio.")
    with _BLOCCO_CHIAVI:
        kr = _kr()
        motivo = None if kr is not None else _kr_e_motivo()[1]
        # G60-01 (audit giro 60): senza portachiavi raggiungibile la presenza di una chiave precedente non è verificata
        precedente = "nessuna" if kr is not None else "non_verificata"
        if kr is not None:
            try:
                kr.set_password(APP_SLUG, servizio, chiave)
                # G59-02 (audit giro 59): un salvataggio senza errori non prova che la chiave sia stata conservata:
                # si rilegge, e vale come salvata solo se coincide
                if kr.get_password(APP_SLUG, servizio) != chiave:
                    raise RuntimeError("il portachiavi non ha conservato la chiave")
                # G65-01 (audit giro 65): in un portachiavi composto la nuova chiave va nel primo componente; una
                # chiave diversa salvata in un altro componente resterebbe lì e potrebbe tornare in uso
                # (si tolgono solo valori diversi dalla nuova chiave, componente per componente: la nuova non si tocca)
                altre = _togli_chiavi_diverse(kr, servizio, chiave)
                _SESSIONE.pop(servizio, None)
                etichetta = ETICHETTE[servizio]
                if altre == "rimasta":
                    return {"persistente": True, "precedente_rimasta": True,
                            "avviso": f"La nuova chiave di {etichetta} è salvata, ma una chiave precedente è ancora "
                                      "in un altro portachiavi del sistema: se quello in uso cambia, potrebbe tornare "
                                      "attiva. Rimuovila da Gestione credenziali (Windows), Accesso Portachiavi (Mac) "
                                      "o dal portachiavi del tuo sistema."}
                if altre == "incerta":
                    return {"persistente": True, "precedente_incerta": True,
                            "avviso": f"La nuova chiave di {etichetta} è salvata, ma non è stato possibile verificare "
                                      "tutti i portachiavi del sistema: una chiave precedente potrebbe essere ancora "
                                      "salvata in uno di essi e tornare attiva. Controlla in Gestione credenziali "
                                      "(Windows), Accesso Portachiavi (Mac) o nel portachiavi del tuo sistema."}
                return {"persistente": True, "avviso": ""}
            except Exception:  # noqa: BLE001
                # G58-02 (audit giro 58): la nuova chiave non è stata salvata; una chiave precedente rimasta nel
                # portachiavi tornerebbe attiva al prossimo avvio: si prova a toglierla e si dice com'è andata
                precedente = _togli_precedente(kr, servizio)
        _SESSIONE[servizio] = chiave
    etichetta = ETICHETTE[servizio]
    if precedente == "rimasta":
        return {"persistente": False, "precedente_rimasta": True,
                "avviso": f"Il portachiavi di sistema non ha accettato la nuova chiave di {etichetta}, e la chiave "
                          "precedente è ancora salvata: in questa sessione si usa la nuova, ma al prossimo avvio "
                          "tornerebbe la precedente. Rimuovila da Gestione credenziali (Windows) o Accesso "
                          "Portachiavi (Mac), oppure reinserisci la nuova chiave al prossimo avvio."}
    if precedente == "incerta":
        # G59-03 (audit giro 59): se non si è potuto verificare, non lo si dichiara come certo
        return {"persistente": False, "precedente_incerta": True,
                "avviso": f"Il portachiavi di sistema non ha accettato la nuova chiave di {etichetta}, e non è stato "
                          "possibile verificare se vi è rimasta una chiave precedente: in questa sessione si usa la "
                          "nuova; se ce n'era una precedente, al prossimo avvio potrebbe tornare. Controlla in Gestione "
                          "credenziali (Windows) o Accesso Portachiavi (Mac)."}
    extra = {"precedente_incerta": True} if precedente == "non_verificata" else {}
    coda = (" " + AVVISO_PRECEDENTE_NON_VERIFICABILE) if precedente == "non_verificata" else ""
    if motivo and motivo.startswith("non sicuro:"):
        return {"persistente": False, **extra,
                "avviso": f"Il portachiavi disponibile ({motivo.split(':', 1)[1]}) non è uno di quelli sicuri del "
                          f"sistema: per non salvarla in un posto non protetto, la chiave di {etichetta} vale solo "
                          "finché il programma resta aperto e andrà reinserita al prossimo avvio." + coda}
    return {"persistente": False, **extra,
            "avviso": f"Il portachiavi di sistema non è disponibile: la chiave di {etichetta} "
                      "vale solo finché il programma resta aperto e andrà reinserita al prossimo avvio." + coda}


def _componenti(kr) -> list:
    """G63-01 (audit giro 63): i portachiavi semplici di un portachiavi composto (ChainerBackend); altrimenti [kr]."""
    try:
        from keyring.backends.chainer import ChainerBackend
    except Exception:  # noqa: BLE001
        return [kr]
    if isinstance(kr, ChainerBackend):
        foglie = []
        for figlio in kr.backends:
            foglie.extend(_componenti(figlio))
        return foglie
    return [kr]


def _cancella_dove_presente(kr, servizio: str) -> None:
    """G63-01 (audit giro 63): in un portachiavi composto `get_password` cerca in tutti i componenti, ma
    `delete_password` agisce solo sul primo (che può non avere la chiave e rispondere con un errore). Si cancella
    quindi in ogni componente che ha la chiave. Se un componente fallisce si prosegue con gli altri e alla fine si
    rilancia il primo errore: chi chiama verifica comunque sull'aggregato."""
    errore = None
    for b in _componenti(kr):
        try:
            # G66-01 (audit giro 66): anche una voce vuota è una voce salvata
            if b.get_password(APP_SLUG, servizio) is not None:
                b.delete_password(APP_SLUG, servizio)
        except Exception as e:  # noqa: BLE001
            if errore is None:
                errore = e
    if errore is not None:
        raise errore


def _togli_chiavi_diverse(kr, servizio: str, nuova: str) -> str:
    """G65-01 (audit giro 65): dopo un salvataggio riuscito toglie da ogni componente le chiavi diverse da quella appena
    salvata, poi rilegge ogni componente. Restituisce "pulito", "rimasta" (accertato) o "incerta" (un componente non
    si è potuto leggere)."""
    componenti = _componenti(kr)
    for b in componenti:
        try:
            valore = b.get_password(APP_SLUG, servizio)
            if valore is not None and valore != nuova:
                b.delete_password(APP_SLUG, servizio)
        except Exception:  # noqa: BLE001
            pass   # si prosegue con gli altri; la rilettura dirà com'è andata
    rimasta = incerta = False
    for b in componenti:
        try:
            valore = b.get_password(APP_SLUG, servizio)
            if valore is not None and valore != nuova:
                rimasta = True
        except Exception:  # noqa: BLE001
            incerta = True
    return "rimasta" if rimasta else "incerta" if incerta else "pulito"


def _togli_precedente(kr, servizio: str) -> str:
    """Dopo un salvataggio fallito: toglie dal portachiavi la chiave precedente, se c'è. Restituisce "nessuna" (non
    c'era), "tolta", "rimasta" (c'è ancora, accertato) oppure "incerta" (non si è potuto verificare)."""
    # G66-01 (audit giro 66): si decide componente per componente, non sull'aggregato. Un componente che non si legge
    # non impedisce di togliere la chiave dagli altri, e una voce vuota nel primo non nasconde una chiave nel secondo.
    # G61-01 (audit giro 61): un errore di lettura, anche «nessun portachiavi», non prova che non ci sia una chiave.
    componenti = _componenti(kr)
    trovata = illeggibile = False
    for b in componenti:
        try:
            valore = b.get_password(APP_SLUG, servizio)
        except Exception:  # noqa: BLE001
            illeggibile = True
            continue
        if valore is not None:
            trovata = True
            try:
                b.delete_password(APP_SLUG, servizio)
            except Exception:  # noqa: BLE001
                pass   # la rilettura dirà se è rimasta
    if not trovata and not illeggibile:
        return "nessuna"
    rimasta = False
    for b in componenti:
        try:
            if b.get_password(APP_SLUG, servizio) is not None:
                rimasta = True
        except Exception:  # noqa: BLE001
            illeggibile = True
    if rimasta:
        return "rimasta"
    return "incerta" if illeggibile else "tolta"


def stato_chiave(servizio: str) -> dict:
    """G61-02 (audit giro 61): stato pubblico della chiave, mai il valore. Tiene distinti tre casi del portachiavi:
    «presente», «assente» (letto e vuoto) e «non_verificabile» (portachiavi non raggiungibile, non sicuro o lettura
    non riuscita). «presente» del risultato dice se una chiave è utilizzabile adesso; «solo_sessione» se quella in uso
    è nella memoria della sessione."""
    if not _controlla(servizio):
        return {"presente": False, "solo_sessione": False, "stato_portachiavi": "non_richiesto"}
    with _BLOCCO_CHIAVI:
        sessione = servizio in _SESSIONE
        stato = "non_verificabile"
        utilizzabile = False
        kr = _kr()
        if kr is not None:
            try:
                valore = kr.get_password(APP_SLUG, servizio)   # la chiave che il programma userebbe
                # G69-01 (audit giro 69): «utilizzabile» con lo stesso controllo dei servizi (chiave_ammessa): una voce
                # con spazi o caratteri non ammessi sarebbe rifiutata al primo invio
                utilizzabile = bool(valore) and chiave_ammessa(valore)
            except Exception:  # noqa: BLE001
                utilizzabile = False
            # G68-01 (audit giro 68): «salvata» si decide per componente, come le modifiche (D-103): una voce vuota
            # nel primo componente non deve far dichiarare assente una chiave salvata in un altro
            salvata = illeggibile = False
            for b in _componenti(kr):
                try:
                    if b.get_password(APP_SLUG, servizio) is not None:
                        salvata = True
                except Exception:  # noqa: BLE001
                    illeggibile = True
            stato = "presente" if salvata else "non_verificabile" if illeggibile else "assente"
        return {"presente": sessione or utilizzabile, "solo_sessione": sessione, "stato_portachiavi": stato,
                "salvata_utilizzabile": utilizzabile}


def leggi_chiave(servizio: str) -> str | None:
    if not _controlla(servizio):
        return None
    with _BLOCCO_CHIAVI:
        if servizio in _SESSIONE:
            return _SESSIONE[servizio]
        kr = _kr()
        if kr is not None:
            try:
                return kr.get_password(APP_SLUG, servizio) or None
            except Exception:
                return None
        return None


def _senza_portachiavi(e: Exception) -> bool:
    try:
        from keyring.errors import NoKeyringError
        return isinstance(e, NoKeyringError)
    except Exception:
        return False


def elimina_chiave(servizio: str) -> str:
    """G2-10 (audit giro 2): l'eliminazione si dichiara riuscita solo se la chiave non è più leggibile.
    Restituisce un avviso (vuoto se l'eliminazione è verificata)."""
    if not _controlla(servizio):
        return ""
    with _BLOCCO_CHIAVI:
        return _elimina(servizio)


def _elimina(servizio: str) -> str:
    # G62-01 (audit giro 62): la chiave della sessione si toglie solo quando l'esito è riuscito o con l'avviso del
    # portachiavi non raggiungibile; se la cancellazione dal portachiavi fallisce resta in uso, altrimenti la chiave
    # salvata in precedenza diventerebbe subito quella usata, mentre l'operazione risulta fallita
    kr = _kr()
    if kr is None:
        _SESSIONE.pop(servizio, None)
        # G60-01 (audit giro 60): la chiave della sessione è tolta, ma il portachiavi non è raggiungibile: non si
        # dichiara verificata l'eliminazione di una chiave che vi fosse stata salvata in precedenza
        return AVVISO_PRECEDENTE_NON_VERIFICABILE
    try:
        _cancella_dove_presente(kr, servizio)
        # G67-01 (audit giro 67): la verifica è per componente e considera anche una voce vuota: la lettura
        # dell'aggregato restituisce la prima voce trovata (anche "") e nasconderebbe una chiave in un altro componente
        ancora = any(b.get_password(APP_SLUG, servizio) is not None for b in _componenti(kr))
    except Exception as e:  # noqa: BLE001
        if _senza_portachiavi(e):
            _SESSIONE.pop(servizio, None)
            return AVVISO_PRECEDENTE_NON_VERIFICABILE  # G60-01: stessa forma
        raise ErroreDominio("Non riesco a confermare l'eliminazione della chiave dal portachiavi del sistema "
                            f"({type(e).__name__}). La chiave potrebbe essere ancora salvata: riprova o "
                            "rimuovila da Gestione credenziali (Windows) o Accesso Portachiavi (Mac)."
                            + _nota_sessione(servizio), 503)
    if ancora:
        raise ErroreDominio("La chiave risulta ancora nel portachiavi del sistema dopo l'eliminazione: rimuovila da "
                            "Gestione credenziali (Windows) o Accesso Portachiavi (Mac)." + _nota_sessione(servizio),
                            503)
    _SESSIONE.pop(servizio, None)
    return ""


def _nota_sessione(servizio: str) -> str:
    return (" La chiave di questa sessione resta in uso finché l'eliminazione non riesce."
            if servizio in _SESSIONE else "")
