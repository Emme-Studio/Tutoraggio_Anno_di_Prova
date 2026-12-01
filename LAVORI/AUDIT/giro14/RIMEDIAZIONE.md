# Rimediazione del giro 14 di audit

Base congelata: commit `8cb6999` (codice di `81d0b6b`, rev19). Revisore: ChatGPT (sforzo Alto).
Rilievi ricevuti: 3 (Critici 1, Alti 2). Accettati: 3. Scartati: 0. Rimandati: 0.
Decisioni del committente: nessuna necessaria per la correzione (tecniche, D-046, che corregge in parte D-045 (a)).
Restano aperte, del committente: Gemini e firma degli eseguibili.

## Arbitrato

- **E2:** superato (122/122 nomi e impronte dichiarati dal revisore, SHA-256 dell'archivio coincidente).
- **E10:** ogni rilievo riprodotto con un test rosso sul codice di 81d0b6b (`ROSSO_SU_be3fa84.txt`: 25 falliti,
  18 passati fra protettivi e casi limite ammessi; più 5 falliti e 6 passati nell'aggiunta §4.2), G14-01 fino al
  compito approvato.
- **Indicazione del revisore accolta in parte (G14-01, NFC):** NFC puro perderebbe le legature dei PDF («ﬁ»,
  «ﬂ»), frequenti nei documenti scolastici. Adottata la sola parte tipografica della compatibilità Unicode, con
  esclusi apici, pedici, frazioni, cifre cerchiate e quadrate: il caso del revisore («²0» ≠ «20») è coperto da test
  e da prova di discriminazione (G14-01-compatibilita, G14-01-normalizzazione); la direzione opposta (legature ancora
  trovate) da G14-01-fine. Scelta registrata in D-046, contestabile.
- **Responsabilità:** G14-01 è un difetto residuo della correzione G13-01 dell'autore (aveva tolto le equivalenze
  dei trattini ma lasciato la verifica «per sottostringa»). G14-02 è la metà mancante di G13-02: la regola valeva
  per ciò che si legge, non per ciò che il programma scrive. G14-03 è la stessa forma sull'ordine.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su be3fa84) | Prove di discriminazione |
|---|---|---|---|---|---|
| G14-01 | Critica | Corretto | `_occorrenza_intera` (confini di parola, segno e numero) su ogni occorrenza; `_normalizza` con NFC più le sole equivalenze di compatibilità tipografiche (`_compatibile`) | `test_g14_01_citazione_come_unita_intera` (11), `…_approvazione_non_attribuisce_al_documento_una_data_falsa`; protettivo `…_unita_intere_e_tipografia_restano_trovate` (10) | G14-01-confini, -compatibilita, -prima, -dopo, -normalizzazione, -fine |
| G14-02 | Alta | Corretto | `prossima_revisione` (409 al massimo, prima di scrivere) in tutti i nove incrementi; `revisione_valida` con il massimo nel controllo d'integrità di giorni, attività, punti | `test_g14_02_incremento_rifiutato_al_massimo` (7 famiglie), `…_giorni_al_massimo` (2), `…_integrita_controlla_il_massimo` (3); protettivo `…_ultimo_incremento_ammesso` (7) | G14-02 e una per sito: -percorso, -norma, -stimata, -definizione, -stato, -attivita, -giorni-reimposta, -giorni-elimina, -punto, -integrita-giorni, -integrita-attivita, -integrita-punto |
| G14-03 | Alta | Corretto | `crea_compito`: ultimo ordine letto e validato in Python, 409 al massimo SQLite, `valida_ordine` sul nuovo | `test_g14_03_ordine_al_massimo`; protettivo `…_ultimo_ordine_ammesso` | G14-03 (controllo e validazione tolti insieme: si coprono), G14-03-codice |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **`data_nella_citazione`** guardava solo le cifre ASCII adiacenti: «2 dicembre 2026» risultava nel brano «1-2
   dicembre 2026», e così con «1.2», «2026-2027», «-12», un apice dopo l'anno. Ora usa la stessa normalizzazione e
   gli stessi confini della citazione (`_contiene_intera`). Test `test_g14_01_data_nella_citazione_come_unita_intera`
   (5, rossi su be3fa84) e protettivo `…_forme_ammesse` (6); prova G14-01-data.
2. **Altri confini della citazione** oltre ai casi del revisore: «1.2 dicembre», «12,5», «2026-2027», «-12»,
   apice dopo un numero, «½»: coperti dalla stessa regola e dai test.
3. **Incrementi non elencati dal revisore:** i due ricalcoli delle scadenze (norma e stimate) dopo una modifica del
   percorso, e la riattivazione dei giorni di un mese eliminato: stessa correzione.
4. **Controllo d'integrità** di giorni, attività e punti con il solo minimo: ora con la regola unica.

## Test esistenti modificati

Nessuno.

## Prove di discriminazione ritirate o riposizionate

- Riposizionate sulle righe nuove (stessa perturbazione «trattini tolti», stesso test): **G13-01**,
  **G13-01-approvazione**.
- Nessuna ritirata.

## Numeri

- Suite: 667 test verdi su Linux (613 + 54 in `tests/test_giro14.py`).
- Prove di discriminazione: 278 (256 + 22 nuove), esito in `LAVORI/DISCRIMINAZIONE.md`.

## Non eseguito

- Collaudo di livello C: a carico del committente.
