# Rimediazione del giro 32 di audit

Base congelata: commit `4521eff` (codice di `3524a2a`). I test rossi sono stati eseguiti su `7cf45a2`, che registra
soltanto il pacchetto del giro 32 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto).

Rilievi ricevuti: 2 (Alti 2). Accettati: 2. Scartati: 0. Rimandati: 0.

Decisioni del committente:
- Nessuna nuova decisione necessaria (D-066).
- Invariante «I13»: sottoposta al committente il 01/12, risposta in attesa.
- Restano aperte, e sono sue: Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (196 file).
- **E10:** entrambi i rilievi sono riprodotti con test rossi sul codice di 3524a2a (`ROSSO_SU_7cf45a2.txt`, worktree
  separato: 3 falliti, uno è il test della stessa forma sulle proposte).
- **Responsabilità:**
  - G32-01 è un limite della mia correzione del giro 31: il blocco era sul singolo selettore, e un ridisegno lo
    aggirava.
  - G32-02 c'era già prima.
- **Indicazione strutturale accolta con un rimedio strutturale.** Le operazioni hanno una chiave logica, cioè la
  risorsa che modificano. Finché un'operazione è in corso:
  - una seconda operazione sulla stessa chiave non parte;
  - ogni controllo legato alla chiave nasce disabilitato anche dopo un ridisegno.

  Sulla stessa risorsa c'è quindi al più una scrittura in corso, e l'ordine delle scelte dell'utente è conservato.
  Questo risponde anche al secondo problema strutturale indicato dal revisore (l'ordine delle intenzioni), senza
  toccare il contratto dei dati.

  Una precondizione di revisione nel server sarebbe più forte, ma cambierebbe il contratto e tutte le rotte. Resta
  un'opzione da proporre al committente insieme a «I13».

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 7cf45a2) | Prove di discriminazione |
|---|---|---|---|---|---|
| G32-01 | Alta | Corretto | Selettore dello stato legato alla chiave `stato:<compito>`. Il cambio di stato è un'operazione con quella chiave | `test_ui.py::test_g32_01_filtro_non_sblocca_il_cambio_di_stato` (verifica anche che una scelta accettata sia salvata, cioè nessun rifiuto silenzioso) | G32-01, G32-chiavi |
| G32-02 | Alta | Corretto | Servizio, modello, «Salva la scelta», accensione e spegnimento legati alla chiave `impostazioni-ai`. Le tre scritture sono operazioni con quella chiave, fino alla rilettura | `…_due_salvataggi_della_scelta_non_si_sovrappongono` | G32-02 |

## Trovati dall'autore cercando la stessa forma (§4.2)

Ho cercato ogni scrittura il cui controllo può essere ridisegnato mentre la scrittura è in corso, e ho legato tutte
queste scritture a una chiave:

| Punto | Chiave | Esito |
|---|---|---|
| Scheda di una proposta: se arrivano nuove proposte durante l'approvazione, la scheda ridisegnata aveva «Approva» di nuovo attivo | `proposta:<id>` | Test `test_g32_proposta_ridisegnata_durante_l_approvazione_resta_bloccata` (rosso su 7cf45a2), prova G32-chiavi |
| Voci della checklist | `voce:<percorso>:<tipo>` | Nessun test dedicato |
| Chiusura di un punto aperto | `punto:<id>` | Nessun test dedicato |
| Viste della cartella (passo 4, Condivisione) | `cartella:<percorso>` | Nessun test dedicato |
| Pannello della chiave API | `chiave:<servizio>` | Nessun test dedicato |

Il meccanismo dei quattro punti senza test dedicato è lo stesso, sorvegliato da G32-01 e G32-chiavi.

## Test esistenti modificati

- Nessuno.

## Prove di discriminazione

- Nuove: G32-01, G32-02, G32-chiavi.
  - G32-02 perturba insieme il blocco del pulsante e la chiave dell'operazione, che sono difese sovrapposte.
  - G32-chiavi spegne l'intero meccanismo delle chiavi.
- Il rifiuto della seconda operazione sulla stessa chiave, da solo, non ha una prova dedicata: è coperto dai
  controlli legati. Lo dichiaro come non sorvegliato da solo.
- Riposizionate: G29-01, G29-02, G30-01, G30-01-condivisione, per la nuova firma con la chiave.
- La prima esecuzione completa ha dato 415/417: G28-01 e G31-01-interfaccia non discriminavano più, perché il
  blocco per chiave copre la stessa proprietà. Le ho riposizionate in modo che perturbino insieme le difese
  sovrapposte, e le ho rieseguite: discriminano entrambe.
- Totale: 417 prove (414 + 3 nuove).

## Numeri

- Suite: 1187 test verdi su Linux (1184 + 3 in `tests/test_ui.py`).
- Prove di discriminazione: 417, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- **Nuovo:** il server non verifica la revisione osservata dal client. L'ordine delle scelte è garantito
  dall'interfaccia: una scrittura per volta per risorsa. Due finestre aperte sullo stesso programma non sono
  coordinate fra loro. Non è un uso previsto, ma è un limite.
- Invariati gli altri.

## Non eseguito

- Test su macOS per questo commit: dipende dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- Collaudo di livello C (H22–H27 comprese): da eseguire a cura del committente.
