# Audit giro 32 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0f5457-7820-83ed-8c98-a44093cdd5fe (sforzo Alto). Commit esaminato:
`4521eff` (codice di `3524a2a`). Risposta: 47 404 caratteri. Letti per intero §0–3 (con le due schede dei rilievi)
e l'inizio del §4, circa 13 000 caratteri. Il resto non è stato riletto per questa sintesi.

## Controlli d'arbitrato preliminari

- **E2:** superato. Il revisore ha confrontato tutti i 196 file e trovato esatta l'impronta.
- **E1:** non applicabile (2 Alti).
- **E10:** entrambi i rilievi sono riprodotti dall'autore con test rossi nel browser (`ROSSO_SU_7cf45a2.txt`). Il
  commit `7cf45a2` registra soltanto il pacchetto e ha lo stesso codice di `3524a2a`.
- **Suite:** il revisore non ha potuto eseguirla completa. Dichiara 91 test passati, poi «891» in una frase
  successiva; il numero non è coerente nella sua stessa risposta. Non ha conseguenze sui rilievi.

## Verdetto

8/10 (giro 31: 8), **non idoneo**. Nessun Critico, nessun Medio o Basso.

Indicazione strutturale:

1. il blocco era legato al singolo elemento della pagina e non all'operazione logica, quindi un ridisegno creava un
   controllo di nuovo attivo;
2. la serializzazione lato server non garantisce l'ordine delle intenzioni dell'utente.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G32-01 | Alta | Il filtro «Solo i miei» ridisegna lo scadenzario durante il salvataggio dello stato di un compito; il nuovo selettore è attivo e un secondo cambio parte prima che il primo sia salvato | Riprodotto nel browser |
| G32-02 | Alta | «Salva la scelta» (servizio dell'assistente) non è bloccato: due salvataggi possono arrivare in ordine inverso | Riprodotto nel browser |

## Arbitrato

Entrambi i rilievi sono accolti. Sono la stessa famiglia dei giri 28–31.

Questa volta il rimedio è strutturale: le operazioni hanno una chiave logica e i controlli sono legati alla chiave,
non al singolo elemento. Ogni giro trovava un nuovo punto in cui il blocco per elemento era aggirabile, e un rimedio
per elemento avrebbe lasciato aperti i punti successivi.
