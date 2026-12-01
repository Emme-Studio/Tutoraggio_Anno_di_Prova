# Audit giro 24 — sintesi della risposta di ChatGPT

Giro di verifica. Primo invio (conversazione 6b0ec185-2820-83ed-88c0-b8f33af7af7a) bloccato dal filtro della
piattaforma, senza esito; secondo invio identico: https://chatgpt.com/c/6b0ec67c-a588-83ed-96a9-0a31fa3c4cda (sforzo
Alto). Commit esaminato: `9e2cdb5` (codice di `9760116`, rev29). Risposta: 47 832 caratteri; letti per intero §1–3
(verdetto, problemi strutturali, rilievi), §11–12 e T1–T8; dei §4–10 l'inizio del §4 (esame per gruppi). Il revisore
allega una prova JavaScript e un inventario che non ho scaricato.

## Controlli d'arbitrato preliminari

- **E2:** 162/162 file, SHA-256 dell'archivio `7d6b3fad…` esatto, 1 841 179 byte, CRC superato; dieci ancoraggi citati.
- **E1:** non applicabile (1 Critico, 2 Alti, 1 Medio, 1 Basso).
- **E10:** tutti e cinque riprodotti dall'autore **nel browser** con test rossi (`ROSSO_SU_6e29949.txt`; 6e29949
  differisce da 9e2cdb5 solo per STATO.md). Il revisore aveva riprodotto G24-01 in Node con DOM e HTTP simulati e
  G24-03 sul dominio; G24-02 e G24-04 li dichiarava verificati staticamente.
- Suite: il revisore ha eseguito 879 test raccoglibili senza Flask (fallimenti dichiarati come dovuti alle dipendenze
  mancanti, non a difetti) e `test_giro23.py` + `test_modello.py` (19 verdi).

## Verdetto

7,0/10, **non idoneo**. Indicazione strutturale: stato asincrono non legato al contesto che ha avviato l'operazione;
passi del primo avvio decisi dalla storia della pagina invece che dalle proprietà salvate del percorso.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G24-01 | Critica | Risposte tardive: i compiti del percorso A finiscono nella vista (e nei filtri) del percorso B; una vista vecchia sostituisce quella aperta dal menu | Riprodotto nel browser (percorso e vista) |
| G24-02 | Alta | Primo avvio: «Salta: la condivisione resta spenta» non toglie una cartella già salvata | Riprodotto nel browser |
| G24-03 | Alta | Correggendo l'anno del percorso appena creato verso un anno con già tre neoassunti, la motivazione non si può dare (campo nascosto, dominio che la ignora) | Riprodotto nel browser e sul dominio |
| G24-04 | Media | Percorso ricevuto, pagina ricaricata al passo 5: «Indietro» porta ai passi che modificano dati non modificabili | Riprodotto nel browser |
| G24-05 | Bassa | Anno sotto il 1000: il mese generato dall'interfaccia («99-09») non è quello del dominio («0099-09») | Riprodotto nel browser |
