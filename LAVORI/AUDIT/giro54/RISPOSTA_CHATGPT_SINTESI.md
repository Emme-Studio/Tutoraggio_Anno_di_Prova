# Audit giro 54 — sintesi della risposta di ChatGPT

- **Conversazione:** https://chatgpt.com/c/6b1109a2-5ed0-83eb-85e9-7add84c39f8c
- **Commit esaminato:** `20d9a10`, cioè il codice di `a530f25` più le evidenze CI. Contratto v27.
- **Risposta:** letta per intero (§0–12, T1–T8 e bilancio). Il testo integrale **non è salvato in questa cartella**:
  l'estrazione della pagina non si è salvata su file (limite dello strumento), e resta nella conversazione indicata.
- **Allegato del revisore non aperto:** l'inventario dei 278 file in formato TSV.

## Controlli d'arbitrato preliminari

- **E2: superato.** 278 file su 278, impronte, ordine e righe coincidenti, SHA-256 esatto (`93d9f880…5cd83`).
- **E1: applicabile in parte.** Nessun Critico né Alto, ma i tre rilievi sono riprodotti dal revisore con
  sostituzioni controllate delle dipendenze, quindi l'esame c'è stato.
- **E10: i tre rilievi sono riprodotti dall'autore** con test rossi sul commit congelato (`ROSSO_SU_20d9a10.txt`).

## Verdetto

- **Voto:** 9,3/10 (giro 53: 8,5). **Quinto giro consecutivo senza Critici e senza Alti.**
- **Giudizio:** idoneo al passaggio al collaudo operativo, dopo la chiusura dei tre rilievi; pubblicabilità
  definitiva non ancora attestabile.
- **Suite:** non installabile nel suo ambiente (niente rete per pip). Sottoinsiemi eseguiti: fino a 92 verdi.
- **Verifiche dal vivo dichiarate:** DM 226/2022 (copia USR Lazio, 13 pagine), con i 24 compiti confrontati uno per
  uno e nessun riferimento errato; documentazione di OpenAI, Anthropic, Gemini e Ollama; documentazione Python di
  `webbrowser`; RFC 3986 e 5545.
- **Rimediazioni del giro 53:** tutte presenti; nessuna riaperta.

Indicazione strutturale del revisore: il programma gestisce bene i casi di successo e molte eccezioni esplicite, ma
non sempre i valori di ritorno negativi, i fallimenti a metà dell'acquisizione delle risorse e le risposte ambigue dei
servizi. Non serve una ristrutturazione.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G54-01 | Media | `webbrowser.open` restituisce falso se non apre il browser: il programma lo ignora. Con un'istanza già aperta esce con 0 senza dire nulla | Riprodotto (falso, None, eccezione; nuova istanza senza messaggio) |
| G54-02 | Bassa (oggettivo) | Se la scrittura del file di blocco fallisce dopo l'avvio del server, server e blocco del processo non si chiudono esplicitamente | Riprodotto; nella stessa forma, il blocco non si rilasciava se la chiusura del server falliva |
| G54-03 | Bassa (oggettivo) | Un 404 di Ollama è sempre «modello non trovato», anche con un prefisso di percorso sbagliato | Riprodotto |

## Altro

- **Raccomandazione del revisore:** un giro 55 mirato ai tre rilievi, poi il collaudo operativo. Sconsiglia altri giri
  generalisti al posto dell'uso reale su Windows e macOS.
- **Perturbazione non intercettata, che il revisore non conta come rilievo:** `test_fonti` accetta anche «art. 99».
  C02 chiede solo un riferimento all'articolo, quindi da solo non prova A1. Verificato dall'autore: «art. 99»
  fa fallire `test_giro22.py::test_g22_04_riferimenti_normativi_del_modello` e
  `test_giro7.py::test_fonti_del_modello_fissate`, che confrontano ogni fonte con una tabella scritta a mano. Il
  revisore ha eseguito solo `test_fonti`. Le due tabelle restano dell'autore, non una verifica indipendente sul DM
  (limite già dichiarato).
- **Test di fallimento:**
  - T1: sì.
  - T2: sì, è G54-03.
  - T3, T5, T6, T7: no.
  - T4: non confermato, per le dipendenze mancanti.
  - T8: no. Dichiara non verificati dal vivo l'Allegato A, il DPR 62/2013 consolidato, i termini di Gemini, i backend
    del portachiavi e la storia git.
