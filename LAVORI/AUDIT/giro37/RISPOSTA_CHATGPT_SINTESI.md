# Audit giro 37 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0f9af6-ea24-83eb-9329-2e3d1525fd48 (sforzo Alto). Commit esaminato:
`a0260cd` (codice di `d66dbd1`). Risposta: 42 676 caratteri. Letti per intero:

- §1–3, cioè verdetto, indicazione strutturale e tabella;
- le tre schede dei rilievi;
- §4–6, cioè registro per gruppi e criteri C, I, A, F.

Il resto (§7 e seguenti: fonti dal vivo, codice proposto al §11) non è stato riletto per questa sintesi.

## Controlli d'arbitrato preliminari

- **E2:** superato. Il revisore dichiara 211 file, nell'ordine della tabella di ancoraggio (`app.js` = 139,
  `tests/test_ui.py` = 181).
- **E1:** non applicabile (2 Alti, 1 Medio).
- **E10:** i tre rilievi sono riprodotti dall'autore con test rossi nel browser (`ROSSO_SU_d982e61.txt`). Il commit
  `d982e61` registra soltanto il pacchetto e ha lo stesso codice di `d66dbd1`.

## Verdetto

8,5/10 (giro 36: 8,5), **non idoneo**.

Indicazione strutturale del revisore: applicare in modo uniforme la disciplina delle chiavi già prevista dalle
decisioni D-064–D-070, invece di blocchi locali sovrapposti senza mutua esclusione. Il revisore non introduce
l'invariante I13, perché la sua approvazione spetta al committente.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G37-01 | Alta | Richiesta diretta: dopo un cambio di sezione e ritorno, una seconda richiesta parte mentre la prima è in corso | Riprodotto nel browser |
| G37-02 | Alta | Ponte: preparazione e importazione possono essere in corso insieme; alla fine il selettore del subagente resta disabilitato senza spiegazione (F3) | Riprodotto in entrambi gli ordini |
| G37-03 | Media | Proposta creata durante una richiesta non visibile nella vista ridisegnata («1 proposte create» e «Nessuna proposta in attesa» insieme) | Riprodotto nel browser |

Criteri: A6 non conforme (associato ai tre rilievi, non contato come quarto); F3 non conforme (G37-02). Nessuna
violazione riprodotta delle invarianti I1–I12.

## Arbitrato

I tre rilievi sono accolti. Sono la stessa forma di difetti già corretti con le chiavi (G32-01, G33, G34-01): al giro
36 avevo usato per l'assistente blocchi locali, senza chiave. Nella rimediazione del giro 36 avevo scritto che la
richiesta diretta non aveva un test dedicato perché «il meccanismo è lo stesso di G36-02», e che l'importazione del
ponte non richiedeva modifiche. Entrambe le affermazioni erano infondate: il meccanismo non reggeva al ridisegno della
vista, e l'interazione tra importazione e preparazione non l'avevo esaminata.
