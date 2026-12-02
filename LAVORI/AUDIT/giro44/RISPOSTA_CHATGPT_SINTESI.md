# Audit giro 44 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b100950-9870-83ed-811d-ab985d05e0b4 (sforzo Alto). Commit esaminato:
`b5b7192` (codice di `875626f`), contratto v27. Risposta: 39 234 caratteri. Letti per intero:

- §1–3, cioè verdetto, struttura, tabella e le tre schede dei rilievi.

Il resto non è stato riletto per questa sintesi.

## Controlli d'arbitrato preliminari

- **E1:** nessun Critico e nessun Alto, terzo giro così (dopo il 40 e il 43). Il revisore dichiara i limiti del suo
  esame: dipendenze mancanti nel suo ambiente, perimetro dei controlli eseguiti.
- **E10:** i tre rilievi sono riprodotti dall'autore con test rossi (`ROSSO_SU_d4d28a0.txt`). Il commit `d4d28a0`
  registra soltanto il pacchetto e ha lo stesso codice di `875626f`.
  - G44-03 è riprodotto anche nella sostanza: un `.pyc` valido per data e dimensione viene eseguito al posto del
    sorgente perturbato.

## Verdetto

9,3/10 (giro 43: 8,7). **Idoneità condizionata** alla chiusura, o al rinvio motivato, dei tre rilievi oggettivi e al
completamento delle verifiche mancanti.

Indicazioni strutturali del revisore:

- dato quantitativo e sua rappresentazione confusi: il valore arrotondato per mostrarlo veniva usato anche come
  numero;
- l'opzione `-B` di Python non impedisce di leggere un bytecode già presente.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G44-01 | Media | Il foglio Ore dell'Excel non è additivo: 4 × 0,019 ore danno celle 0,02 + 0,01 + 0,01 + 0,01 = 0,05 e totale 0,07, contro 0,076 registrate | Riprodotto |
| G44-02 | Bassa, oggettivo | Ore mancanti calcolate sul valore arrotondato (11,99 → «meno di 0,01», 11,989 → «0,02»). Un'attività di 11,999 ore compare come «12» accanto a «soglia non raggiunta» | Riprodotto (dominio e interfaccia) |
| G44-03 | Media | Il runner delle prove di discriminazione può eseguire un `.pyc` preesistente invece del sorgente perturbato, e dare un falso «non discrimina» | Riprodotto con un progetto di prova |

Precisazione del revisore su G44-03: il difetto produce falsi «non discrimina». Non dimostra che le 470
discriminazioni positive siano false.

## Arbitrato

I tre rilievi sono accolti.

- **G44-01 e G44-02:** sono la stessa classe dei giri 42–43. Correggo la causa, cioè separo il valore effettivo da
  quello mostrato, e non un'altra manifestazione.
- **G44-03:** il commento nel runner sosteneva che `-B` bastasse, e non era vero.
