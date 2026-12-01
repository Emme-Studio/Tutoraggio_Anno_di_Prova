# Audit giro 22 — sintesi della risposta di ChatGPT

Giro di verifica dopo D-054. Conversazione: https://chatgpt.com/c/6b0ea57f-ab58-83ed-9c56-8a523e78723c (sforzo Alto).
Commit esaminato: `85da033` (codice di `fb3c64a`, rev27). Risposta: 41 676 caratteri, letta per intero (§0–12 e test
T1–T8). Il revisore allega un registro dei 154 file che non ho scaricato.

## Controlli d'arbitrato preliminari

- **E2:** 154/154 file, SHA-256 dell'archivio `2ac16d83…` esatto, 1 812 244 byte, CRC superato; dieci punti di
  controllo della tabella di ancoraggio citati con le impronte.
- **E1:** non applicabile (1 Critico, 1 Alto, 2 Medi).
- **E10:** tutti e quattro riprodotti dall'autore con test rossi (`ROSSO_SU_9129961.txt`; 9129961 differisce da
  85da033 solo per il pacchetto e STATO.md). G22-04 è un difetto di sorveglianza: il test che lo ripara è verde sul
  codice attuale e la sua discriminazione è la prova G22-04 (riferimento «art. 12» → «art. 99»).
- Limiti dichiarati dal revisore: suite completa non eseguita (Flask non installabile, niente DNS); 120 test di sei
  moduli eseguiti; esame semantico non uniforme sui file storici e di test (lo dichiara lui stesso).
- Sul metodo: il revisore non raccomanda di riaprire D-054, ma di completarne l'applicazione a tutti i canali.

## Verdetto

7,0/10, **non idoneo**. 1 Critico, 1 Alto, 2 Medi; nella calibrazione finale il revisore esclude G22-04 dai difetti
ostativi (resta come rafforzamento dei test). Indicazione strutturale: validazioni corrette localmente ma non
coerenti lungo la catena (estensione sanificata contro estensione originale; D-054 in un canale solo; testo del
servizio non filtrato in un messaggio).

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G22-01 | Critica | «verbale.téxt»: il caricamento usa l'estensione sanificata (.txt) e accetta una riga di testo; il controllo d'integrità usa quella originale (.téxt) e ammette 0 pagine: archivio non valido, backup non ripristinabile | Riprodotto; stessa forma per altri caratteri nell'estensione e per `carica_documento` chiamata con un nome originale di altra estensione |
| G22-02 | Alta | `crea_compito`/`modifica_compito` (e la rotta HTTP) accettano natura «documento» con fonte «inserito a mano» | Riprodotto; stessa forma per «norma» e «stimata» fuori dal modello e per lo spostamento di una natura storica a un'altra data o fonte |
| G22-03 | Media | `promptFeedback.blockReason` di Gemini entra tale e quale nel messaggio d'errore: con una risposta anomala vi compare la chiave | Riprodotto con risposta simulata |
| G22-04 | Media (non ostativo) | `test_fonti` controlla solo la forma «DM 226/2022 art. N»: «art. 99» passa | Riprodotto per perturbazione |
