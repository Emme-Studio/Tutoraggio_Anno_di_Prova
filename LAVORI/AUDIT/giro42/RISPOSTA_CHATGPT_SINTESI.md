# Audit giro 42 — sintesi della risposta di ChatGPT

Conversazione: https://chatgpt.com/c/6b0fea37-8318-83ed-ba88-c5003c44eb56 (sforzo Alto). Commit esaminato:
`e13e3b5` (codice di `eaf5884`). Risposta: 45 795 caratteri. Letti per intero:

- §1–3, cioè verdetto, identità e struttura;
- la tabella e le cinque schede dei rilievi;
- l'inizio di §5.

§4 e §6–12 non sono stati riletti per questa sintesi.

## Controlli d'arbitrato preliminari

- **E2:** superato. Il revisore dichiara 228 file su 228, con nomi, impronte e righe coincidenti e lo SHA-256 esatto.
- **E1:** non applicabile (1 Alto).
- **E10:** tutti i rilievi sono riprodotti dall'autore con test rossi (`ROSSO_SU_dfa3f49.txt`). Il commit `dfa3f49`
  registra soltanto il pacchetto e ha lo stesso codice di `eaf5884`.
  - Per G42-05 il revisore cita una comunicazione Apple Developer del 6 agosto 2024, che non ho aperto io: la richiesta
    di accesso alla pagina non ha avuto risposta.
  - Dalla ricerca ho verificato la procedura attuale sulle pagine di supporto Apple: Impostazioni di Sistema → Privacy
    e sicurezza → «Open Anyway» (guida di sicurezza della piattaforma, support.apple.com).
  - Che il «tasto destro → Apri» non basti più da Sequoia lo confermano il revisore e una fonte terza, non una pagina
    Apple aperta da me.

## Verdetto

8,5/10 (giro 41: 8), **non idoneo**.

Indicazione strutturale del revisore:

- le scritture sono atomiche, ma le letture composte da più interrogazioni no;
- i test coprono i valori del caso originario;
- la documentazione delle piattaforme non è allineata alle fonti esterne.

| ID | Gravità | Rilievo (in sintesi) | Evidenza dell'autore |
|---|---|---|---|
| G42-05 | Alta | Guida: la procedura di apertura su macOS («tasto destro → Apri») non vale più da macOS Sequoia | Test sul testo della guida; procedura verificata sulle pagine Apple (vedi sopra) |
| G42-01 | Media | La rotta delle ore legge elenco e contatore in due interrogazioni: una registrazione in mezzo dà 6 ore nell'elenco e 12 nel contatore | Riprodotto con un filo concorrente |
| G42-02 | Bassa, oggettivo | Ore positive minime (0,001) scritte «0 ore» nell'avviso e nell'Excel | Riprodotto |
| G42-03 | Bassa, oggettivo | L'avviso invita a «correggere la data», ma non esiste una modifica della data | Riprodotto |
| G42-04 | Bassa, oggettivo | Barra delle ore con `aria-valuenow` fuori da `aria-valuemax` (7 su 6) | Riprodotto nel browser |

## Arbitrato

I cinque rilievi sono accolti. G42-02 e G42-03 nascono dalla mia correzione G41-01. G42-04 c'era da prima.
