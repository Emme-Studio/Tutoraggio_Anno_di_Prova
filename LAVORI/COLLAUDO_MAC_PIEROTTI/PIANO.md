# Collaudo su Mac con Roberto Pierotti — piano

> Decisione presa da Massimo il 9/12/2026 alle 05:25: tre parti in sequenza. La parte 1 (righe proprie del Mac e
> scambio Windows–Mac) va per prima, con circa un terzo delle righe; le parti 2 e 3 seguono solo se la parte 1 si
> chiude bene. Pierotti non usa Claude: per ogni parte riceve due file Word (istruzioni e scheda di riscontro), compila
> la scheda e la manda a Massimo; l'analisi e il debug si fanno nella sessione che segue il progetto.

## Ruoli

- Pierotti: **neoassunto**, sul suo Mac (chip Apple; con un chip Intel l'app arm64 non parte → stop).
- Massimo: **tutor**, sul suo PC Windows, per le prove «Insieme a Massimo».
- Eseguibile per il Mac: artefatto del run **48223930255** (commit 3bb597c, contiene D-116), file interno
  `TutorProva-macos.zip`. Massimo lo scarica dalla pagina Actions e lo passa a Pierotti (Drive). Riga A1 sul Mac: la fa
  Massimo al momento del download (`SHA256SUMS.txt`).
- Lato tutor su Windows: l'eseguibile 2222aec (l'unico che Smart App Control lascia partire). Rispetto a 3bb597c manca
  il nome nuovo del filtro e mancano D-113, D-114 e D-116. Il formato dello scambio è lo stesso: va dichiarato
  nell'esito.

## Righe per Pierotti: 59 righe della colonna macOS, adattate al ruolo di neoassunto

| Parte | Righe | N. |
|---|---|---|
| **1** (Mac + scambio) | A2, D1, B3, B4, B5, K8 (nuova: cartella dei dati, D-116), C1, C3 (dal lato neoassunto), C5 (dal lato neoassunto), D2, C2, D3, D4, A4, A3, G1, K1, K3, K2, A5 | 20 (17 prove) |
| **2** | B4-bis, C4, E1-bis, E3, E3-bis, E4, F1, F2, F3 (solo scaricare il backup), G2, G3, G8, H3, H4, H6, H17, H19, H21, H34, K7 | 20 |
| **3** | H5, H8, H11, H12, H13, H15, H16, H18, H22, H23, H26, H27, H28, H29, H31, H32, K4, K5, K6 | 19 |

Per le parti 2 e 3 servono file di prova da preparare e mandare a Pierotti: un PDF senza pagine, Word con tabella,
commento, intestazione e casella di testo, un PDF scansionato, il file «Circolare n. 12 – attività.txt», e le risposte
del ponte scritte a mano per H17, H21 e K7.

## Righe escluse per il Mac, con il motivo

| Righe | Motivo |
|---|---|
| A1 | La fa Massimo scaricando l'artefatto |
| B1, B2, E1, E2, H1, H9, H10 | Righe del ruolo tutor: Pierotti è neoassunto; il lato tutor è provato su Windows |
| D5 | Manomissione del file di scambio: è tecnica e coperta su Windows (collaudo B) |
| F3 (ripristino), H2 | Servono una seconda installazione avviata da Terminale; coperte su Windows |
| G4, G5, G6, G7 | Chiave API vera o prove indipendenti dal sistema; coperte su Windows o con Ollama |
| H7, H14 | Situazione «nessun file del collega», che con lo scambio attivo non si ricrea senza manipolazioni |
| H20 | Appunti bloccati: richiede di cambiare i permessi del browser, tecnica |
| H24, H25, H30 | Passi del primo avvio: non si ripetono senza una nuova installazione |
| H33 | Scenario di sincronizzazione complesso; coperto dai test automatici e da Codex su Windows |

## Cosa deve fare Massimo prima della parte 1

1. Scaricare dalla pagina Actions del run 48223930255 l'artefatto macOS e verificare lo SHA-256 con
   `SHA256SUMS.txt` (riga A1, colonna Mac).
2. Creare una cartella su Google Drive, condividerla con l'account Google di Pierotti e metterci dentro
   `TutorProva-macos.zip` (oppure mandarlo a parte).
3. Sul PC Windows, avviare un'installazione **di prova** come tutor, senza usare quella del collaudo C. Comando:
   `& "<…>\run47536189895\…\TutorProva.exe" --dati "$env:USERPROFILE\CollaudoTutorProva\dati_tutor_mac"`.
   Poi: primo avvio da tutor, nuovo percorso 2026/27 con presa di servizio 01/09/2026, cartella di scambio = la cartella
   Drive condivisa (Verifica), quindi «Sincronizza ora».
4. Aggiungere a mano un compito «Compito di prova del tutor» e sincronizzare: serve per la prova 10 (D4).
5. Mandare a Pierotti i due file Word della parte 1.

## Esiti

- Parte 1: in attesa della scheda compilata.
