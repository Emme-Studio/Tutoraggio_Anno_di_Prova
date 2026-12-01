# Audit giro 30 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0f3711-17dc-83eb-bc5d-07f05b7a685a (sforzo Alto). Commit esaminato:
`7af17e1` (codice di `9eb2936`). Risposta: 45 892 caratteri. Letti per intero §0–3, le tre schede dei rilievi e il
§4 fino alle misure automatiche (circa 16 500 caratteri). Il resto non è stato riletto per questa sintesi.

## Controlli d'arbitrato preliminari

- **E2:** superato. Il revisore ha confrontato tutti i 188 file con la tabella di ancoraggio, compresa l'integrità
  CRC dell'archivio; l'impronta è esatta.
- **E1:** non applicabile (2 Alti, 1 Medio).
- **E10:**
  - G30-01 e G30-02 sono riprodotti dall'autore con test rossi nel browser (`ROSSO_SU_d2b4bce.txt`). Il commit
    `d2b4bce` registra soltanto il pacchetto e ha lo stesso codice di `9eb2936`.
  - G30-03 riguarda la sorveglianza dei test, non il codice. Il test nuovo passa anche sul codice congelato, che era
    corretto. La prova di discriminazione G30-03 dimostra che ora una regola alterata viene rilevata.
- Il revisore non ha potuto eseguire la suite completa: dichiara 91 test su un sottoinsieme.

## Verdetto

8,0/10 (giro 29: 8,5), **non idoneo**.

Indicazione strutturale: il blocco riguardava i singoli controlli, non l'operazione logica. Al passo 4 i comandi
incompatibili con «Avanti» restavano disponibili, cioè «Verifica» e «Salta». Inoltre le risposte concorrenti non
avevano un ordine nel ridisegno delle proposte.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G30-01 | Alta | Passo 4: durante il salvataggio di «Avanti» restano attivi «Salta» e «Verifica». Con «Salta» il programma dice che la condivisione resta spenta, poi il salvataggio precedente la attiva | Riprodotto nel browser |
| G30-02 | Alta | Una lettura delle proposte partita prima dell'approvazione e arrivata dopo ripresenta la proposta già approvata | Riprodotto nel browser |
| G30-03 | Media | La regola e la fonte delle categorie di ore non sono sorvegliate: una regola falsa con un articolo inventato supera i test | Riprodotto con una prova di discriminazione |

## Arbitrato

Tutti e tre i rilievi sono accolti.

- G30-01 è un limite della mia correzione del giro 29: avevo bloccato solo i campi consumati, non gli altri comandi
  del passo.
- G30-02 c'era già prima.
- G30-03 è una lacuna dei test sulle ore formative. I compiti avevano già un test che ne fissa le fonti (giri 7 e 22),
  le categorie di ore no.
