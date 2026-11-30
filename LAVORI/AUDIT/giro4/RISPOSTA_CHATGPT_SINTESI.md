# Audit giro 4 — sintesi della risposta di ChatGPT

> Tipo di documento: **verbale** (§3.6). Sintesi dell'autore, non il testo del revisore.

- **Revisore:** ChatGPT, sforzo "Alto", conversazione «Audit avversariale Python Flask» nell'account del committente.
  Commit esaminato: `3c6bc7c` (codice `7d3bcf1`).
- **Testo integrale:** letto per intero dalla pagina (78 770 caratteri dall'inizio della risposta, in due parti di
  40 000 e 38 770). Allegati del revisore (non scaricati): `audit_g4_riproduzioni.py`, `CONTESTO_giro4_verifica_revisore.md`.

## Verdetto

Voto 6,5/10 · identità confermata (87/87 file, SHA-256 dello zip coincidente) · **non idoneo** · giro 5 necessario.
Suite nel suo ambiente: senza Flask, Chromium e keyring 173 superati, 8 falliti e 20 errori dovuti alle dipendenze
mancanti; non certifica i 231 della CI.

Giudizio strutturale: la centralizzazione delle regole del giro 3 «è effettivamente presente», ma le regole non sono
**atomiche** (controllo e scrittura in momenti diversi, con 8 thread di waitress) e le dipendenze fra dati
distribuiti non sono rappresentate. Il test di composizione è «valido come regressione di una sequenza» ma non
dimostra la proprietà universale (niente concorrenza, niente ordini alternativi di scambio).

## Rimediazione del giro 3 secondo il revisore

Risolti 7 (G3-03, G3-06, G3-09, G3-10, G3-12, G3-13, G3-14); parziali 7 (G3-01, G3-02, G3-04, G3-05, G3-07,
G3-08, G3-11). D-030 e D-031 «scelte del committente rispettate», implementazione non atomica. D-032 «accolta nel
merito», ma il protocollo non rappresenta gli stati storici. D-033 e D-034 senza rilievi.

## Nuovi rilievi

| ID | Gravità | Sintesi |
|---|---|---|
| G4-01 | Critica | registrazione dei giorni e cambio d'anno concorrenti: archivio non ripristinabile |
| G4-02 | Critica | eliminazione concorrente degli ultimi due file di un obbligatorio: archivio non ripristinabile |
| G4-03 | Critica | cambio d'anno in sospeso nello scambio, ma N24 riceve comunque la scadenza del nuovo anno; intestazione «sincronizzata» |
| G4-04 | Critica | backup letto tabella per tabella senza istantanea: figli senza padre, ripristino rifiutato |
| G4-05 | Alta | ripristino accetta proposte AI con JSON non valido e `id_installazione` non UUID |
| G4-06 | Alta | importazione iniziale senza `_dentro` (collegamento simbolico verso l'esterno); UUID seguito da a capo accettato (`match`) |
| G4-07 | Alta | stati divergenti dopo un cambio di proprietario: il risultato dipende dall'ordine degli scambi (C16, I9) |
| G4-08 | Media | soglie orarie confrontate dopo l'arrotondamento (11,999 ore contano come 12) |
| G4-09 | Alta | consenso privacy controllato per il servizio letto dalla rotta, poi il coordinatore rilegge le impostazioni |

Raccomandazioni: confine transazionale unico per ogni operazione di dominio (decoratore `atomica`), istantanea del
backup, validatori per tutte le entità persistenti, consenso controllato nel punto della chiamata, test di
concorrenza deterministici e sequenze multiple.
