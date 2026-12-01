# Audit giro 31 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0f4864-e5b0-83ed-ac78-6d20429fcd9f (sforzo Alto). Commit esaminato:
`278a0f5` (codice di `331d029`). Risposta: 41 698 caratteri. Letti per intero i paragrafi §0–5.1, cioè le due schede
dei rilievi e i criteri C01–C35 (circa 15 500 caratteri). Il resto non è stato riletto per questa sintesi.

Una prima lettura, fatta a generazione ancora in corso, si era fermata a 7 024 caratteri. La sintesi è stata scritta
dopo la fine della generazione.

## Controlli d'arbitrato preliminari

- **E2:** superato. Il revisore ha confrontato tutti i 192 file e trovato esatta l'impronta dell'archivio.
- **E1:** non applicabile (2 Alti).
- **E10:** entrambi i rilievi sono riprodotti dall'autore con test rossi (`ROSSO_SU_e8038d2.txt`). Il commit `e8038d2`
  registra soltanto il pacchetto e ha lo stesso codice di `331d029`.
  - G31-01 è riprodotto in due punti: nell'interfaccia (eliminazione durante il salvataggio) e nel modulo delle
    chiavi (due thread, portachiavi finto).
  - G31-02 è riprodotto nel browser: una rilettura vecchia sovrascrive lo stato.
- Il revisore non ha potuto eseguire la suite completa: 94 test eseguiti su un sottoinsieme.

## Verdetto

8,0/10 (giro 30: 8), **non idoneo**. Nessun Critico, nessun Medio o Basso.

Indicazione strutturale: le protezioni dalla concorrenza sono corrette una per una, ma non sono applicate in modo
uniforme. Il revisore torna a raccomandare un'invariante trasversale («I13») e precisa che la decisione è del
committente.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G31-01 | Alta | Una chiave eliminata può ricomparire: «Elimina» resta attivo durante il salvataggio e il modulo delle chiavi non serializza le operazioni | Riprodotto nell'interfaccia e nel modulo |
| G31-02 | Alta | `ricarica()` tiene l'ultima risposta arrivata e non quella dell'ultima richiesta: lo stato può mostrare acceso un assistente spento | Riprodotto nel browser |

## Arbitrato

Entrambi i rilievi sono accolti.

- **G31-01** è la stessa forma di G30-01 (operazioni incompatibili non escluse a vicenda) in un punto che nel giro 30
  non avevo controllato: lì avevo cercato solo le scritture sullo stesso dato nelle viste della condivisione e del
  passo 4.
- **G31-02** è la forma di G30-02 (letture non ordinate) nella funzione centrale. Al giro 30 l'avevo esclusa perché
  le viste usano la generazione, ma `ricarica()` non ridisegna una vista: assegna lo stato globale.
