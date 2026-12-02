# Rimediazione del giro 42 di audit

Base congelata: commit `e13e3b5` (codice di `eaf5884`). I test rossi sono stati eseguiti su `dfa3f49`, che registra
soltanto il pacchetto del giro 42 e ha lo stesso codice. Revisore: ChatGPT (sforzo Alto).

Rilievi ricevuti: 5 (Alto 1, Medio 1, Basso oggettivo 3). Accettati: 5. Scartati: 0. Rimandati: 0.

Decisioni del committente:
- Nessuna nuova decisione necessaria (D-076).
- Aperte, sue:
  - rifiutare o no in inserimento le ore fuori dall'anno scolastico (giro 41, contratto v27);
  - invariante «I13» e precondizione di revisione nel server;
  - Gemini e la firma degli eseguibili.

## Arbitrato

- **E2:** superato (228 file).
- **E10:** i cinque rilievi sono riprodotti con test rossi sul codice di eaf5884 (`ROSSO_SU_dfa3f49.txt`, worktree
  separato: 5 falliti, per la ragione attesa).
- **Fonte di G42-05:** la procedura «Apri comunque» l'ho verificata sulle pagine di supporto Apple trovate con la
  ricerca. La comunicazione Apple Developer sul cambiamento di Sequoia, citata dal revisore, non l'ho aperta di persona:
  la richiesta di accesso alla pagina non ha avuto risposta.

## Tabella di rimediazione

| ID | Gravità | Esito | Correzione | Test (rosso su dfa3f49) | Prove di discriminazione |
|---|---|---|---|---|---|
| G42-05 | Alta | Corretto | Guida §1, sezione Mac, riscritta: aprire una volta, chiudere l'avviso senza cestinare, poi **Impostazioni di Sistema → Privacy e sicurezza → Apri comunque** e password. La guida avverte che da macOS Sequoia il «tasto destro → Apri» non basta più e che non serve disattivare Gatekeeper, con il riferimento alla pagina Apple. Allineata la riga A2 del collaudo | `test_giro42.py::test_g42_05_guida_mac_senza_il_metodo_superato` | G42-05 |
| G42-01 | Media | Corretto, per la classe | Le rotte di lettura che compongono più interrogazioni (12, elencate in `rotte.LETTURE_COERENTI`: stato, percorsi, compiti, ore, giorni, punti, checklist, documenti, proposte, esportazioni Excel e ICS) si eseguono sotto il blocco dell'archivio, lo stesso delle transazioni di scrittura. Restano fuori, con il motivo scritto nel codice, le letture che attendono file esterni o il portachiavi (condivisione, file del documento, chiavi, impostazioni) e il backup, che ha già la sua transazione | `…_elenco_e_contatore_dallo_stesso_istante` (registrazione concorrente da un altro filo) | G42-01, G42-01-blocco |
| G42-02 | Bassa | Corretto | Una quantità positiva sotto il centesimo si scrive «meno di 0,01»: nell'avviso Python (quindi anche nell'Excel) e in `fmt` dell'interfaccia (stessa forma, §4.2) | `…_ore_minime_non_scritte_come_zero`; `test_ui.py::test_g42_02_04_…` | G42-02, G42-02-interfaccia |
| G42-03 | Bassa | Corretto | L'avviso dice: «Chi ha registrato l'attività può eliminarla e, se serve, registrarla di nuovo con la data giusta.» | `…_avviso_senza_azioni_inesistenti` | G42-03 |
| G42-04 | Bassa | Corretto | `aria-valuenow` limitato alla soglia; `aria-valuetext` con le ore effettive («7 ore registrate; limite ordinario 6 ore») | `test_ui.py::test_g42_02_04_barra_ore_accessibile_e_ore_minime` | G42-04 |

## Trovati dall'autore cercando la stessa forma (§4.2)

1. **Letture composite:** invece della sola rotta delle ore, tutte le rotte GET dell'API che compongono più
   interrogazioni (vedi la tabella). Il blocco è rientrante e le scritture lo usano già.
   - Ordine dei blocchi controllato. Le letture avvolte prendono, dopo il blocco dell'archivio, al più quello delle
     impostazioni, che non prende mai il blocco dell'archivio.
   - Nessuna rotta avvolta prende il blocco di pubblicazione dello scambio.
2. **Altre quantità positive mostrate «0»:** la stessa formattazione è in `fmt` dell'interfaccia, corretta.
3. **Altre istruzioni di piattaforma:** su Windows la procedura SmartScreen («Ulteriori informazioni → Esegui
   comunque») non è stata toccata e nemmeno riverificata in questo giro.

## Test esistenti modificati

- Nessuno.

## Prove di discriminazione

- Nuove (7):
  - G42-01, G42-01-blocco;
  - G42-02, G42-02-interfaccia;
  - G42-03, G42-04;
  - G42-05, che perturba la guida.
- Totale: 465 prove (458 + 7 nuove).

## Numeri

- Suite: 1224 test verdi su Linux (1219 + 4 in `tests/test_giro42.py` + 1 in `tests/test_ui.py`).
- Prove di discriminazione: 465, esito in `LAVORI/DISCRIMINAZIONE.md`.

## Limiti dichiarati

- G42-05: la procedura non l'ho eseguita su un Mac. Va provata nel collaudo di livello C (riga A2).
- G42-01: le letture escluse dal blocco possono ancora comporre più interrogazioni, per esempio la condivisione legge
  lo stato dello scambio e i file della cartella. L'esclusione è voluta, per non trattenere il blocco durante un'attesa
  su un disco di rete.

## Non eseguito

- Test su macOS e Windows per questo commit: dipende dai runner della CI (`LAVORI/CI_EVIDENZE.md`).
- Collaudo di livello C (A2, H22–H33): da eseguire a cura del committente.
