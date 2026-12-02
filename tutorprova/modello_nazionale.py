"""Modello nazionale del percorso: solo regole del DM 226/2022 (D-015).

Nessuna data annuale e nessun dato di scuola: quelli vengono dai documenti caricati.
Fonte del testo normativo: DM 226 del 16/08/2022 (copia pubblicata dall'USR Lazio).
Livello della fonte (§3.7): decreto ministeriale, cogente.
"""

from __future__ import annotations

FONTE_DM = "DM 226/2022"

# Ore formative per categoria (art. 6-10). "regola" descrive come va letto il valore.
ORE_NAZIONALI = {
    "incontri": {"ore": 6, "regola": "di norma non superano 6 ore complessive", "fonte": f"{FONTE_DM} art. 7 c. 2",
                 "tipo_soglia": "massimo"},
    "laboratori": {"ore": 12, "regola": "12 ore complessive, di norma 4 incontri da 3 ore", "fonte": f"{FONTE_DM} art. 8 c. 2-3"},
    "peer_to_peer": {"ore": 12, "regola": "almeno 12 ore", "fonte": f"{FONTE_DM} art. 9 c. 2"},
    "online": {"ore": 20, "regola": "20 ore", "fonte": f"{FONTE_DM} art. 10 c. 2"},
}
ORE_TOTALI = 50  # art. 1 c. 5: "almeno 50 ore"

GIORNI_SERVIZIO = 180   # art. 3 c. 1
GIORNI_DIDATTICI = 120  # art. 3 c. 1

TUTOR_MAX_NEOASSUNTI = 3  # art. 12 c. 1

FASI = {
    "avvio": "Avvio",
    "bilancio_patto": "Bilancio e patto",
    "peer_to_peer": "Peer to peer",
    "formazione": "Formazione",
    "consegne_finali": "Consegne finali",
    "valutazione": "Valutazione",
}

# Documenti della scuola richiesti al primo avvio. "chi" = ruolo che di norma li riceve dalla scuola.
TIPI_DOCUMENTO = {
    "decreto_nomina": {"nome": "Decreto di nomina del tutor e del percorso", "obbligatorio": True,
                       "perche": "contiene le scadenze e le modalità di consegna stabilite dalla scuola"},
    "ptof": {"nome": "PTOF dell'istituto", "obbligatorio": True,
             "perche": "il dirigente lo mette a disposizione del neoassunto (DM 226/2022 art. 4 c. 3)"},
    "regolamento_istituto": {"nome": "Regolamento d'istituto (e disciplinare)", "obbligatorio": True,
                             "perche": "regole della scuola da conoscere"},
    "codice_comportamento": {"nome": "Codice di comportamento dei dipendenti pubblici (DPR 62/2013)", "obbligatorio": True,
                             "perche": "doveri del pubblico dipendente (DM 226/2022 art. 4 c. 1 lett. d)"},
    "modulo_bilancio": {"nome": "Modulo del bilancio delle competenze", "obbligatorio": True,
                        "perche": "bilancio iniziale e finale (DM 226/2022 art. 5)"},
    "modulo_patto": {"nome": "Modulo del patto per lo sviluppo professionale", "obbligatorio": True,
                     "perche": "patto (DM 226/2022 art. 5 c. 3); scegliere quello del proprio tipo di posto"},
    "registro_peer": {"nome": "Registro delle attività peer to peer", "obbligatorio": True,
                      "perche": "documenta le ore di osservazione (DM 226/2022 art. 9)"},
    "griglia_osservazione": {"nome": "Griglia di osservazione (Allegato A)", "obbligatorio": True,
                             "perche": "indicatori dell'Allegato A al DM 226/2022"},
    "relazione_finale_tutor": {"nome": "Modulo di relazione/istruttoria del tutor", "obbligatorio": False,
                               "perche": "istruttoria discussa nel test finale (DM 226/2022 art. 13 c. 3)"},
    "circolare_altro": {"nome": "Altre circolari o slide della scuola", "obbligatorio": False,
                        "perche": "indicazioni aggiuntive della dirigenza"},
    "programmazione_annuale": {"nome": "Programmazione annuale del neoassunto", "obbligatorio": False,
                               "perche": "da condividere con il tutor (DM 226/2022 art. 4 c. 3)"},
    "curriculum": {"nome": "Curriculum professionale", "obbligatorio": False,
                   "perche": "parte del portfolio (DM 226/2022 art. 11)"},
}


# R18 (audit giro 1): alcuni compiti sono modi pratici di attuare il decreto, non adempimenti che il decreto
# prescrive testualmente. La loro fonte lo dichiara ("Organizzazione suggerita dal programma, collegata a ...").
def _c(codice, fase, titolo, proprietario, fonte, descrizione="", documento_tipo=None, ore=None, scadenza_regola=None):
    return {
        "codice_modello": codice, "fase": fase, "titolo": titolo, "proprietario": proprietario,
        "fonte": fonte, "descrizione": descrizione, "documento_tipo": documento_tipo, "ore": ore,
        "scadenza_regola": scadenza_regola,
    }


COMPITI = [
    _c("N01", "avvio", "Designazione del tutor da parte del dirigente", "scuola", f"{FONTE_DM} art. 12 c. 1",
       "Il dirigente designa il tutor, sentito il collegio dei docenti, all'inizio dell'anno scolastico."),
    _c("N02", "avvio", "Primo incontro di accoglienza tra tutor e neoassunto", "entrambi", f"Organizzazione suggerita dal programma, collegata a {FONTE_DM} art. 12 c. 4",
       "Accoglienza, ascolto e consulenza; calendario delle attività."),
    _c("N03", "avvio", "Messa a disposizione di PTOF, RAV e documentazione didattica", "scuola", f"{FONTE_DM} art. 4 c. 3",
       "Il dirigente mette a disposizione i documenti della scuola."),
    _c("N04", "avvio", "Leggere PTOF, RAV e regolamenti d'istituto", "neoassunto", f"Organizzazione suggerita dal programma, collegata a {FONTE_DM} art. 4 c. 3",
       documento_tipo="ptof"),
    _c("N05", "avvio", "Leggere il Codice di comportamento dei dipendenti pubblici", "neoassunto",
       f"Organizzazione suggerita dal programma, collegata a {FONTE_DM} art. 4 c. 1 lett. d", documento_tipo="codice_comportamento"),
    _c("N06", "bilancio_patto", "Bilancio iniziale delle competenze", "neoassunto", f"{FONTE_DM} art. 5 c. 1-2",
       "Autovalutazione strutturata, con la collaborazione del tutor, entro il secondo mese dalla presa di servizio.",
       documento_tipo="modulo_bilancio", scadenza_regola="secondo_mese"),
    _c("N07", "bilancio_patto", "Collaborare al bilancio iniziale del neoassunto", "tutor", f"{FONTE_DM} art. 5 c. 1-2",
       documento_tipo="modulo_bilancio", scadenza_regola="secondo_mese"),
    _c("N08", "bilancio_patto", "Programmazione annuale condivisa con il tutor", "neoassunto", f"{FONTE_DM} art. 4 c. 3",
       "Esiti di apprendimento, metodologie, strumenti e criteri di valutazione.", documento_tipo="programmazione_annuale"),
    _c("N09", "bilancio_patto", "Stipulare il patto per lo sviluppo professionale con il dirigente", "neoassunto",
       f"{FONTE_DM} art. 5 c. 3", "Obiettivi di sviluppo delle competenze, sentito il tutor.", documento_tipo="modulo_patto"),
    _c("N10", "bilancio_patto", "Essere sentito sul patto per lo sviluppo professionale", "tutor", f"{FONTE_DM} art. 5 c. 3",
       documento_tipo="modulo_patto"),
    _c("N11", "peer_to_peer", "Progettazione condivisa delle osservazioni in classe", "entrambi", f"{FONTE_DM} art. 9 c. 1-2",
       documento_tipo="registro_peer"),
    _c("N12", "peer_to_peer", "Osservazione reciproca in classe (almeno 12 ore)", "entrambi", f"{FONTE_DM} art. 9 c. 2",
       "Le ore si registrano nella sezione Ore (categoria peer to peer).", documento_tipo="griglia_osservazione", ore=12),
    _c("N13", "peer_to_peer", "Relazione del neoassunto sulle attività peer to peer", "neoassunto", f"{FONTE_DM} art. 9 c. 1-2"),
    _c("N14", "peer_to_peer", "Visita del dirigente alla classe (almeno una volta)", "scuola", f"{FONTE_DM} art. 15 c. 5"),
    _c("N15", "formazione", "Incontri propedeutici e di restituzione finale (di norma non oltre 6 ore complessive)", "neoassunto",
       f"{FONTE_DM} art. 7", "Date comunicate dall'ambito territoriale.", ore=6),
    _c("N16", "formazione", "Laboratori formativi (12 ore)", "neoassunto", f"{FONTE_DM} art. 8 c. 2-3", ore=12),
    _c("N17", "formazione", "Formazione online INDIRE (20 ore)", "neoassunto", f"{FONTE_DM} art. 10 c. 2", ore=20),
    _c("N18", "formazione", "Portfolio professionale digitale", "neoassunto", f"{FONTE_DM} art. 11 c. 1",
       "Curriculum, bilancio iniziale, documentazione delle attività, bilancio conclusivo, piano di sviluppo."),
    _c("N19", "formazione", "Bilancio finale delle competenze", "neoassunto", f"{FONTE_DM} art. 5 c. 4",
       "Con la supervisione del tutor.", documento_tipo="modulo_bilancio"),
    _c("N20", "consegne_finali", "Istruttoria del tutor", "tutor", f"{FONTE_DM} art. 13 c. 3",
       "È discussa nel test finale insieme alla relazione del dirigente.", documento_tipo="relazione_finale_tutor"),
    _c("N21", "consegne_finali", "Consegna del portfolio al dirigente", "neoassunto", f"{FONTE_DM} art. 13 c. 2",
       "Il dirigente lo trasmette al Comitato almeno cinque giorni prima del colloquio."),
    _c("N22", "valutazione", "Verificare le soglie di giorni di servizio e di attività didattica (180 e 120, ridotte se l'orario è ridotto)", "neoassunto",
       f"Organizzazione suggerita dal programma, collegata a {FONTE_DM} art. 3", "Si registrano nella sezione Giorni."),
    # G3-14 (audit giro 3): colloquio (art. 13 c. 2) e test finale (c. 3, contestuale) detti entrambi
    _c("N23", "valutazione", "Colloquio e test finale davanti al Comitato di valutazione", "neoassunto",
       f"{FONTE_DM} art. 13 c. 1-3", "Colloquio (art. 13 c. 2) e, contestualmente, test finale (art. 13 c. 3), tra il "
       "termine delle attività didattiche, compresi gli esami di qualifica e di Stato, e la conclusione dell'anno "
       "scolastico (art. 13 c. 1)."),  # G28-04 (audit giro 28): gli esami rientrano nel termine delle attività
    _c("N24", "valutazione", "Provvedimento del dirigente sull'esito del percorso", "scuola", f"{FONTE_DM} art. 14 c. 6",
       "Adottato e comunicato entro il 31 agosto.", scadenza_regola="31_agosto"),
]
