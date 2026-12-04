# Rimediazione del giro 68 di audit

**Base congelata:** commit `713d0b5`, cioè il codice di `2e0ac2e` (rev74) più le evidenze CI.

**Revisore:** ChatGPT. **Contratto dei dati:** v27.

**Rilievi ricevuti:** 4 (1 Alto condizionato, 2 Medi, 1 Basso; tutti oggettivi). Accettati 4, scartati 0,
rimandati 0.

**Decisioni del committente:** nessuna nuova per il codice. Percorso: «vai avanti con i giri fino a domani alle 14».

## Arbitrato

- **E2: superato** (righe citate verificate in `chiavi.py`, `config.py` righe 137–151, `COLLAUDO_LIVELLO_C.md`
  righe 77 e 115, `GUIDA_UTENTE.md` righe 143–148, `dominio.py` righe 846–848).
- **E10:** test sul commit congelato (`ROSSO_SU_713d0b5.txt`): 7 test, 5 falliti per la ragione attesa (stato
  «assente» con la chiave nel secondo componente; `PermissionError` grezzo in scrittura e in cancellazione del
  temporaneo; «Gemini gratuito» e «solo dallo scambio» nel protocollo; interfaccia con «Nessuna chiave salvata» e senza
  «Elimina la chiave»), 2 protettivi verdi.
- **Origine:** G68-01 dalla mia scelta di D-103 (letture di stato sull'aggregato); G68-04 da una riga scritta da me
  al giro 67; G68-02 e G68-03 da righe precedenti.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su 713d0b5) | Prove di discriminazione |
|---|---|---|---|---|---|
| G68-01 | Alta (cond.) | Corretto | `stato_chiave`: «chiave salvata» (`stato_portachiavi`) si decide per componente, contando anche una voce vuota; «chiave utilizzabile» (`presente`) resta la lettura dell'aggregato. Interfaccia: se c'è una voce salvata ma il programma non la può usare, lo dice e offre «Elimina la chiave» | `test_giro68.py::test_g68_01_voce_vuota_nel_primo_non_nasconde_la_chiave_salvata`; `test_ui.py::test_g68_01_voce_vuota_non_nasconde_la_chiave_salvata`; protettivi `…_chiave_utilizzabile_resta_presente`, `…_nessuna_voce_resta_assente` | G68-01, G68-01-interfaccia |
| G68-02 | Media | Corretto | `config._scrivi_impostazioni`: un errore nella scrittura del temporaneo diventa `ErroreDominio` (503) che spiega; un errore nella sua cancellazione non cambia l'esito | `…_scrittura_del_temporaneo_fallita_e_errore_che_spiega`; `…_cancellazione_del_temporaneo_fallita_non_cambia_l_esito` | G68-02, G68-02-temporaneo |
| G68-03 | Media | Corretto | Collaudo G4: Gemini solo con un progetto con fatturazione attiva, come la guida | `…_collaudo_coerente_con_la_guida_e_con_il_codice` | G68-03 |
| G68-04 | Bassa | Corretto | Collaudo H33: l'attività fuori anno può arrivare dallo scambio, da un backup o da un cambio d'anno del percorso | stesso test | G68-04 |

## Trovato dall'autore durante la rimediazione: test dipendenti dall'ordine

- Eseguendo solo alcuni file di test, tre test dell'interfaccia fallivano: il portachiavi attivo all'inizio di un
  test dipendeva da quali portachiavi finti erano stati importati (keyring registra ogni sottoclasse di
  `KeyringBackend` e compone la catena da sé). Nella suite completa passavano per caso; sui computer della CI con un
  portachiavi vero il risultato dipendeva dalla catena composta automaticamente, e in linea di principio un test
  avrebbe potuto scrivere nel portachiavi reale.
- Correzione: fixture automatica `_portachiavi_neutro` in `tests/conftest.py` (portachiavi `keyring.backends.fail`
  all'inizio di ogni test); test `test_g68_autore_ogni_test_parte_con_il_portachiavi_neutro`; prova
  G68-autore-portachiavi. Non era un difetto del programma ma dei test: lo dichiaro perché i giri precedenti hanno
  avuto la suite verde anche grazie a questa casualità.

## Cercando la stessa forma (§4.2)

- **Letture di stato del portachiavi:** `stato_chiave` è l'unica che dice «salvata»; `leggi_chiave` dice «in uso».
- **Altre scritture di file con un temporaneo** (ricerca di `os.replace` e `.tmp` nel pacchetto): oltre a
  `config._scrivi_impostazioni` ce ne sono due. `scambio.scrivi_scambio` traduce già ogni `OSError` in
  `ErroreDominio` con il motivo. `avvio.scrivi_blocco` (file del blocco all'avvio) non lo traduce, ma un errore lì
  arriva a `principale`, che chiude l'avvio con «Errore di avvio: …» e i dettagli nel registro se scritto
  (G58-03): l'utente vede un messaggio, non un'eccezione grezza. Nessuna modifica. (Una prima stesura di questo
  paragrafo diceva che le impostazioni erano l'unico caso: era sbagliata, l'ho verificata con la ricerca e corretta.)
- **Protocollo di collaudo e servizi esterni:** cercati «gratuit», «Gemini», «solo dallo», «fuori dall'anno»: nessun'altra
  riga in contrasto con la guida o con il codice fra quelle trovate. Riesame completo riga per riga non fatto.

## Prove di discriminazione

- Nuove: 7. Riposizionate: 4 (`chiavi-mai-restituite`, `G61-02-lettura`, `G61-02-senza` sulla nuova
  `stato_chiave`; `G52-autore-isolamento`, perché in `conftest.py` ora ci sono due fixture automatiche).
- Totale: 655 prove (648 + 7). Esito completo in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- Portachiavi reali non eseguiti qui.

## Non eseguito

- **Collaudo di livello C**, a cura del committente.
