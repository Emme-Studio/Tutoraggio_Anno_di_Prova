# ESITO — Collaudo livello B su Windows — Secondo tentativo

Il primo tentativo si è fermato ad A1 perché PowerShell non trovava `gh`. I resoconti e le evidenze originali si trovano in [_quarantena/tentativo1](_quarantena/tentativo1/).

Esecutore Codex (GPT-6, sessione di ripresa GPT-6.2-sol). Inizio (ora di Roma): 05/12/2026 12:35:25. Fine (ora di Roma) 06/12/2026 01:14:49.

Microsoft Windows 11 Pro 26H2, build 26300.10075. Microsoft Edge 158.0.4370.61 nel profilo di collaudo Playwright.

Artefatto delle 69 righe. Run [47513198121](https://github.com/Emme-Studio/Tutoraggio_Anno_di_Prova/actions/runs/47513198121), commit `73a22d2e20a6dd0ddddb9b8e189fb412db047658`, data 05/12/2026 12:11:35 +0100. SHA-256 atteso `7d3c47eef467df3074f30d21383884a56c5cf8aa68623d89298ab92bc5f43186`, calcolato `7d3c47eef467df3074f30d21383884a56c5cf8aa68623d89298ab92bc5f43186`. Coincidono. [Output](evidenze/A1.txt)

Artefatto delle due ripetizioni. Run [47536189895](https://github.com/Emme-Studio/Tutoraggio_Anno_di_Prova/actions/runs/47536189895), commit `2222aec61a26d897bca832ff874ca44e8571e4cf`, data 05/12/2026 16:26:12 +0100. SHA-256 atteso `5f1cadfaef80f8618dbaec5886b1ea09c0f4a2ee8cec1b225518e953662722cc`, calcolato `5f1cadfaef80f8618dbaec5886b1ea09c0f4a2ee8cec1b225518e953662722cc`. Coincidono. [Output](evidenze/artefatto_2222aec.txt)

Portachiavi TutorProva prima `{'openai': False, 'anthropic': False, 'gemini': False}`. Dopo `{'openai': False, 'anthropic': False, 'gemini': False}`. [Controllo iniziale](evidenze/portachiavi_iniziale.txt) · [Controllo finale](evidenze/portachiavi_finale.txt)

## Riepilogo

Superate 55 / 69 · Non superate 9 · Parziali 5 · Non eseguite 0.
Ripetizioni sul run 47536189895: 2 / 2 superate.

## Righe

| Riga | Esito | Osservato | Evidenza |
|---|---|---|---|
| A1 | SUPERATA | Run 47513198121, commit 73a22d2. SHA-256 atteso e calcolato identici. | [A1.txt](evidenze/A1.txt) |
| A3 | NON SUPERATA | Il secondo avvio termina con codice 0. Porta 52932 e PID server 37484 invariati. tasklist mostra due processi TutorProva.exe prima e dopo, a fronte di uno richiesto. Nel profilo Edge di collaudo non è stata osservata la scheda aggiuntiva. | [A3.png](evidenze/A3.png), [A3.txt](evidenze/A3.txt) |
| A4 | SUPERATA | Dopo chiusura della scheda e riavvio, Nome del tutor contiene «Tutor Collaudo». | [A4.png](evidenze/A4.png), [A4.txt](evidenze/A4.txt) |
| A5 | SUPERATA | Page.reload: net::ERR_CONNECTION_REFUSED | [A5.png](evidenze/A5.png), [A5.txt](evidenze/A5.txt), [A5_chiusura.png](evidenze/A5_chiusura.png) |
| B1 | SUPERATA | Scelti Tutor e Tutor Collaudo, compare «2. Da dove si parte?». | [B1.png](evidenze/B1.png), [B1.txt](evidenze/B1.txt) |
| B2 | SUPERATA | 2026/28 respinto con esempio 2026/27. Anno 2026/27, posto comune e 01/09/2026 accettati al passo 4. | [B2.png](evidenze/B2.png), [B2.txt](evidenze/B2.txt), [B2_anno_errato.png](evidenze/B2_anno_errato.png), [B2_anno_errato.txt](evidenze/B2_anno_errato.txt) |
| B4 | SUPERATA | PTOF 3/3 e decreto 4/4; modulo segnato per la segreteria. Concludi disabilitato con elenco mancante e poi abilitato a checklist completa. | [B4.png](evidenze/B4.png), [B4.txt](evidenze/B4.txt), [B4_completo.png](evidenze/B4_completo.png) |
| B4-bis | SUPERATA | Campo vuoto: Documento obbligatorio: scrivi nel campo il motivo per cui non è pertinente.. Campo valorizzato: Segnato come non pertinente: Motivo di collaudo | [B4-bis.png](evidenze/B4-bis.png), [B4-bis.txt](evidenze/B4-bis.txt), [B4-bis_vuoto.png](evidenze/B4-bis_vuoto.png), [B4-bis_vuoto.txt](evidenze/B4-bis_vuoto.txt) |
| B5 | SUPERATA | SHA-256 e data di modifica confrontati prima e dopo B4. PTOF.pdf SHA-256 04b1bbb980a0ad165092ddeda45abe15fa999986f873f47f2e27ea1a52ef2512 mtime_ns 1796470622327798200 | [B5.txt](evidenze/B5.txt) |
| C1 | NON SUPERATA | 24 compiti. Righe con data: [['6', 'Bilancio iniziale delle competenze', '31/10/2026', 'stimata'], ['7', 'Collaborare al bilancio iniziale del neoassunto', '31/10/2026', 'stimata'], ['24', "Provvedimento del dirigente sull'esito del percorso", '31/08/2027', 'dalla norma']]. | [C1.png](evidenze/C1.png), [C1.txt](evidenze/C1.txt) |
| C2 | SUPERATA | Stato del tutor fatto. Complessivo: In corso. | [C2.png](evidenze/C2.png), [C2.txt](evidenze/C2.txt) |
| C3 | SUPERATA | Questo compito spetta al neoassunto: lo stato lo aggiorna lui e ti arriva con la condivisione. | [C3.png](evidenze/C3.png), [C3.txt](evidenze/C3.txt) |
| C4 | SUPERATA | ['14/12/2026', 'inserita a mano', '9']; fonte Decreto p. 4; classe e colore ['', 'rgba(0, 0, 0, 0)', 'rgb(198, 239, 206)', 'chi chi-tutor']; giorni attesi 9. | [C4.png](evidenze/C4.png), [C4.txt](evidenze/C4.txt) |
| C5 | NON SUPERATA | Tutti 25. Solo i miei 11 (attesi 7). Entrambi i filtri 11 (attesi 6). | [C5.png](evidenze/C5.png), [C5.txt](evidenze/C5.txt), [C5_miei.png](evidenze/C5_miei.png) |
| D1 | SUPERATA | 25 titoli ricevuti, 25 presenti dal tutor; confronto in ordine: True. | [D1.png](evidenze/D1.png), [D1.txt](evidenze/D1.txt) |
| D2 | SUPERATA | Complessivo: Fatto sul bilancio iniziale dopo la sincronizzazione. | [D2.png](evidenze/D2.png), [D2.txt](evidenze/D2.txt) |
| D3 | SUPERATA | ['Complessivo: Fatto', 'Complessivo: Fatto'] | [D3.png](evidenze/D3.png), [D3.txt](evidenze/D3.txt) |
| D4 | SUPERATA | «Modifica» disabilitato sulla riga. Spiegazione «Definito dal tutor.». | [D4.png](evidenze/D4.png), [D4.txt](evidenze/D4.txt) |
| D5 | NON SUPERATA | Tabelle dei due backup identiche dopo il rifiuto. Il messaggio effettivo dice «il file è stato alterato o copiato a metà. Nessuna modifica applicata.»; manca la dicitura richiesta «file di scambio alterato o incompleto». Originale ripristinato. | [D5.txt](evidenze/D5.txt), [D5.png](evidenze/D5.png) |
| E1 | SUPERATA | Peer to peer — 3 ore su 12 | [E1.png](evidenze/E1.png), [E1.txt](evidenze/E1.txt) |
| E1-bis | SUPERATA | Incontri propedeutici e di restituzione finale — 7 ore (di norma fino a 6) Oltre il limite ordinario di 6 ore. | [E1-bis.png](evidenze/E1-bis.png), [E1-bis.txt](evidenze/E1-bis.txt) |
| E2 | SUPERATA | ['Il tutor registra le ore di peer to peer. Incontri, laboratori e formazione online li registra il neoassunto: le vedi qui sotto ma non puoi aggiungerle.']. Opzione disabilitata: True. | [E2.png](evidenze/E2.png), [E2.txt](evidenze/E2.txt) |
| E3 | SUPERATA | Servizio: 26 giorni su 180 — attività didattica: 20 su 120. | [E3.png](evidenze/E3.png), [E3.txt](evidenze/E3.txt) |
| E3-bis | NON SUPERATA | Selezione 2027-09 impossibile nel menu. Locator.select_option: Timeout 650ms exceeded. Il menu arriva ad agosto 2027. | [E3-bis.png](evidenze/E3-bis.png), [E3-bis.txt](evidenze/E3-bis.txt) |
| E4 | SUPERATA | Sul neoassunto: Chi conferma la data del colloquio? (chiuso) A chi chiedere: Segreteria Risposta: La segreteria conferma la data. | [E4.png](evidenze/E4.png), [E4.txt](evidenze/E4.txt) |
| F3 | SUPERATA | Ripetizione dopo la sincronizzazione delle due installazioni: confronto integrale di 11 tabelle, differenti: []. Il primo ripristino aveva ricevuto anche ore e giorni del collega. | [F3_ripetizione.png](evidenze/F3_ripetizione.png), [F3_ripetizione.txt](evidenze/F3_ripetizione.txt), [F3.txt](evidenze/F3.txt) |
| G1 | SUPERATA | Spiegazione e pulsante «Accendi l’assistente». Durante apertura e osservazione Playwright ha registrato zero richieste. | [G1.png](evidenze/G1.png), [G1.txt](evidenze/G1.txt) |
| G3 | SUPERATA | Approvata «G3 consegna bilancio», fonte Decreto.pdf p. 4: «La scadenza per il bilancio iniziale è fissata al 14/12/2026» [riferimento indicato dall'assistente, da controllare sull'originale]. La proposta rifiutata compare 0 volte. | [G3.png](evidenze/G3.png), [G3.txt](evidenze/G3.txt), [ponte_G3.txt](evidenze/ponte_G3.txt) |
| G6 | SUPERATA | ["OpenAI: chiave non valida o senza permessi (errore 401). Controlla la chiave nelle impostazioni dell'assistente. Dettaglio: Incorrect API key provided: sk-colla***********************1111. You can find your API key at https://platform.openai.com/account/api-keys."]; navigazione attiva. | [G6.png](evidenze/G6.png), [G6.txt](evidenze/G6.txt) |
| G7 | PARZIALE | Ollama selezionato e salvato. Nel modulo visibile compare il solo campo Modello, nessun campo indirizzo. Impossibile inserire 192.168.1.10:11434 e osservare il rifiuto. | [G7.png](evidenze/G7.png), [G7.txt](evidenze/G7.txt) |
| G8 | SUPERATA | Natura «inserita a mano», fonte «Decreto.pdf p. 2: «Il docente concorda le attività con il tutor.» [riferimento indicato dall'assistente, da controllare sull'originale] [data non presente nella citazione]». | [G8.png](evidenze/G8.png), [G8.txt](evidenze/G8.txt), [ponte_G8.txt](evidenze/ponte_G8.txt) |
| H1 | SUPERATA | Quarto percorso senza motivazione: Motivazione della deroga \| Per questo anno scolastico segui già 3 neoassunti: il DM 226/2022 (art. 12 c. 1) ne prevede al massimo tre, salvo motivata impossibilità. Scrivi la motivazione. \| Il DM 226/2022 (art. 12 c. 1) prevede al massimo 3 neoassunti per tutor, salvo motivata impossibilità: per il 2026/27 ne segui già 3. Se la scuola ti ha assegnato un altro neoassunto, scrivi la motivazione nel campo «Motivazione della deroga». | [H1.png](evidenze/H1.png), [H1.txt](evidenze/H1.txt) |
| H2 | SUPERATA | Profilo e percorso recuperati. Impostazioni mostra la spiegazione, pulsanti Ripristina: 0 | [H2.png](evidenze/H2.png), [H2.txt](evidenze/H2.txt) |
| H3 | SUPERATA | Messaggio: Data «31/02/2026» non valida: scrivila come gg/mm/aaaa, per esempio 31/10/2026.. Data mostrata: 15/12/2026 | [H3.png](evidenze/H3.png), [H3.txt](evidenze/H3.txt) |
| H4 | SUPERATA | Dopo eliminazione sul neoassunto e sincronizzazione, il tutor mostra: Nessun mese registrato. | [H4.png](evidenze/H4.png), [H4.txt](evidenze/H4.txt) |
| H5 | SUPERATA | Primo tentativo: «PTOF dell'istituto» è un documento obbligatorio e questo è l'unico file caricato: carica prima il nuovo file, oppure segna il documento come non disponibile (a chi richiederlo) o non pertinente (il motivo); poi potrai eliminare questo.. Primo file assente dopo il secondo caricamento: True. | [H5.png](evidenze/H5.png), [H5.txt](evidenze/H5.txt) |
| H6 | SUPERATA | Prima preparazione sul tutor ripristinato: Il messaggio che prepari contiene il testo dei documenti scelti e, per alcune richieste, l'elenco dei compiti del percorso (titoli, scadenze, stati). Il programma non invia nulla, ma se incolli il messaggio in una chat esterna (ChatGPT, Claude, Gemini o altre) lo invii tu a quel servizio. Non scegliere documenti con dati personali di alunni o di colleghi e, prima di incollarlo, togli dal messaggio ciò che non serve. | [H6.png](evidenze/H6.png), [H6.txt](evidenze/H6.txt) |
| H7 | SUPERATA | Sincronizza ora senza il file del collega. Il file del neoassunto non c'è ancora nella cartella di scambio: nulla da applicare. \| Condivisione: il file del collega non c'è ancora (ultimo controllo alle 05/12/2026, 12:55:44). \| Ultima lettura del file del collega \| in attesa del file del collega (05/12/2026, 12:55:44) Il file del neoassunto non c'è ancora nella cartella di scambio: nulla da applicare. | [H7.png](evidenze/H7.png), [H7.txt](evidenze/H7.txt) |
| H8 | SUPERATA | Conflitto segnalato: True. N24 prima e dopo la rimozione del mese: 31/08/2027 e 31/08/2028 | [H8.png](evidenze/H8.png), [H8.txt](evidenze/H8.txt) |
| H9 | PARZIALE | Due schede sulla stessa porta del neoassunto, mese 2026-09 registrato. Nella seconda scheda cambio anno tramite API documentata, HTTP 403: {"errore":"I dati del percorso li modifica chi lo ha creato (tutor). Chiedi a lui la modifica: arriver\u00e0 con la condivisione."} . Backup ripristinato. La seconda azione e il messaggio non sono stati verificati con un controllo visibile per il cambio anno. | [H9.png](evidenze/H9.png), [H9.txt](evidenze/H9.txt), [H9_risposta.txt](evidenze/H9_risposta.txt) |
| H10 | SUPERATA | Mese 2026-09, cambio anno 2027/28 HTTP 200. Sincronizzazione parziale: 1 aggiornamento del collega è in sospeso (motivi qui sotto). 0 nuovi, 0 aggiornati. \| Condivisione: parziale alle 05/12/2026, 12:57:38 — alcuni aggiornamenti del collega sono in sospeso (vedi Condivisione). \| parziale: 1 aggiornamento del collega è in sospeso (05/12/2026, 12:57:38) \| Giorni di servizio di 2026-09 in sospeso: il mese non appartiene all'anno scolastico 2027/28 di questo archivio. | [H10_ripetizione.png](evidenze/H10_ripetizione.png), [H10_ripetizione.txt](evidenze/H10_ripetizione.txt) |
| H11 | SUPERATA | Rifiuto PDF: Il PDF non contiene pagine: carica un documento PDF con almeno una pagina.. Celle uguali nel messaggio: 2. | [H11_pdf.png](evidenze/H11_pdf.png), [H11_pdf.txt](evidenze/H11_pdf.txt), [H11.png](evidenze/H11.png), [H11_messaggio.txt](evidenze/H11_messaggio.txt) |
| H12 | NON SUPERATA | 4/4 sezioni nel testo. Copertura: ['Completo.docx: testo unico (documento senza numeri di pagina); testo letto da corpo, tabelle, caselle di testo, intestazioni e piè di pagina; note e commenti esclusi.'] | [H12.png](evidenze/H12.png), [H12.txt](evidenze/H12.txt), [H12_messaggio.txt](evidenze/H12_messaggio.txt) |
| H13 | NON SUPERATA | Nomi effettivi: ['Decreto.pdf', 'Decreto.pdf', 'Tabella.docx', 'Completo.docx']. ['Caricato: Tabella.docx — documento Word senza numeri di pagina: testo letto da corpo, tabelle, caselle di testo, intestazioni e piè di pagina; note e commenti esclusi; Completo.docx — documento Word senza numeri di pagina: testo letto da corpo, tabelle, caselle di testo, intestazioni e piè di pagina; note e commenti esclusi; Circolare n. 12 – attività.txt — testo estratto per intero (file di testo senza numeri di pagina)'] | [H13.png](evidenze/H13.png), [H13.txt](evidenze/H13.txt) |
| H14 | SUPERATA | Esito sincronizzazione in attesa; riga TOTALE nel foglio Ore: [['TOTALE', '0', '50', 'almeno 50 ore', 'DM 226/2022 art. 1 c. 5', 'sotto la soglia', '0']] | [H14.png](evidenze/H14.png), [H14.txt](evidenze/H14.txt), [H14.xlsx](evidenze/H14.xlsx) |
| H15 | SUPERATA | Copertura: ['Copertura: Completo.docx: testo unico (documento senza numeri di pagina); testo letto da corpo, tabelle, caselle di testo, intestazioni e piè di pagina; note e commenti esclusi.', 'Copertura: Scansione.pdf: nessun testo disponibile (non estratto o non estraibile, per esempio una scansione o un file illeggibile): il documento NON è stato fornito.']; stile avviso [['', 'rgb(255, 255, 255)', 'rgb(27, 31, 35)'], ['avviso', 'rgb(255, 244, 204)', 'rgb(92, 50, 0)']] | [H15.png](evidenze/H15.png), [H15.txt](evidenze/H15.txt), [H15_messaggio.txt](evidenze/H15_messaggio.txt) |
| H16 | SUPERATA | Messaggio: La chiave API contiene caratteri non ammessi (spazi, a capo, lettere accentate o caratteri invisibili): copiala di nuovo dalla pagina del servizio.. Presenza {'openai': False, 'anthropic': False, 'gemini': False}. Chiave presente nel log: False. | [H16.png](evidenze/H16.png), [H16.txt](evidenze/H16.txt) |
| H17 | NON SUPERATA | In proposta: «Citazione NON riscontrata nel testo che il programma ha letto, nella posizione indicata: controllala sull'originale prima di approvare.» Fonte con «[citazione non verificata]». | [H17.png](evidenze/H17.png), [H17.txt](evidenze/H17.txt), [H17_proposta.txt](evidenze/H17_proposta.txt), [H17_proposta.png](evidenze/H17_proposta.png), [ponte_H17.txt](evidenze/ponte_H17.txt) |
| H18 | SUPERATA | Copertura Word con «note e commenti esclusi». Testo del commento presente: False | [H18.png](evidenze/H18.png), [H18_documenti.png](evidenze/H18_documenti.png), [H18_messaggio.txt](evidenze/H18_messaggio.txt) |
| H20 | SUPERATA | Negato writeText e simulato rifiuto del comando di copia alternativo. Selezione [0, 5304, 5304, True]; colore ['rgb(155, 28, 28)']. ['Copia automatica non riuscita: il testo è selezionato, premi Ctrl+C (Cmd+C su Mac).'] | [H20.png](evidenze/H20.png), [H20.txt](evidenze/H20.txt) |
| H21 | SUPERATA | Decreto.pdf p. 4: «La scadenza per il bilancio iniziale è fissata al 14/12/2026» [riferimento indicato dall'assistente, da controllare sull'originale] | [H21.png](evidenze/H21.png), [H21.txt](evidenze/H21.txt), [H21_proposta.txt](evidenze/H21_proposta.txt), [ponte_H21.txt](evidenze/ponte_H21.txt) |
| H22 | NON SUPERATA | Bozze ['', 'H22 risposta in bozza', '']. ['Salvataggio completato. Quello che stai scrivendo non è stato toccato: vedrai il dato aggiornato dopo averlo salvato (o riaprendo la sezione).'] | [H22.png](evidenze/H22.png), [H22.txt](evidenze/H22.txt) |
| H23 | SUPERATA | Campo disabilitato True. Curriculum professionale — facoltativo parte del portfolio (DM 226/2022 art. 11) Non disponibile — da richiedere a H23 segreteria File per «Curriculum professionale» Scegli il file… Nessun file scelto Carica il file Se non lo hai: a chi richiederlo, oppure perché non serve Segna non disponibile Non pertinente | [H23.png](evidenze/H23.png), [H23.txt](evidenze/H23.txt), [H23_in_corso.png](evidenze/H23_in_corso.png) |
| H24 | SUPERATA | Campi disabilitati: True. Passaggio 4 raggiunto. | [H24.png](evidenze/H24.png), [H24.txt](evidenze/H24.txt), [H24_in_corso.png](evidenze/H24_in_corso.png) |
| H25 | SUPERATA | Salta, Verifica, Indietro disabilitati: [True, True, True]. Passaggio 5 raggiunto. | [H25.png](evidenze/H25.png), [H25.txt](evidenze/H25.txt), [H25_in_corso.png](evidenze/H25_in_corso.png) |
| H26 | PARZIALE | Elimina disabilitato True, chiave presente al termine True. Reinserita la stessa chiave autorizzata; sostituzione con valore diverso non verificata. | [H26.png](evidenze/H26.png), [H26_in_corso.txt](evidenze/H26_in_corso.txt), [H26_in_corso.png](evidenze/H26_in_corso.png), [prima_H26.txt](evidenze/prima_H26.txt) |
| H27 | SUPERATA | Selettore filtrato disabilitato True. ['Salvataggio dello stato in corso…'] | [H27.png](evidenze/H27.png), [H27.txt](evidenze/H27.txt) |
| H28 | SUPERATA | Annulla disabilitato True, avviso aperto dopo Esc True. Richieste prima/dopo 0/1. | [H28.png](evidenze/H28.png), [H28.txt](evidenze/H28.txt), [H28_in_corso.png](evidenze/H28_in_corso.png) |
| H29 | SUPERATA | Importa disabilitato prima True, abilitato dopo True, proposta visibile True. | [H29.png](evidenze/H29.png), [H29.txt](evidenze/H29.txt), [H29_in_corso.png](evidenze/H29_in_corso.png), [ponte_H29.txt](evidenze/ponte_H29.txt) |
| H30 | PARZIALE | Scadenzario raggiunto dopo il clic immediato. Stato durante la conclusione non acquisito. | [H30.png](evidenze/H30.png), [H30_facoltativo.png](evidenze/H30_facoltativo.png) |
| H31 | SUPERATA | Avviso fuori sezione: ['Messaggio del ponte pronto: lo trovi nella sezione Assistente AI.']. Messaggio al ritorno: ['Messaggio del ponte pronto: lo trovi nella sezione Assistente AI.', 'Con il ponte non serve nessuna chiave: il programma prepara un messaggio che copi nella chat che usi di solito, poi incolli qui la risposta.', 'Scegli cosa far fare e i documenti, poi premi «Prepara messaggio».', 'Copia il messaggio e incollalo nella chat che usi di solito.', 'Prepara messaggio', "Ultimo messaggio preparato per questo percorso, per «estrattore scadenze» (con l'istruzione e i documenti scelti allora):"] | [H31.png](evidenze/H31.png), [H31.txt](evidenze/H31.txt), [H31_scadenzario.png](evidenze/H31_scadenzario.png) |
| H32 | SUPERATA | Subagente in intestazione e selettore pianificatore. ['1 proposte importate: nessuna è ancora un dato.']. Messaggio assente dopo riattivazione: True. | [H32.png](evidenze/H32.png), [H32.txt](evidenze/H32.txt), [H32_ritorno.png](evidenze/H32_ritorno.png), [H32_importazione.png](evidenze/H32_importazione.png), [ponte_H32.txt](evidenze/ponte_H32.txt) |
| H33 | SUPERATA | ['Totale: 10 ore su 50 — sotto la soglia di 50 ore.']. Avvisi: ["1 attività registrata ha una data fuori dall'anno scolastico 2026/27 (1° settembre – 31 agosto): 2 ore non concorrono alle soglie. Chi ha registrato l'attività può eliminarla e, se serve, registrarla di nuovo con la data giusta.", "Fuori dall'anno scolastico: non conteggiata."]. Excel: [['ATTENZIONE', "1 attività registrata ha una data fuori dall'anno scolastico 2026/27 (1° settembre – 31 agosto): 2 ore non concorrono alle soglie. Chi ha registrato l'attività può eliminarla e, se serve, registrarla di nuovo con la data giusta.", '', '', '']]. | [H33.png](evidenze/H33.png), [H33.txt](evidenze/H33.txt), [H33.xlsx](evidenze/H33.xlsx) |
| H34 | SUPERATA | Rifiuto: ["La data dell'attività deve essere nell'anno scolastico 2026/27 del percorso (dal 1° settembre 2026 al 31 agosto 2027)."]. Registrazione: ['Attività registrata.', '01/09/2026\tLaboratori formativi\t1\tH34 data ammessa\tNeoassunto\tElimina'] | [H34.png](evidenze/H34.png), [H34.txt](evidenze/H34.txt), [H34_rifiuto.txt](evidenze/H34_rifiuto.txt) |
| K1 | SUPERATA | Messaggio presente True; dopo riapertura ({'openai': True, 'anthropic': False, 'gemini': False}, ['Destinazione: LegacyGeneric:target=TutorProva']). | [K1.txt](evidenze/K1.txt) |
| K2 | SUPERATA | Dopo riapertura ({'openai': False, 'anthropic': False, 'gemini': False}, []); messaggio Nessuna chiave salvata: True. | [K2.txt](evidenze/K2.txt) |
| K4 | SUPERATA | Con Ollama il testo dei documenti scelti e, per alcune richieste, l'elenco dei compiti del percorso (titoli, scadenze, stati) vengono elaborati sul tuo computer; se scegli un modello «cloud» di Ollama, invece, vengono inviati ai server di Ollama su internet. Non scegliere documenti con dati personali di alunni o di colleghi. L'invio avviene solo quando premi il pulsante di invio. | [K4.png](evidenze/K4.png), [K4.txt](evidenze/K4.txt) |
| K5 | PARZIALE | Avvio con il file al posto della cartella senza server. Messaggio nativo non acquisito. Cartella ripristinata e ripartenza verificata. | [K5.txt](evidenze/K5.txt) |
| K6 | SUPERATA | Rifiuto: ['La chiave API contiene caratteri non ammessi (spazi, a capo, lettere accentate o caratteri invisibili): copiala di nuovo dalla pagina del servizio.']. Presenza dopo {'openai': False, 'anthropic': False, 'gemini': False}. Uso successivo: ['Nessuna chiave salvata.', 'Chiave API', 'Salva la chiave', "Manca la chiave per OpenAI: inseriscila nelle impostazioni dell'assistente."] | [K6.png](evidenze/K6.png), [K6.txt](evidenze/K6.txt), [K6_rifiuto.txt](evidenze/K6_rifiuto.txt) |

## Ripetizioni sul commit 2222aec

| Riga | Esito | Osservato | Evidenza |
|---|---|---|---|
| G7 (2222aec) | SUPERATA | ['Per Ollama indica un indirizzo sul tuo computer, per esempio http://127.0.0.1:11434 (un indirizzo di rete invierebbe i documenti fuori dal computer).', 'Indirizzo di Ollama'] | [G7_2222aec.png](evidenze/G7_2222aec.png), [G7_2222aec.txt](evidenze/G7_2222aec.txt) |
| K4 (2222aec) | SUPERATA | Con Ollama il testo dei documenti scelti e, per alcune richieste, l'elenco dei compiti del percorso (titoli, scadenze, stati) vengono elaborati sul tuo computer; se scegli un modello «cloud» di Ollama, invece, vengono inviati ai server di Ollama su internet. Non scegliere documenti con dati personali di alunni o di colleghi. L'invio avviene solo quando premi il pulsante di invio. | [K4_2222aec.png](evidenze/K4_2222aec.png), [K4_2222aec.txt](evidenze/K4_2222aec.txt) |

## Non superate e parziali — dettaglio

### A3 — NON SUPERATA

**Azione del protocollo.** Avviare una seconda volta il programma mentre è già aperto

**Esito atteso.** «non parte un secondo programma: si apre una scheda del browser sullo stesso»

**Osservato.** [A3.png](evidenze/A3.png), [A3.txt](evidenze/A3.txt) | [A3.png](evidenze/A3.png), [A3.txt](evidenze/A3.txt)

### C1 — NON SUPERATA

**Azione del protocollo.** Aprire lo Scadenzario (percorso con presa di servizio 01/09/2026)

**Esito atteso.** «24 compiti del modello nazionale; con data solo tre: N06 "Bilancio iniziale delle competenze" e N07 "Collaborare al bilancio iniziale del neoassunto" al 31/10/2026, natura "stimata"; N24 "Provvedimento del dirigente sull'esito del percorso" al 31/08/2027, natura "norma"; gli altri 21 senza data»

**Osservato.** [C1.png](evidenze/C1.png), [C1.txt](evidenze/C1.txt) | [C1.png](evidenze/C1.png), [C1.txt](evidenze/C1.txt)

### C5 — NON SUPERATA

**Azione del protocollo.** Filtri "Solo i miei", "Da fare"

**Esito atteso.** «la tabella si riduce come atteso»

**Osservato.** [C5.png](evidenze/C5.png), [C5.txt](evidenze/C5.txt), [C5_miei.png](evidenze/C5_miei.png) | [C5.png](evidenze/C5.png), [C5.txt](evidenze/C5.txt), [C5_miei.png](evidenze/C5_miei.png)

### D5 — NON SUPERATA

**Azione del protocollo.** Modificare a mano il file `.tpx.json` del tutor nella cartella (cambiare una lettera) e sincronizzare dal neoassunto

**Esito atteso.** «errore "file di scambio alterato o incompleto"; nessun dato cambiato»

**Osservato.** [D5.txt](evidenze/D5.txt), [D5.png](evidenze/D5.png) | [D5.txt](evidenze/D5.txt), [D5.png](evidenze/D5.png)

### E3-bis — NON SUPERATA

**Azione del protocollo.** Neoassunto: provare a inserire giorni per un mese fuori dall'anno scolastico (es. settembre dell'anno dopo)

**Esito atteso.** «rifiutato: "non appartiene all'anno scolastico"»

**Osservato.** [E3-bis.png](evidenze/E3-bis.png), [E3-bis.txt](evidenze/E3-bis.txt) | [E3-bis.png](evidenze/E3-bis.png), [E3-bis.txt](evidenze/E3-bis.txt)

### G7 — PARZIALE

**Azione del protocollo.** Servizio Ollama: indirizzo `http://192.168.1.10:11434`

**Esito atteso.** «rifiutato: "indica un indirizzo sul tuo computer"»

**Osservato.** [G7.png](evidenze/G7.png), [G7.txt](evidenze/G7.txt) | [G7.png](evidenze/G7.png), [G7.txt](evidenze/G7.txt)

### H9 — PARZIALE

**Azione del protocollo.** (audit giro 4) Due schede del browser sullo stesso programma: in una registrare un mese, nell'altra subito dopo cambiare l'anno

**Esito atteso.** «una delle due operazioni è rifiutata con messaggio; nessun dato incoerente (backup scaricato e ripristinato su un'installazione vuota senza errori)»

**Osservato.** [H9.png](evidenze/H9.png), [H9.txt](evidenze/H9.txt), [H9_risposta.txt](evidenze/H9_risposta.txt) | [H9.png](evidenze/H9.png), [H9.txt](evidenze/H9.txt), [H9_risposta.txt](evidenze/H9_risposta.txt)

### H12 — NON SUPERATA

**Azione del protocollo.** (audit giro 6) Caricare un Word con intestazione, piè di pagina, una tabella dentro una cella e una casella di testo; in Assistente → Prepara messaggio scegliere quel documento

**Esito atteso.** «la copertura dice «testo estratto da corpo, tabelle, caselle di testo, intestazioni e piè di pagina … note e commenti esclusi»; nel messaggio preparato compaiono anche il testo dell'intestazione, del piè di pagina, della tabella interna e della casella»

**Osservato.** [H12.png](evidenze/H12.png), [H12.txt](evidenze/H12.txt), [H12_messaggio.txt](evidenze/H12_messaggio.txt) | [H12.png](evidenze/H12.png), [H12.txt](evidenze/H12.txt), [H12_messaggio.txt](evidenze/H12_messaggio.txt)

### H13 — NON SUPERATA

**Azione del protocollo.** (audit giro 6) Caricare dal browser un file chiamato «Circolare n. 12 – attività.txt»

**Esito atteso.** «in Documenti il nome mostrato è esattamente «Circolare n. 12 – attività.txt»»

**Osservato.** [H13.png](evidenze/H13.png), [H13.txt](evidenze/H13.txt) | [H13.png](evidenze/H13.png), [H13.txt](evidenze/H13.txt)

### H17 — NON SUPERATA

**Azione del protocollo.** (audit giro 7) Ponte: incollare una risposta in cui una citazione è fatta solo di trattini («----------») e approvare la proposta

**Esito atteso.** ««Citazione NON trovata»; il compito approvato ha nella fonte «[citazione non verificata]»»

**Osservato.** [H17.png](evidenze/H17.png), [H17.txt](evidenze/H17.txt), [H17_proposta.txt](evidenze/H17_proposta.txt), [H17_proposta.png](evidenze/H17_proposta.png), [ponte_H17.txt](evidenze/ponte_H17.txt) | [H17.png](evidenze/H17.png), [H17.txt](evidenze/H17.txt), [H17_proposta.txt](evidenze/H17_proposta.txt), [H17_proposta.png](evidenze/H17_proposta.png), [ponte_H17.txt](evidenze/ponte_H17.txt)

### H22 — NON SUPERATA

**Azione del protocollo.** (audit giro 27) Con due punti aperti: scrivere la risposta al primo senza chiuderlo, poi aggiungere un nuovo punto

**Esito atteso.** «il nuovo punto risulta aggiunto (messaggio «Salvataggio completato…»), il modulo si svuota, la risposta al primo punto è ancora scritta»

**Osservato.** [H22.png](evidenze/H22.png), [H22.txt](evidenze/H22.txt) | [H22.png](evidenze/H22.png), [H22.txt](evidenze/H22.txt)

### H26 — PARZIALE

**Azione del protocollo.** (audit giro 31) Assistente con chiave salvata: scrivere una nuova chiave, premere «Salva la chiave» e subito «Elimina la chiave»

**Esito atteso.** «durante il salvataggio «Elimina la chiave» è grigio; dopo, la chiave risulta salvata»

**Osservato.** [H26.png](evidenze/H26.png), [H26_in_corso.txt](evidenze/H26_in_corso.txt), [H26_in_corso.png](evidenze/H26_in_corso.png), [prima_H26.txt](evidenze/prima_H26.txt) | [H26.png](evidenze/H26.png), [H26_in_corso.txt](evidenze/H26_in_corso.txt), [H26_in_corso.png](evidenze/H26_in_corso.png), [prima_H26.txt](evidenze/prima_H26.txt)

### H30 — PARZIALE

**Azione del protocollo.** (audit giro 38) Primo avvio, passo 5, checklist completa: «Segna non disponibile» su una voce facoltativa e subito «Concludi»

**Esito atteso.** «finché la conclusione è in corso «Concludi», «Indietro» e le voci restano grigi con il motivo; si arriva allo Scadenzario una volta sola»

**Osservato.** [H30.png](evidenze/H30.png), [H30_facoltativo.png](evidenze/H30_facoltativo.png) | [H30.png](evidenze/H30.png), [H30_facoltativo.png](evidenze/H30_facoltativo.png)

### K5 — PARZIALE

**Azione del protocollo.** A programma chiuso, sostituire la cartella `documenti` della cartella dei dati con un file omonimo; avviare

**Esito atteso.** «messaggio d'avvio che dice «al posto della sottocartella «documenti» c'è un file»; nessun errore tecnico grezzo (G69-02, G71-02)»

**Osservato.** [K5.txt](evidenze/K5.txt) | [K5.txt](evidenze/K5.txt)

## Che cosa NON è stato provato

- I dettagli delle prove parziali indicano le parti rimaste senza verifica.
- Le righe di livello C e la colonna macOS restano aperte.
- La ripresa usa gli esiti delle righe A1–H16 già registrati in JSONL. Per le righe con più osservazioni è riportato l’ultimo esito documentato. Le due ripetizioni hanno un conteggio a parte.
- Playwright ha usato Edge in modalità headless. Le prove H23–H30 sulle operazioni in corso hanno ritardato richieste locali quando necessario. Il blocco degli appunti in H20 è stato riprodotto facendo fallire `navigator.clipboard.writeText` e la copia alternativa `document.execCommand`. I clic Playwright non attestano la percezione di un utente.
- K2 ha rilevato prima della rimozione la stessa voce OpenAI fittizia creata in K1, con assenza verificata prima di K1. I controlli delle voci hanno registrato solo presenza o assenza.
- H26 ha verificato la concorrenza reinserendo lo stesso valore fittizio di prova. In K5 la cartella è stata ripristinata e il programma è ripartito, ma il testo del messaggio di avvio è rimasto senza evidenza.

## File di prova

PDF testuali generati con ReportLab. Vuoto con `pypdf.PdfWriter` senza pagine. Scansione composta da un’immagine Pillow. Documenti Word costruiti con python-docx, inclusi tabella annidata, intestazione, piè di pagina, casella di testo OOXML e commento. Circolare scritta in UTF-8. [Script](temporanei/genera_campioni.py) · [Output della generazione](evidenze/file_prova.txt)

| File | SHA-256 |
|---|---|
| Circolare n. 12 – attività.txt | `c33b1530bc12a5d3f0353a6f857c8fc9f6e329e471f22621e6709d2e76c4d474` |
| Completo.docx | `709aba7a8a043467100dc63ee8907c7bb71c3e50ac20e2bf3327704c9fbb2f4b` |
| Decreto.pdf | `61bebd6ed198d081760556ce24e2f98a819da30a23163cb7fc90bca916fa3c0f` |
| PTOF.pdf | `04b1bbb980a0ad165092ddeda45abe15fa999986f873f47f2e27ea1a52ef2512` |
| Scansione.pdf | `0561b7bfa39586ed186f658928493ca1ae6e24a5f334d4b2b1fa1666f4ad2ab6` |
| Tabella.docx | `b6269a1669e40ccddb760e8b8bae81fc8b77a46a5cbc2ea841c9541d2ccfd88c` |
| Vuoto.pdf | `c1770c29539e4267a02e8d2257ff36d606f3e72701f923c90ef73fb2b6058b9d` |

## Evidenze e decisioni

[Registro JSONL](evidenze/risultati.jsonl) · [Limiti e bivi](BLOCCHI.md)

## Ripetizioni del 6/12 sul run 47641097067

L’istanza precedente in `dati_tutor` è stata chiusa da Impostazioni. Il registro conferma «Arresto regolare» e la porta rifiuta la connessione. Il protocollo è stato riletto sul ramo `sviluppo` aggiornato al commit `943409f20f18840471dc3e019f47dfd402877f6b`. [Evidenza chiusura](evidenze/chiusura_dati_tutor_752b7c3.txt)

L’artefatto Windows del commit `752b7c3e04795d0d28222ac50ed3a57f8d60be6b` è in `bin/run47641097067/`. Lo SHA-256 atteso e quello calcolato con certutil coincidono: `255830f0f6c17c3f6673744e999b13a7350fa5ea1efc247fb348e4bf40c88709`. [Verifica dell’artefatto](evidenze/artefatto_752b7c3.txt)

| Riga | Esito | Osservato | Evidenza |
|---|---|---|---|
| H9 (752b7c3) | NON ESEGUITA | [WinError 4551] Un criterio di controllo dell'applicazione ha bloccato il file | [H9_752b7c3.txt](evidenze/H9_752b7c3.txt) |
| C5 (752b7c3) | NON ESEGUITA | [WinError 4551] Un criterio di controllo dell'applicazione ha bloccato il file | [C5_752b7c3.txt](evidenze/C5_752b7c3.txt) |
| H27 (752b7c3) | NON ESEGUITA | [WinError 4551] Un criterio di controllo dell'applicazione ha bloccato il file | [H27_752b7c3.txt](evidenze/H27_752b7c3.txt) |

### Che cosa NON è stato provato

Il criterio Windows Code Integrity ha bloccato l’avvio dell’eseguibile prima della comparsa dell’interfaccia. Gli eventi 3033 e 3077 indicano il mancato rispetto del livello di firma Enterprise e Get-AuthenticodeSignature ha restituito `NotSigned`. Le tre cartelle dati sono rimaste vuote. Per H9 restano senza verifica il cambio d’anno fra due schede, le due registrazioni e il ripristino del backup. Per C5 e H27 restano senza verifica i filtri e lo stato del selettore durante il salvataggio. L’errore di avvio è documentato come testo per ciascuna riga.

Controllo finale del portachiavi TutorProva `{'openai': False, 'anthropic': False, 'gemini': False}`. Righe TutorProva da `cmdkey /list`: `[]`. [Output](evidenze/portachiavi_finale_752b7c3.txt)

## Ripetizioni dai sorgenti del 6/12

Il ramo `sviluppo` è stato aggiornato a `71261c6decc4b155b905ecdeed7cdce5fc2949de`. Il comando `git diff --stat 752b7c3 HEAD -- tutorprova` ha restituito un output vuoto prima e dopo le prove. Anche lo stato della cartella `tutorprova` risultava pulito. [Verifica sorgenti](evidenze/sorgenti_752b7c3.txt)

Le dipendenze di `requirements.txt` sono state installate nel venv di collaudo con `python -m pip`. Ogni avvio è stato eseguito dalla copia locale del repository con `venv\Scripts\python.exe -m tutorprova --dati <cartella nuova> --senza-browser`. Per H9 è stata usata un’ulteriore cartella vuota per il ripristino. [Output installazione](evidenze/dipendenze_sorgenti.txt)

| Riga | Esito | Osservato | Evidenza |
|---|---|---|---|
| H9 (sorgenti 752b7c3) | SUPERATA | Anno cambiato nella prima scheda tramite API documentata (HTTP 200). Seconda scheda senza ricarica. Rifiuto: ["La data dell'attività deve essere nell'anno scolastico 2027/28 del percorso (dal 1° settembre 2027 al 31 agosto 2028)."]. Backup ripristinato in archivio vuoto, attività presenti: [('2027-10-15', 'H9 ore in anno')]. | [H9_due_schede_sorgenti.png](evidenze/H9_due_schede_sorgenti.png) · [H9_due_schede_sorgenti.txt](evidenze/H9_due_schede_sorgenti.txt) · [H9_rifiuto_sorgenti.png](evidenze/H9_rifiuto_sorgenti.png) · [H9_rifiuto_sorgenti.txt](evidenze/H9_rifiuto_sorgenti.txt) · [H9_registrazione_sorgenti.png](evidenze/H9_registrazione_sorgenti.png) · [H9_registrazione_sorgenti.txt](evidenze/H9_registrazione_sorgenti.txt) · [H9_sorgenti.png](evidenze/H9_sorgenti.png) · [H9_sorgenti.txt](evidenze/H9_sorgenti.txt) · [H9_sorgenti_avvio.txt](evidenze/H9_sorgenti_avvio.txt) · [H9_ripristino_sorgenti_avvio.txt](evidenze/H9_ripristino_sorgenti_avvio.txt) |
| C5 (sorgenti 752b7c3) | SUPERATA | Totale 25. «Solo quelli che aggiorno io»: 11, ruoli {'Scuola': 4, 'Entrambi': 3, 'Tutor': 4}. Aggiungendo «Da fare»: 10, attesi 10. Compito marcato Fatto escluso: True. | [C5_solo_miei_sorgenti.png](evidenze/C5_solo_miei_sorgenti.png) · [C5_solo_miei_sorgenti.txt](evidenze/C5_solo_miei_sorgenti.txt) · [C5_sorgenti.png](evidenze/C5_sorgenti.png) · [C5_sorgenti.txt](evidenze/C5_sorgenti.txt) · [C5_sorgenti_avvio.txt](evidenze/C5_sorgenti_avvio.txt) |
| H27 (sorgenti 752b7c3) | SUPERATA | Filtro «Solo quelli che aggiorno io» attivo durante il salvataggio. Richiesta trattenuta True, selettore disabilitato True, messaggio «Salvataggio dello stato in corso…» presente: True. Selettore riabilitato, valore in_corso. | [H27_sorgenti.png](evidenze/H27_sorgenti.png) · [H27_sorgenti.txt](evidenze/H27_sorgenti.txt) · [H27_salvato_sorgenti.png](evidenze/H27_salvato_sorgenti.png) · [H27_salvato_sorgenti.txt](evidenze/H27_salvato_sorgenti.txt) · [H27_sorgenti_avvio.txt](evidenze/H27_sorgenti_avvio.txt) |

### Che cosa NON è stato provato

L’eseguibile Windows compilato del commit `752b7c3` non è stato provato. Queste tre ripetizioni riguardano il programma avviato dai sorgenti. In H9 il cambio dell’anno è stato eseguito dalla prima scheda tramite l’API documentata. In H27 Playwright ha trattenuto brevemente la richiesta locale di salvataggio per documentare lo stato del selettore. Edge è stato eseguito in modalità headless.

Controllo finale del portachiavi TutorProva `{'openai': False, 'anthropic': False, 'gemini': False}`. Righe TutorProva da `cmdkey /list`: `[]`. [Output](evidenze/portachiavi_finale_sorgenti.txt)
