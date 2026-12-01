"""Regressioni dell'audit giro 30 (parte del modello; G30-01 e G30-02 sono in tests/test_ui.py).

- G30-03: la regola e la fonte di ciascuna categoria di ore formative, mostrate all'utente, sono sorvegliate testo per
  testo, non solo nel numero di ore e nella forma «art. N».

Eseguito sul commit congelato del giro 30: il test passa anche lì (il contenuto era corretto); il rilievo riguardava
la sorveglianza. La prova di discriminazione G30-03 dimostra che ora una regola alterata non passa."""

from tutorprova import modello_nazionale as mn

# Matrice delle categorie: ore, regola mostrata all'utente, fonte (DM 226/2022), tipo di soglia (D-020).
ATTESE = {
    "incontri": {"ore": 6, "regola": "di norma non superano 6 ore complessive", "fonte": "DM 226/2022 art. 7 c. 2",
                 "tipo_soglia": "massimo"},
    "laboratori": {"ore": 12, "regola": "12 ore complessive, di norma 4 incontri da 3 ore",
                   "fonte": "DM 226/2022 art. 8 c. 2-3"},
    "peer_to_peer": {"ore": 12, "regola": "almeno 12 ore", "fonte": "DM 226/2022 art. 9 c. 2"},
    "online": {"ore": 20, "regola": "20 ore", "fonte": "DM 226/2022 art. 10 c. 2"},
}


def test_g30_03_regole_e_fonti_delle_ore_formative():
    assert mn.ORE_NAZIONALI == ATTESE
