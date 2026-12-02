# Audit giro 43 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0ff9f2-3824-83eb-8fb5-6f74f3fdc5dd (sforzo Alto). Commit esaminato:
`6d2b307` (codice di `c014e77`). Risposta: 36 513 caratteri. Letti per intero:

- §1–3, cioè verdetto, struttura, tabella e le tre schede dei rilievi.

Il resto non è stato riletto per questa sintesi.

## Controlli d'arbitrato preliminari

- **E2:** il revisore dichiara la verifica individuale meccanica dei 232 file.
- **E1:** il verdetto non ha rilievi Alti o Critici: secondo giro così, dopo il 40.
  - Il revisore dichiara i limiti del suo esame: suite completa non eseguita (92 test eseguiti, tutti verdi),
    revisione semantica non integrale, prove di discriminazione non rieseguite.
  - L'assenza di Alti vale quindi nel suo perimetro, non come attestazione.
- **E10:** i tre rilievi sono riprodotti dall'autore con test rossi (`ROSSO_SU_9c28250.txt`). Il commit `9c28250`
  registra soltanto il pacchetto e ha lo stesso codice di `c014e77`.

## Verdetto

8,7/10 (giro 42: 8,5), **non ancora deliberabile**. Nessun Critico, nessun Alto.

Indicazione strutturale del revisore: correzioni della manifestazione invece che dell'intera classe del difetto.

- La correzione G42-02 non si è propagata al contatore aggregato.
- La procedura del Mac è descritta in più file, e correggerne uno non ha corretto gli altri.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G43-01 | Media | `packaging/README_BUILD.md` raccomanda ancora «clic destro → Apri» e propone `xattr` da Terminale | Riscontrato nel file |
| G43-02 | Media | Il contatore arrotonda 0,001 ore a 0 (categoria e totale), quindi interfaccia ed Excel mostrano zero | Riprodotto (dominio, Excel, interfaccia) |
| G43-03 | Bassa, oggettivo | `_intero` con un testo di 5000 cifre solleva `ValueError` invece di un rifiuto di dominio: risposta 500 invece di 400 | Riprodotto, anche via HTTP |

## Arbitrato

I tre rilievi sono accolti.

- **G43-01:** al giro 42 la mia ricerca delle istruzioni del Mac aveva cercato «tasto destro», non «clic destro» né
  «Ctrl+clic».
- **G43-02:** è la stessa classe di G42-02, che avevo corretto solo nella formattazione.
