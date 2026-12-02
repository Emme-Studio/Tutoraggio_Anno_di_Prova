# Audit giro 38 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0faace-1658-83eb-8966-79ff1705828d (sforzo Alto). Commit esaminato:
`991a428` (codice di `06b2bb3`). Risposta: 47 249 caratteri. Letti per intero:

- §1–4, cioè verdetto, identità, struttura, tabella, schede dei rilievi, registro per gruppi;
- §8–11, cioè parti attive, conteggi, coerenza interna, piano di correzione.

§5–7 (criteri uno per uno, fonti dal vivo) e §12 non sono stati riletti per questa sintesi, salvo l'inizio di §5.

## Controlli d'arbitrato preliminari

- **E2:** superato. Il revisore dichiara 214 file, con corrispondenza di nomi e impronte su tutti i 214, e lo SHA-256
  esatto di `codice.zip`.
- **E1:** non applicabile (1 Alto, 1 Medio).
- **E10:** i due rilievi sono riprodotti dall'autore con test rossi nel browser (`ROSSO_SU_efa51da.txt`). Il commit
  `efa51da` registra soltanto il pacchetto e ha lo stesso codice di `06b2bb3`.

## Verdetto

8,0/10 (giro 37: 8,5), **non idoneo**.

Indicazione strutturale del revisore:

- bloccare un controllo non equivale a bloccare l'operazione: il conteggio del giro 37 copre i blocchi gestiti da
  `blocca`/`sblocca`, ma non le scritture dirette di `disabled` né i controlli sostituiti durante l'operazione;
- i risultati transitori (il messaggio del ponte) vanno trattati diversamente da quelli salvati nell'archivio, che una
  rilettura ritrova.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G38-01 | Media | Il messaggio del ponte sparisce senza avviso se la vista viene ridisegnata durante la preparazione | Riprodotto nel browser |
| G38-02 | Alta | Durante la conclusione del primo avvio, il salvataggio di una voce che finisce ridisegna la checklist e riattiva «Concludi»: parte una seconda conclusione | Riprodotto nel browser |

Altri punti, non contati come rilievi dal revisore:

- §8.3: `test_fonti` controlla la forma del riferimento al DM, non l'esistenza dell'articolo (una perturbazione a
  «art. 999» resta verde). Il revisore non lo classifica come difetto: C02 chiede la presenza della fonte.
- §8.4–8.5: i test del giro 37 provano proprietà più ristrette dei difetti G38.
- §10.1: la mia rimediazione del giro 37 diceva che il conteggio dei blocchi «chiude il caso per costruzione» per
  «Concludi». È smentita da G38-02.
- §11: propone di impedire la conclusione mentre una voce si sta salvando, e un ciclo di vita esplicito del messaggio
  conservato.

## Arbitrato

I due rilievi sono accolti.

- **G38-02:** l'affermazione del giro 37 era infondata. Avevo dedotto una proprietà dell'interfaccia (Concludi resta
  bloccato) da una proprietà del meccanismo (i blocchi si contano), senza verificarne le precondizioni. Non c'era un
  test all'interfaccia, e il motivo che avevo scritto per non farlo («il ridisegno della voce sostituisce l'elemento»)
  era proprio la seconda causa del difetto.
- **G38-01:** è un caso che il giro 37 non aveva considerato. La rilettura della vista ritrova i dati salvati, non i
  risultati che esistono solo nella pagina.
