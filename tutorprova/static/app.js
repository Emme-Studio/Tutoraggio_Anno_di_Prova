"use strict";
/* Interfaccia del programma (nome in tutorprova/__init__.py, APP_NAME). Nessuna libreria esterna, nessun CDN (il programma lavora offline).
   Le regole (chi può cambiare cosa) le decide il server: qui si mostrano solo i flag che manda
   (puo_cambiare_stato/motivo_stato, puo_modificare/motivo_modifica ...). */

const S = {
  stato: null, pid: null, vista: "scadenzario",
  filtri: { miei: false, dafare: false, fase: "" },
  syncPer: Object.create(null), forzaWizard: false, wizard: { passo: 1, modalita: null },
};
let timerSync = null;

// ------------------------------------------------------------------ utilità

// "1 pagina su 1", "3 pagine su 43"

function h(tag, attrs, ...figli) {
  const e = document.createElement(tag);
  let valore;
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v === null || v === undefined || v === false) continue;
    if (k === "class") e.className = v;
    else if (k.startsWith("on")) e.addEventListener(k.slice(2), v);
    else if (k === "value") valore = v;
    else if (v === true) e.setAttribute(k, "");
    else e.setAttribute(k, v);
  }
  for (const f of figli.flat(Infinity)) {
    if (f === null || f === undefined || f === false) continue;
    e.append(f.nodeType ? f : document.createTextNode(String(f)));
  }
  if (valore !== undefined) e.value = valore;
  return e;
}

class ErroreApi extends Error {}

// G26-02 (audit giro 26): una stessa operazione di scrittura (stesso metodo, indirizzo e contenuto) già in corso non
// parte una seconda volta: un doppio clic o un doppio invio di un modulo riceve la risposta della prima richiesta e non
// crea un secondo dato. Finita la prima, la stessa operazione si può ripetere (due attività uguali sono legittime).
// G27-01/G27-04 (audit giro 27): un file conta per identità (lo stesso oggetto scelto), non per nome, dimensione e
// data; una richiesta senza contenuto (sincronizzazione, conclusione dell'avvio) non si accorpa mai: il suo significato
// dipende dallo stato del momento.
const richiesteInCorso = new Map();
const identitaFile = new WeakMap();
let ultimoFile = 0;

function idFile(file) {
  if (!identitaFile.has(file)) identitaFile.set(file, ++ultimoFile);
  return identitaFile.get(file);
}

function chiaveRichiesta(metodo, url, corpo) {
  if (metodo === "GET" || corpo === undefined) return null;
  const contenuto = corpo instanceof FormData
    ? JSON.stringify([...corpo.entries()].map(([k, v]) => [k, v instanceof File ? ["file", idFile(v)] : v]))
    : JSON.stringify(corpo);
  return `${metodo} ${url} ${contenuto}`;
}

function api(metodo, url, corpo) {
  const chiave = chiaveRichiesta(metodo, url, corpo);
  if (chiave !== null && richiesteInCorso.has(chiave)) return richiesteInCorso.get(chiave);
  const promessa = apiDiretta(metodo, url, corpo);
  if (chiave !== null) {
    richiesteInCorso.set(chiave, promessa);
    promessa.finally(() => richiesteInCorso.delete(chiave)).catch(() => {});
  }
  return promessa;
}

async function apiDiretta(metodo, url, corpo) {
  const opz = { method: metodo, headers: { "X-TutorProva": "1" } };
  if (corpo instanceof FormData) opz.body = corpo;
  else if (corpo !== undefined) { opz.headers["Content-Type"] = "application/json"; opz.body = JSON.stringify(corpo); }
  let r;
  try { r = await fetch(url, opz); }
  catch (e) { throw new ErroreApi("Il programma non risponde. Se l'hai chiuso, riaprilo e ricarica questa pagina."); }
  let dati = null;
  try { dati = await r.json(); } catch (e) { /* risposta non JSON */ }
  if (!r.ok) throw new ErroreApi((dati && dati.errore) || `Errore ${r.status} dal programma.`);
  return dati;
}

// G61-02 (audit giro 61): lo stato della chiave distingue «assente» da «non verificabile»; se il portachiavi non si può
// leggere, una chiave salvata prima può esserci, quindi lo si dice e si offre comunque «Elimina la chiave»
function statoPortachiavi(chiaviPresenti, servizio) {
  return (chiaviPresenti.stato_portachiavi || {})[servizio] || "non_verificabile";
}
function mostraEliminaChiave(chiaviPresenti, servizio) {
  const stato = statoPortachiavi(chiaviPresenti, servizio);
  return Boolean(chiaviPresenti[servizio]) || stato !== "assente";
}
function statoChiave(chiaviPresenti, servizio) {
  const stato = statoPortachiavi(chiaviPresenti, servizio);
  const sessione = Boolean((chiaviPresenti.solo_sessione || {})[servizio]);
  const righe = [];
  if (sessione) righe.push(h("p", {}, h("span", { class: "avviso" }, "Una chiave è in uso solo per questa sessione (non viene mai mostrata): sparirà alla chiusura del programma.")));
  else if (stato === "presente" && chiaviPresenti[servizio]) righe.push(h("p", {}, h("span", { class: "ok-testo" }, "Una chiave è salvata (non viene mai mostrata).")));
  // G68-01 (audit giro 68): una voce è salvata nel portachiavi ma il programma non la può usare (vuota o dietro un
  // portachiavi che non si legge): lo si dice e si offre l'eliminazione
  else if (stato === "presente") righe.push(h("p", { class: "avviso" }, "Nel portachiavi del sistema c'è una voce salvata per questo servizio che il programma non riesce a usare: eliminala e salva di nuovo la chiave."));
  else if (stato === "assente") righe.push(h("p", {}, "Nessuna chiave salvata."));
  else righe.push(h("p", {}, "Non è possibile verificare se una chiave è salvata: il portachiavi del sistema non è raggiungibile o non è sicuro."));
  if (stato === "non_verificabile") righe.push(h("p", { class: "avviso" }, "Una chiave salvata in precedenza potrebbe essere ancora nel portachiavi e tornare attiva quando sarà di nuovo disponibile. Controlla in Gestione credenziali (Windows) o Accesso Portachiavi (Mac)."));
  // G69-01 (audit giro 69): «tornerà attiva» solo se la voce salvata è utilizzabile; altrimenti si dice che non lo è
  else if (sessione && stato === "presente" && (chiaviPresenti.salvata_utilizzabile || {})[servizio]) righe.push(h("p", { class: "avviso" }, "Nel portachiavi del sistema c'è anche una chiave salvata in precedenza: tornerà attiva alla chiusura del programma."));
  else if (sessione && stato === "presente") righe.push(h("p", { class: "avviso" }, "Nel portachiavi del sistema c'è anche una voce salvata in precedenza che il programma non riesce a usare: eliminala, poi salva di nuovo la chiave se vuoi conservarla."));
  return righe;
}

function avvisa(testo, tipo) {
  const box = document.getElementById("messaggi");
  const m = h("div", { class: "msg " + (tipo || "ok"), role: tipo === "errore" ? "alert" : null }, testo);
  box.append(m);
  setTimeout(() => m.remove(), tipo === "errore" ? 12000 : 5000);
}

// G5-07 (audit giro 5): il messaggio transitorio distingue la sincronizzazione parziale da quella completa
function testoSospesi(n) { return n === 1 ? "1 aggiornamento del collega è in sospeso" : `${n} aggiornamenti del collega sono in sospeso`; }
// G6-06 (audit giro 6): una sola interpretazione dell'esito per il dettaglio della Condivisione
function esitoSincronizzazione(u) {
  if (!u.ok) return "NON riuscita";
  if (u.esito === "assente") return "in attesa del file del collega";
  if (u.esito === "parziale") return `parziale: ${testoSospesi(u.sospesi || 0)}`;
  if (u.esito === "applicato") return "completata";
  return "esito non determinato";
}
function avvisaSync(r) {
  if (r.esito === "assente") avvisa(r.messaggio);
  else if (r.esito === "parziale") avvisa(`Sincronizzazione parziale: ${testoSospesi(r.sospesi)} (motivi qui sotto). ${r.inseriti} nuovi, ${r.aggiornati} aggiornati.`, "avviso");
  else avvisa(`Sincronizzato: ${r.inseriti} nuovi, ${r.aggiornati} aggiornati.`);
}

// G42-02 (audit giro 42), stessa forma: una quantità positiva non si mostra mai «0»
function fmt(n) { if (n > 0 && n < 0.01) return "meno di 0,01"; return String(Math.round(n * 100) / 100).replace(".", ","); }  // G43-02
// G44-02 (audit giro 44): una singola attività si mostra al millesimo (11,999 non diventa «12» accanto a un contatore
// che dice che la soglia non è raggiunta)
// G45-02 (audit giro 45): senza un secondo arrotondamento, la durata come è stata registrata (11,9999 resta 11,9999)
function fmtOre(n) { if (n > 0 && n < 0.001) return "meno di 0,001"; return String(n).replace(".", ","); }
function fmtData(iso) { return iso ? iso.split("-").reverse().join("/") : ""; }
function fmtOra(iso) { if (!iso) return ""; const d = new Date(iso); return isNaN(d) ? iso : d.toLocaleString("it-IT"); }
function ruolo() { return S.stato.profilo.ruolo; }
function percorso() { return S.stato.percorsi.find(p => p.id === S.pid) || null; }
const NOME_RUOLO = { tutor: "Tutor", neoassunto: "Neoassunto", entrambi: "Entrambi", scuola: "Scuola" };
const NOME_STATO = { da_fare: "Da fare", in_corso: "In corso", fatto: "Fatto", non_applicabile: "Non applicabile" };
const NOME_CATEGORIA = { incontri: "Incontri propedeutici e di restituzione finale", laboratori: "Laboratori formativi", peer_to_peer: "Peer to peer", online: "Formazione online" };
const NATURA = {
  documento: ["letta in un documento", "Questa data è scritta in un documento che hai caricato (vedi Fonte)."],
  norma: ["dalla norma", "Questa data deriva direttamente dal DM 226/2022."],
  stimata: ["stimata", "Data calcolata dal programma con una regola prudente (vedi Fonte): non è scritta in nessun documento. Se la scuola ne indica una, quella prevale."],
  utente: ["inserita a mano", "Data inserita da una persona, non verificata su un documento."],
  nessuna: ["non indicata", "Nessuna data indicata nei documenti: il programma non ne inventa."],
};

async function carica(fn) {
  try { return await fn(); } catch (e) { avvisa(e.message, "errore"); return undefined; }
}

// G2-12 (audit giro 2): il pulsante nativo del file mostra testi nella lingua del browser ("Choose File"):
// pulsante e stato in italiano, l'input resta accessibile da tastiera e da lettore di schermo.
function sceltaFile(input) {
  input.classList.add("file-nascosto");
  const stato = h("span", { class: "piccolo stato-file" }, "Nessun file scelto");
  input.addEventListener("change", () => { stato.textContent = input.files.length ? input.files[0].name : "Nessun file scelto"; });
  return h("span", { class: "scelta-file" }, input,
    h("button", { type: "button", class: "secondario", tabindex: "-1", onclick: ev => { ev.preventDefault(); input.click(); } }, "Scegli il file…"), " ", stato);
}

// G3-10 (audit giro 3): il campo data nativo del browser mostra il formato nella lingua del browser
// (anche "dd/mm/yyyy"); qui la data si scrive sempre come gg/mm/aaaa e si converte in AAAA-MM-GG.
const RE_DATA_IT = /^(\d{1,2})\/(\d{1,2})\/(\d{4})$/;
function itDaIso(iso) { return iso ? `${iso.slice(8, 10)}/${iso.slice(5, 7)}/${iso.slice(0, 4)}` : ""; }
function isoDaIt(testo) {
  const t = (testo || "").trim();
  if (!t) return "";
  const m = RE_DATA_IT.exec(t);
  const errore = new Error(`Data «${t}» non valida: scrivila come gg/mm/aaaa, per esempio 31/10/2026.`);
  if (!m) throw errore;
  const [g, me, a] = [Number(m[1]), Number(m[2]), Number(m[3])];
  // G12-04 (audit giro 12): Date.UTC legge gli anni 0–99 come 1900–1999; setUTCFullYear no. Anno sempre a 4 cifre,
  // come il dominio (AAAA-MM-GG, anni da 0001 a 9999).
  if (a < 1 || a > 9999) throw errore;
  const d = new Date(0);
  d.setUTCFullYear(a, me - 1, g);
  if (d.getUTCFullYear() !== a || d.getUTCMonth() !== me - 1 || d.getUTCDate() !== g) throw errore;
  return `${String(a).padStart(4, "0")}-${String(me).padStart(2, "0")}-${String(g).padStart(2, "0")}`;
}
function campoData(iso) {
  const el = h("input", { type: "text", inputmode: "numeric", placeholder: "gg/mm/aaaa", autocomplete: "off", value: itDaIso(iso || "") });
  Object.defineProperty(el, "iso", { get() { return isoDaIt(el.value); } });  // lancia un errore leggibile se non valida
  return el;
}

// D-113 (collaudo C, riga G2, 7/12/2026): una scadenza fuori dall'anno scolastico del percorso (1° settembre – 31 agosto,
// stessa regola di dominio.data_nell_anno) si segnala senza bloccarla: un modulo dell'anno prima riusato dalla scuola
// porta date dell'anno sbagliato, e senza avviso entravano in silenzio.
function fuoriAnnoScolastico(iso) {
  const p = percorso();
  if (!p || !iso) return false;
  const a = Number(String(p.anno_scolastico).slice(0, 4));
  return !(iso >= `${a}-09-01` && iso <= `${a + 1}-08-31`);
}
function testoFuoriAnno() {
  return `Data fuori dall'anno scolastico ${percorso().anno_scolastico} del percorso: controlla che il documento sia di quest'anno.`;
}
function avvisoDataFuoriAnno(input) {
  const el = h("span", { class: "avviso piccolo avviso-fuori-anno", role: "status" });
  const aggiorna = () => {
    let iso = null;
    try { iso = input.iso; } catch (_) { iso = null; }  // data incompleta o non valida: nessun avviso finché non è valida
    el.textContent = iso && fuoriAnnoScolastico(iso) ? testoFuoriAnno() : "";
    el.hidden = !el.textContent;
  };
  input.addEventListener("input", aggiorna);
  aggiorna();
  return el;
}

function campo(etichetta, input, nota) {
  return h("label", {}, etichetta, input, nota ? h("span", { class: "piccolo" }, nota) : null);
}

function selezione(opzioni, valore, attrs) {
  const s = h("select", attrs || {}, opzioni.map(([v, t]) => h("option", { value: v }, t)));
  s.value = valore ?? opzioni[0][0];
  return s;
}

function annoCorrente() {
  const d = new Date();
  // G3-13 (audit giro 3): getMonth() conta da 0, quindi 8 = settembre, come la finestra del dominio
  const a = d.getMonth() >= 8 ? d.getFullYear() : d.getFullYear() - 1;
  return `${a}/${String((a + 1) % 100).padStart(2, "0")}`;
}

// ------------------------------------------------------------------ avvio

// G31-02 (audit giro 31): vale la risposta dell'ultima richiesta avviata, non l'ultima arrivata; chi aspetta una
// rilettura superata aspetta anche quella più recente, così trova sempre lo stato aggiornato
let ultimaRicarica = 0;
let promessaRicarica = null;
async function ricarica() {
  const mia = ++ultimaRicarica;
  const promessa = (async () => {
    const stato = await api("GET", "/api/stato");
    if (mia !== ultimaRicarica) return;
    S.stato = stato;
    // G39-01 (audit giro 39): con l'assistente spento non resta nessun messaggio del ponte, qualunque sia la via da cui
    // è stato spento; le preparazioni ancora in corso non lo riportano
    if (!(S.stato.impostazioni || {}).ai_attiva) dimenticaMessaggiPonte();
    if (!S.pid || !percorso()) S.pid = S.stato.percorsi.length ? S.stato.percorsi[0].id : null;
  })();
  promessaRicarica = promessa;
  await promessa;
  for (let attesa = promessaRicarica; attesa !== promessa; attesa = promessaRicarica) {
    await attesa.catch(() => {});
    if (attesa === promessaRicarica) break;
  }
}

async function inizio() {
  const radice = document.getElementById("app");
  try { await ricarica(); }
  catch (e) { radice.replaceChildren(h("p", { class: "errore", role: "alert" }, e.message)); return; }
  disegna();
  avviaSync();
}

function inWizard() {
  if (!S.stato.profilo) return true;
  if (S.forzaWizard) return true;
  if (!S.stato.percorsi.length) return true;
  const p = percorso();
  return !!p && !p.avvio_completato;
}

function disegna() {
  const radice = document.getElementById("app");
  document.title = S.stato.app;
  if (inWizard()) {
    // il passo del wizard dipende da cosa esiste già (così un riavvio riprende da dove si era)
    if (!S.stato.profilo) S.wizard.passo = 1;
    else if (!S.forzaWizard && !S.stato.percorsi.length && S.wizard.passo < 2) S.wizard.passo = 2;
    else if (!S.forzaWizard && S.stato.percorsi.length && percorso() && !percorso().avvio_completato && S.wizard.passo < 3) S.wizard.passo = 5;
    radice.replaceChildren(vistaWizard());
    return;
  }
  radice.replaceChildren(testata(), menu(), h("main", { id: "contenuto", tabindex: "-1" }));
  mostraVista();
}

let generazioneVista = 0;  // G24-01

// G26-03 (audit giro 26), G27-02 (audit giro 27): ogni campo modificabile della vista aperta (anche fuori da un
// modulo, come la risposta a un punto aperto) la segna come «in compilazione»; sono esclusi solo i controlli marcati
// `data-non-bozza` (filtri, stato di un compito, che si salva subito)
let revisioneBozza = 0;
const campiModificati = new Set();  // campi della vista aperta modificati dall'utente e non ancora salvati

function segnaBozza() {
  const main = document.getElementById("contenuto");
  if (!main) return;
  for (const el of [...campiModificati]) if (!main.contains(el)) campiModificati.delete(el);
  if (campiModificati.size) main.dataset.bozza = "1"; else delete main.dataset.bozza;
}

document.addEventListener("input", ev => {
  const main = document.getElementById("contenuto");
  if (main && ev.target instanceof Element && main.contains(ev.target) && ev.target.matches("input, textarea, select")
      && !ev.target.closest("[data-non-bozza]")) {
    campiModificati.add(ev.target);
    revisioneBozza++;
    segnaBozza();
  }
});

// G27-03 (audit giro 27): una scrittura ha un «ambito» (il modulo o la scheda che salva). Alla risposta la vista si
// ricostruisce solo se è ancora quella da cui la scrittura è partita (stessa generazione, stesso percorso), se dopo il
// clic l'utente non ha scritto nulla e se non ci sono campi modificati fuori dall'ambito salvato. Altrimenti la vista
// non si tocca: si avvisa, e il modulo appena salvato si svuota perché non venga inviato una seconda volta.
function contestoScrittura(ambito) {
  return { generazione: generazioneVista, pid: S.pid, vista: S.vista, revisione: revisioneBozza, ambito: ambito || null };
}

// G28-01/02/03 (audit giro 28): mentre una scrittura è in corso, i campi che essa consuma (e i suoi pulsanti) sono
// disabilitati: nessuna risposta può così cancellare o sostituire un testo scritto dopo il clic. Alla fine tornano come
// erano (se la scrittura ha sostituito la scheda, quelli vecchi non sono più nella pagina e non importa)
// G29-01/02/03 (audit giro 29): il blocco copre l'intera operazione (scrittura, rilettura e ridisegno), non solo la
// richiesta di scrittura: `fn` deve contenere tutto ciò che può sostituire i campi bloccati.
// G29-06 (audit giro 29, criterio F3): mentre i controlli sono disabilitati, accanto compare il motivo.
// G32-01/02 (audit giro 32): un'operazione può avere una chiave logica (la risorsa che modifica: lo stato di un
// compito, le impostazioni dell'assistente, una proposta…). Finché è in corso, ogni controllo legato alla stessa
// chiave con `legaControllo` è disabilitato, anche se nasce dopo, in un ridisegno (filtri, sincronizzazione, nuova
// lettura): il blocco appartiene all'operazione, non al singolo elemento della pagina. Una seconda operazione sulla
// stessa chiave non parte finché la prima non è finita: l'ultima scelta dell'utente non può essere superata da una
// precedente arrivata in ritardo.
// G33-01/02 (audit giro 33): i controlli legati non stanno in un registro (che perdeva gli elementi non ancora
// inseriti nella pagina) ma portano la chiave nell'attributo `data-chiave-op`: all'avvio di un'operazione si cercano
// nella pagina; quelli creati mentre l'operazione è in corso nascono disabilitati. Legare un controllo non lo sposta
// mai: il motivo del blocco si aggiunge accanto (`legato`) o in testa alla vista (`legaVista`).
const operazioniAttive = new Map();     // chiave -> { bloccati: Set(controllo), testo, motivi }
const TESTO_BLOCCO = "Salvataggio in corso: i campi si riattivano appena è finito.";

function motivoBlocco(testo) {
  return h("p", { class: "piccolo stato-blocco", role: "status" }, testo);
}

// G37-02, la classe (§4.2): due blocchi diversi sullo stesso controllo (per esempio l'importazione del ponte e la
// preparazione, o «Concludi» e il salvataggio di una voce) non si restituiscono a vicenda uno stato intermedio. Ogni
// controllo conta i blocchi che lo tengono fermo e torna come era prima del primo solo quando finisce l'ultimo.
const blocchiAttivi = new Map();        // controllo -> { n, prima }

function blocca(e) {
  const b = blocchiAttivi.get(e);
  if (b) b.n++; else blocchiAttivi.set(e, { n: 1, prima: e.disabled });
  e.disabled = true;
}

function sblocca(e) {
  const b = blocchiAttivi.get(e);
  if (!b) return;
  if (--b.n === 0) { blocchiAttivi.delete(e); e.disabled = b.prima; }
}

// G38-02 (audit giro 38): chi decide se un controllo è attivo (per esempio «Concludi», attivo solo a checklist
// completa) non scavalca un blocco in corso: mentre il controllo è bloccato si aggiorna lo stato a cui tornerà
function impostaDisabilitato(e, valore) {
  const b = blocchiAttivi.get(e);
  if (b) b.prima = valore; else e.disabled = valore;
}

// G38-02: un controllo può portare più chiavi (per esempio la voce della checklist e la conclusione del primo avvio),
// separate da spazi nell'attributo
function controlliLegati(chiave) {
  return [...document.querySelectorAll(`[data-chiave-op~="${CSS.escape(chiave)}"]`)];
}

function legaControllo(chiave, el) {
  const chiavi = (el.dataset.chiaveOp || "").split(" ").filter(Boolean);
  if (!chiavi.includes(chiave)) el.dataset.chiaveOp = [...chiavi, chiave].join(" ");
  const op = operazioniAttive.get(chiave);
  if (op && !op.bloccati.has(el)) { op.bloccati.add(el); blocca(el); }
  return el;
}

// Lega un controllo da inserire nella pagina: restituisce il controllo, più il motivo se l'operazione è in corso
function legato(chiave, el) {
  legaControllo(chiave, el);
  const op = operazioniAttive.get(chiave);
  if (!op) return el;
  const motivo = motivoBlocco(op.testo);
  op.motivi.push(motivo);
  if (el.tagName === "FIELDSET") { el.append(motivo); return el; }
  return [el, motivo];
}

// Lega i controlli di una vista già costruita, lasciandoli dove sono; se l'operazione è in corso il motivo va in testa
function legaVista(chiave, radice) {
  radice.querySelectorAll("input, button, select, textarea").forEach(e => legaControllo(chiave, e));
  const op = operazioniAttive.get(chiave);
  if (op) { const m = motivoBlocco(op.testo); op.motivi.push(m); radice.prepend(m); }
  return radice;
}

function operazioneInCorso(chiave) {
  return operazioniAttive.has(chiave);
}

async function bloccaDurante(elementi, fn, testo = TESTO_BLOCCO, chiave = null) {
  if (chiave !== null && operazioneInCorso(chiave)) {  // G33-01: rifiuto esplicito, non silenzioso
    avvisa(chiave.startsWith("assistente:")
      ? "Una richiesta all'assistente è ancora in corso: attendi che finisca e riprova."
      : "Un salvataggio sulla stessa voce è ancora in corso: attendi che finisca e riprova.", "errore");
    return undefined;
  }
  const el = elementi.filter(Boolean);
  const motivo = motivoBlocco(testo);
  if (el.length && el[el.length - 1].isConnected) el[el.length - 1].after(motivo);
  const op = { bloccati: new Set(el), testo, motivi: [], generazione: generazioneVista, pid: S.pid, vista: S.vista };
  el.forEach(blocca);
  if (chiave !== null) {
    operazioniAttive.set(chiave, op);
    for (const e of controlliLegati(chiave)) if (!op.bloccati.has(e)) { op.bloccati.add(e); blocca(e); }
  }
  let riuscita = false;  // G35-02 (audit giro 35): la rilettura della vista superata (e il suo messaggio) solo se riuscita
  try { const r = await fn(); riuscita = true; return r; } finally {
    op.bloccati.forEach(sblocca);
    motivo.remove();
    if (chiave !== null) {
      operazioniAttive.delete(chiave);
      op.motivi.forEach(m => m.remove());
      // G34-01: una vista della stessa sezione ricostruita durante l'operazione non torna operativa con i dati letti
      // prima della scrittura
      if (riuscita && generazioneVista !== op.generazione && S.pid === op.pid && S.vista === op.vista) rinfrescaVistaSuperata();
    }
  }
}

// G35-02, stessa forma (§4.2): un errore si scrive nel suo riquadro; se nel frattempo la sezione è stata ridisegnata
// e il riquadro non è più nella pagina, compare anche come avviso: un rifiuto non resta mai invisibile
function mostraErrore(el, testo) {
  el.textContent = testo;
  el.hidden = false;
  if (!el.isConnected) avvisa(testo, "errore");
}

function rinfrescaVistaSuperata() {
  if (!document.getElementById("contenuto")) return;
  if (!campiModificati.size) { mostraVista(); return; }
  avvisa("Salvataggio completato. La sezione era stata ricaricata durante il salvataggio e potrebbe mostrare dati precedenti: riaprila dopo aver salvato quello che stai scrivendo.");
}

// G62-01 (audit giro 62): un'operazione fallita può aver cambiato comunque qualcosa (per esempio il portachiavi ha
// cancellato la chiave e poi non si è potuto rileggerlo): si rilegge la sezione se l'utente non sta scrivendo,
// altrimenti lo si avvisa. Niente «Salvataggio completato»: l'operazione non è riuscita
function rileggiDopoErrore(c) {
  if (!document.getElementById("contenuto") || S.pid !== c.pid || S.vista !== c.vista) return;
  if (revisioneBozza === c.revisione && !campiModificati.size) { mostraVista(); return; }
  avvisa("L'operazione non è riuscita e lo stato potrebbe essere cambiato. Quello che stai scrivendo non è stato toccato: riapri la sezione per vedere lo stato attuale.", "errore");
}

function aggiornaDopoScrittura(c) {
  const stessaVista = generazioneVista === c.generazione && S.pid === c.pid && S.vista === c.vista;
  const nienteDopo = revisioneBozza === c.revisione;
  if (stessaVista && c.ambito && nienteDopo) for (const el of [...campiModificati]) if (c.ambito.contains(el)) campiModificati.delete(el);
  segnaBozza();
  if (stessaVista && nienteDopo && !campiModificati.size) { mostraVista(); return; }
  if (!stessaVista) {
    // G34-01 (audit giro 34): se la stessa sezione è stata ridisegnata durante la scrittura, può mostrare dati letti
    // prima che la scrittura finisse: si rilegge (o, se l'utente sta scrivendo, lo si avvisa)
    if (S.pid === c.pid && S.vista === c.vista) rinfrescaVistaSuperata();
    return;
  }
  if (nienteDopo && c.ambito instanceof HTMLFormElement) c.ambito.reset();
  avvisa("Salvataggio completato. Quello che stai scrivendo non è stato toccato: vedrai il dato aggiornato dopo averlo salvato (o riaprendo la sezione).");
}

function mostraVista() {
  const main = document.getElementById("contenuto");
  if (!main) return;
  document.querySelectorAll("nav.menu button").forEach(b => {
    if (b.dataset.vista === S.vista) b.setAttribute("aria-current", "page"); else b.removeAttribute("aria-current");
  });
  const viste = { scadenzario: vistaScadenzario, ore: vistaOre, giorni: vistaGiorni, documenti: vistaDocumenti,
    punti: vistaPunti, condivisione: vistaCondivisione, assistente: vistaAssistente, impostazioni: vistaImpostazioni };
  // G24-01 (audit giro 24): una vista si mostra solo se, quando arriva, è ancora quella richiesta per lo stesso
  // percorso; una risposta tardiva di una vista o di un percorso precedenti si scarta
  const generazione = ++generazioneVista, pid = S.pid, vista = S.vista;
  const ancoraAttuale = () => generazione === generazioneVista && S.pid === pid && S.vista === vista
    && main === document.getElementById("contenuto");
  main.replaceChildren(h("p", {}, "Caricamento…"));
  delete main.dataset.bozza;  // G26-03: la vista nuova non ha ancora modifiche dell'utente
  campiModificati.clear();
  carica(async () => {
    try {
      const contenuto = await viste[vista]();
      if (ancoraAttuale()) main.replaceChildren(contenuto);
    } catch (e) { if (ancoraAttuale()) throw e; }
  });
}

function testata() {
  const p = S.stato.profilo;
  const sel = S.stato.percorsi.length > 1
    ? campo("Percorso", selezione(S.stato.percorsi.map(x => [x.id, `${x.anno_scolastico} — ${x.nome_neoassunto || "neoassunto"}`]), S.pid,
      { onchange: ev => { S.pid = ev.target.value; disegna(); avviaSync(); } }))
    : null;
  // R04/G2-05: il quarto percorso è ammesso con motivazione, e il limite è per anno: il pulsante resta sempre
  const nuovo = (p.ruolo === "tutor")
    ? h("button", { class: "secondario", onclick: () => { S.forzaWizard = true; S.wizard = { passo: 2, modalita: null }; disegna(); } }, "Nuovo percorso")
    : null;
  return h("header", { class: "testata" },
    h("h1", {}, S.stato.app),
    h("div", { class: "barra" },
      h("span", {}, `${NOME_RUOLO[p.ruolo]}: ${p.nome}`), sel, nuovo,
      h("span", { id: "indicatore-sync", class: "piccolo" }, testoSync())));
}

function menu() {
  const voci = [["scadenzario", "Scadenzario"], ["ore", "Ore"], ["giorni", "Giorni di servizio"], ["documenti", "Documenti"],
    ["punti", "Punti aperti"], ["condivisione", "Condivisione"], ["assistente", "Assistente AI"], ["impostazioni", "Impostazioni"]];
  return h("nav", { class: "menu", "aria-label": "Sezioni" }, voci.map(([id, t]) =>
    h("button", { "data-vista": id, onclick: () => { S.vista = id; mostraVista(); } }, t)));
}

// ------------------------------------------------------------------ sincronizzazione

function testoSync() {
  const p = percorso();
  if (!p || !p.cartella_scambio) return "Condivisione spenta (nessuna cartella di scambio).";
  // G23-02 (audit giro 23): l'esito mostrato è quello del percorso selezionato, mai quello di un altro percorso
  const sync = S.syncPer[p.id];
  if (!sync) return "Condivisione: non ancora sincronizzata.";
  if (!sync.ok) return `Condivisione: NON riuscita alle ${fmtOra(sync.ora)} — ${sync.messaggio}`;
  // G3-11 (audit giro 3, stessa forma nell'intestazione): senza il file del collega non si dice "sincronizzata"
  if (sync.esito === "assente") return `Condivisione: il file del collega non c'è ancora (ultimo controllo alle ${fmtOra(sync.ora)}).`;
  // G4-03 (audit giro 4): un aggiornamento rimasto in sospeso non si annuncia come sincronizzazione riuscita
  if (sync.esito === "parziale") return `Condivisione: parziale alle ${fmtOra(sync.ora)} — alcuni aggiornamenti del collega sono in sospeso (vedi Condivisione).`;
  return `Condivisione: sincronizzata alle ${fmtOra(sync.ora)}.`;
}

function aggiornaIndicatore() {
  const el = document.getElementById("indicatore-sync");
  if (el) el.textContent = testoSync();
}

const richiesteSync = Object.create(null);  // G23-02: numero dell'ultima richiesta per percorso

async function sincronizza(manuale) {
  const p = percorso();
  if (!p || !p.cartella_scambio || !S.stato.profilo) return null;
  // G23-02 (audit giro 23): l'esito si registra per il percorso che ha avviato la richiesta, e solo se è l'ultima
  // richiesta per quel percorso (una risposta tardiva non sovrascrive un esito più recente)
  const pid = p.id;
  const numero = (richiesteSync[pid] || 0) + 1;
  richiesteSync[pid] = numero;
  const ultima = () => richiesteSync[pid] === numero;
  try {
    const r = await api("POST", `/api/percorsi/${pid}/sincronizza`);
    if (ultima()) S.syncPer[pid] = r.ultima;
    aggiornaIndicatore();
    if ((r.inseriti || r.aggiornati) && !manuale && S.pid === pid && ["scadenzario", "ore", "giorni", "punti"].includes(S.vista) && !inWizard()) {
      // G26-03 (audit giro 26): la sincronizzazione automatica non ricostruisce una vista in cui l'utente sta
      // scrivendo (perderebbe ciò che ha digitato): avvisa e aggiorna alla prossima apertura della vista
      segnaBozza();  // G27-02: conta solo i campi modificati ancora presenti nella vista
      const main = document.getElementById("contenuto");
      if (main && main.dataset.bozza === "1") avvisa("Sono arrivati aggiornamenti del collega: li vedrai dopo aver salvato (o riaprendo la sezione). Quello che stai scrivendo non è stato toccato.");
      else mostraVista();
    }
    return r;
  } catch (e) {
    if (ultima()) S.syncPer[pid] = { ok: false, ora: new Date().toISOString(), messaggio: e.message };
    aggiornaIndicatore();
    if (manuale) throw e;
    return null;
  }
}

function avviaSync() {
  clearInterval(timerSync);
  sincronizza(false);
  timerSync = setInterval(() => sincronizza(false), 5 * 60 * 1000);
}

// ------------------------------------------------------------------ primo avvio guidato

const TITOLI_PASSI = ["Ruolo e nome", "Nuovo percorso o ricevuto", "Dati del percorso", "Cartella di scambio", "Documenti della scuola"];

function vistaWizard() {
  const w = S.wizard;
  const passi = h("ol", { class: "passi", "aria-label": "Passi del primo avvio" },
    TITOLI_PASSI.map((t, i) => h("li", { "aria-current": i + 1 === w.passo ? "step" : null }, `${i + 1}. ${t}`)));
  const corpo = [vistaPasso1, vistaPasso2, vistaPasso3, vistaPasso4, vistaPasso5][w.passo - 1]();
  const annulla = (S.forzaWizard && S.stato.percorsi.some(p => p.avvio_completato) && w.passo < 5)
    ? h("p", {}, h("button", { class: "secondario", onclick: () => { S.forzaWizard = false; disegna(); } }, "Annulla e torna allo scadenzario")) : null;
  return h("main", { id: "contenuto" }, h("h1", {}, `${S.stato.app} — primo avvio`), passi, corpo, annulla);
}

function vaiAlPasso(n) { S.wizard.passo = n; disegna(); }

// G48-04 (audit giro 48): un'operazione del primo avvio che alla fine ridisegna la schermata (disegna, vaiAlPasso)
// blocca tutti i controlli della schermata, non solo quelli del proprio riquadro: un campo di un altro riquadro
// lasciato attivo perderebbe ciò che vi si scrive quando arriva la risposta (I13). Il controllo che ha avviato
// l'operazione va per ultimo, così il motivo del blocco compare accanto a lui.
function controlliSchermata(principale) {
  const radice = document.getElementById("contenuto");
  const tutti = radice ? [...radice.querySelectorAll("input, textarea, select, button")] : [];
  return principale ? [...tutti.filter(e => e !== principale), principale] : tutti;
}

function vistaPasso1() {
  const errore = h("p", { class: "errore", role: "alert", hidden: true });
  const nome = h("input", { type: "text", id: "nome", autocomplete: "name" });
  const r1 = h("input", { type: "radio", name: "ruolo", value: "tutor" });
  const r2 = h("input", { type: "radio", name: "ruolo", value: "neoassunto" });
  const form = h("form", { class: "scheda", onsubmit: async ev => {
    ev.preventDefault();
    const scelto = [r1, r2].find(r => r.checked);
    errore.hidden = true;
    if (!scelto) { errore.textContent = "Scegli il tuo ruolo: tutor oppure neoassunto."; errore.hidden = false; return; }
    if (!nome.value.trim()) { errore.textContent = "Scrivi il tuo nome."; errore.hidden = false; return; }
    try { await bloccaDurante(controlliSchermata(ev.currentTarget.querySelector("button[type=submit]")), async () => { await api("POST", "/api/profilo", { ruolo: scelto.value, nome: nome.value }); await ricarica(); vaiAlPasso(2); }); }  // G28, G29-03, G48-04
    catch (e) { mostraErrore(errore, e.message); }
  } },
    h("h2", {}, "1. Chi sei?"),
    h("p", {}, "Questo programma appartiene a una persona sola, con un ruolo. Il ruolo non si può cambiare dopo: per l'altro ruolo serve un'altra installazione."),
    h("fieldset", {}, h("legend", {}, "Il tuo ruolo"),
      h("label", { class: "in-linea" }, r1, "Tutor"), h("label", { class: "in-linea" }, r2, "Neoassunto")),
    campo("Il tuo nome", nome), errore, h("button", { type: "submit" }, "Avanti"));
  // G3-06 (audit giro 3): il ripristino è possibile solo su un programma vuoto, cioè proprio qui
  return h("div", {}, form, schedaRipristino());
}

function schedaRipristino() {
  const file = h("input", { type: "file", accept: ".json,application/json" });
  const msg = h("p", { "aria-live": "polite" });
  return h("div", { class: "scheda" }, h("h2", {}, "Oppure: ripristina un backup"),
    // G48-05 (audit giro 48): il backup non contiene i file dei documenti (esporta.AVVERTENZA_BACKUP)
    h("p", { class: "piccolo" }, "Se hai un backup scaricato da questo programma (per esempio da un altro computer), ripristinalo qui, prima di creare il profilo. Si recuperano i dati dell'archivio e il testo estratto dei documenti, ma non i file originali dei documenti, che andranno ricaricati."),
    campo("File di backup (.json)", sceltaFile(file)),
    h("button", { class: "secondario", onclick: async ev => {
      msg.className = "";
      if (!file.files.length) { msg.textContent = "Scegli prima il file di backup."; msg.className = "errore"; return; }
      const fd = new FormData(); fd.append("file", file.files[0]);
      try {
        await bloccaDurante(controlliSchermata(ev.currentTarget), async () => {  // G48-04: fino al cambio di schermata
          const r = await api("POST", "/api/ripristina", fd);
          await ricarica(); S.forzaWizard = false; avvisa(r.messaggio); disegna(); avviaSync();
        });
      } catch (e) { msg.textContent = e.message; msg.className = "errore"; if (!msg.isConnected) avvisa(e.message, "errore"); }
    } }, "Ripristina"), msg);
}

function vistaPasso2() {
  const errore = h("p", { class: "errore", role: "alert", hidden: true });
  const cart = h("input", { type: "text", id: "cartella-import", autocomplete: "off" });
  const file = h("input", { type: "text", id: "file-import", autocomplete: "off" });
  const derogaImp = h("input", { type: "text", id: "deroga-import", autocomplete: "off" });
  const esito = h("p", { "aria-live": "polite" });
  const zonaImporta = h("div", { class: "scheda", hidden: S.wizard.modalita !== "ricevuto" },
    h("h3", {}, "Importa il percorso dal collega"),
    h("p", {}, "Il collega ha già avviato il suo programma e ha scelto una cartella condivisa (Drive, OneDrive…). Indica la stessa cartella qui."),
    istruzioniCartella(),
    campo("Cartella di scambio", cart),
    h("details", {}, h("summary", {}, "Più percorsi nella cartella?"), campo("Nome del file da importare (facoltativo)", file)),
    S.stato.profilo && S.stato.profilo.ruolo === "tutor"
      ? campo("Motivazione della deroga (solo se quest'anno segui già tre neoassunti)", derogaImp, "DM 226/2022 art. 12 c. 1: al massimo tre neoassunti per tutor, salvo motivata impossibilità.")
      : null,
    h("div", { class: "barra" },
      h("button", { type: "button", class: "secondario", onclick: async () => verificaCartella(cart.value, esito) }, "Verifica"),
      h("button", { type: "button", onclick: async ev => {
        errore.hidden = true;
        const bloccati = controlliSchermata(ev.currentTarget);  // G28, stessa forma; G48-04: anche «Nuovo percorso»
        try {
          await bloccaDurante(bloccati, async () => {  // G28, G29-03: fino alla schermata successiva
            const r = await api("POST", "/api/scambio/importa", { cartella: cart.value, file: file.value || undefined, motivazione_deroga: derogaImp.value });
            await ricarica(); S.pid = r.percorso_id; S.forzaWizard = false; S.wizard.passo = 5;
            avvisa(r.esito === "parziale" ? `Percorso importato dal collega, ma ${testoSospesi(r.sospesi)}: vedi Condivisione.` : "Percorso importato dal collega.", r.esito === "parziale" ? "avviso" : "ok");
            disegna();
          });
        } catch (e) { mostraErrore(errore, e.message); }
      } }, "Importa il percorso")),
    esito, errore);
  return h("div", { class: "scheda" },
    h("h2", {}, "2. Da dove si parte?"),
    h("div", { class: "barra" },
      h("button", { onclick: () => { S.wizard.modalita = "nuovo"; vaiAlPasso(3); } }, "Nuovo percorso"),
      h("button", { class: "secondario", onclick: () => { S.wizard.modalita = "ricevuto"; zonaImporta.hidden = false; cart.focus(); } }, "Ho ricevuto un percorso dal collega")),
    zonaImporta);
}

function istruzioniCartella() {
  return h("details", {}, h("summary", {}, "Come copiare il percorso della cartella"),
    h("p", {}, h("strong", {}, "Windows: "), "apri la cartella condivisa (Drive o OneDrive) in Esplora file, fai clic nella barra degli indirizzi in alto e copia il percorso (Ctrl+C); in alternativa tieni premuto Maiusc, clic destro sulla cartella e scegli «Copia come percorso»."),
    h("p", {}, h("strong", {}, "Mac: "), "in Finder fai clic destro sulla cartella, tieni premuto il tasto Opzione e scegli «Copia … come nome percorso»; poi incolla qui (Cmd+V)."));
}

function verificaLegata(cart, esito, alCambio) {
  // G25-02 (audit giro 25): una verifica vale solo per il valore verificato e solo se è l'ultima richiesta: scrivere
  // nel campo la annulla, e una risposta arrivata dopo una modifica o dopo un'altra verifica non conta
  let numero = 0, verificato = null;
  cart.addEventListener("input", () => { numero++; verificato = null; esito.textContent = ""; esito.className = ""; if (alCambio) alCambio(); });
  return {
    async verifica() {
      const mio = ++numero, valore = cart.value;
      verificato = null;
      const provvisorio = h("p", {});
      const ok = await verificaCartella(valore, provvisorio);
      if (mio !== numero || valore !== cart.value) return false;
      esito.textContent = provvisorio.textContent; esito.className = provvisorio.className;
      verificato = ok ? valore : null;
      return ok;
    },
    valore() { return verificato !== null && verificato === cart.value ? verificato : null; },
  };
}

async function verificaCartella(valore, esito) {
  esito.className = "";
  try {
    const r = await api("POST", "/api/verifica-cartella", { cartella: valore });
    esito.textContent = r.messaggio;
    esito.className = r.ok ? "ok-testo" : "errore";
    return r.ok;
  } catch (e) { esito.textContent = e.message; esito.className = "errore"; return false; }
}

function percorsoDelWizard() {
  // G23-01 (audit giro 23): il percorso che il primo avvio ha già creato (non ancora concluso), anche dopo un riavvio
  const x = percorso();
  return x && !x.avvio_completato ? x : null;
}

function vistaPasso3() {
  const p = S.stato.profilo;
  const errore = h("p", { class: "errore", role: "alert", hidden: true });
  // G23-01: tornando indietro dopo la creazione si modificano i dati del percorso creato, non se ne crea un altro
  const esistente = percorsoDelWizard();
  const f = {
    anno: h("input", { type: "text", value: esistente ? esistente.anno_scolastico : annoCorrente(), placeholder: "2026/27" }),
    scuola: h("input", { type: "text", value: esistente ? (esistente.scuola ?? "") : "" }),
    tutor: h("input", { type: "text", value: esistente ? (esistente.nome_tutor ?? "") : (p.ruolo === "tutor" ? p.nome : "") }),
    neo: h("input", { type: "text", value: esistente ? (esistente.nome_neoassunto ?? "") : (p.ruolo === "neoassunto" ? p.nome : "") }),
    posto: selezione([["comune", "Posto comune"], ["sostegno", "Sostegno"]], esistente ? esistente.tipo_posto : "comune"),
    classe: h("input", { type: "text", value: esistente ? (esistente.classe_concorso ?? "") : "" }),
    presa: campoData(esistente ? esistente.data_presa_servizio : ""),
    perc: h("input", { type: "number", value: esistente ? String(esistente.percentuale_orario ?? 100) : "100" }),
    deroga: h("input", { type: "text", value: esistente ? (esistente.motivazione_deroga ?? "") : "" }),
  };
  // R04 (audit giro 1): oltre i tre neoassunti serve una motivazione (DM 226/2022 art. 12 c. 1)
  // G2-05 (audit giro 2): il limite è per anno scolastico: il campo compare solo se per l'anno indicato ce ne sono già tre
  // G24-03 (audit giro 24): anche correggendo il percorso creato, se l'anno cambia e nel nuovo anno ce ne sono già tre
  // (senza contare questo) serve la motivazione
  const nellAnno = anno => (S.stato.percorsi || []).filter(x => (!esistente || x.id !== esistente.id) && x.anno_scolastico === anno.trim()).length;
  const zonaDeroga = h("div", { hidden: true });
  const cambiaAnno = () => !esistente || esistente.anno_scolastico !== f.anno.value.trim();
  const aggiornaDeroga = () => { zonaDeroga.hidden = !(p.ruolo === "tutor" && cambiaAnno() && nellAnno(f.anno.value) >= 3); };
  f.anno.addEventListener("input", aggiornaDeroga);
  // G23-01, stessa forma: un secondo invio durante il primo non crea un secondo percorso (regola unica in api(), G26-02)
  return h("form", { class: "scheda", onsubmit: async ev => {
    ev.preventDefault(); errore.hidden = true;
    const campiForm = controlliSchermata(ev.currentTarget.querySelector("button[type=submit]"));  // G28; G48-04
    try {
      const dati = {
        anno_scolastico: f.anno.value, scuola: f.scuola.value, nome_tutor: f.tutor.value, nome_neoassunto: f.neo.value,
        tipo_posto: f.posto.value, classe_concorso: f.classe.value, data_presa_servizio: f.presa.iso || null,
        // R11 (audit giro 1): campo vuoto = 100 (lo decide il server); 0 resta 0 e viene rifiutato con un messaggio
        percentuale_orario: f.perc.value.trim() === "" ? null : Number(f.perc.value) };
      if (esistente && !zonaDeroga.hidden) dati.motivazione_deroga = f.deroga.value;  // G24-03
      await bloccaDurante(campiForm, async () => {  // G28, G29-03: fino al passo successivo
        const r = esistente
          ? await api("PATCH", `/api/percorsi/${esistente.id}`, dati)
          : await api("POST", "/api/percorsi", { ...dati, motivazione_deroga: f.deroga.value });
        await ricarica(); S.pid = r.id; vaiAlPasso(4);
      });
    } catch (e) { mostraErrore(errore, e.message); }
  } },
    h("h2", {}, "3. Dati del percorso"),
    esistente ? h("p", { class: "piccolo", id: "percorso-gia-creato" }, "Il percorso è già stato creato: qui ne correggi i dati.") : null,
    campo("Anno scolastico (AAAA/AA)", f.anno), campo("Scuola", f.scuola),
    campo("Nome del tutor", f.tutor), campo("Nome del neoassunto", f.neo),
    campo("Tipo di posto", f.posto), campo("Classe di concorso (facoltativa)", f.classe),
    campo("Data di presa di servizio (facoltativa)", f.presa, "Se la indichi, il programma stima la scadenza del bilancio iniziale e lo dichiara come «stimata»."),
    campo("Percentuale di orario", f.perc, "100 = orario intero; con un orario ridotto le soglie dei giorni si riducono in proporzione."),
    (zonaDeroga.append(campo("Motivazione della deroga", f.deroga, "Per questo anno scolastico segui già 3 neoassunti: il DM 226/2022 (art. 12 c. 1) ne prevede al massimo tre, salvo motivata impossibilità. Scrivi la motivazione.")), aggiornaDeroga(), zonaDeroga),
    errore, h("div", { class: "barra" }, h("button", { type: "submit" }, "Avanti"),
      // G23-01: dopo la creazione non si torna alla scelta fra nuovo e ricevuto (si avrebbero due percorsi)
      esistente ? null : h("button", { type: "button", class: "secondario", onclick: () => vaiAlPasso(2) }, "Indietro")));
}

async function spegniCondivisione(pid) {
  // G24-02 (audit giro 24): spegnere la condivisione vuol dire togliere la cartella dal percorso (dato salvato), non
  // solo dirlo; una sincronizzazione ancora in corso per quel percorso non aggiorna più l'esito
  await api("PATCH", `/api/percorsi/${pid}`, { cartella_scambio: "" });
  richiesteSync[pid] = (richiesteSync[pid] || 0) + 1;
  delete S.syncPer[pid];
  await ricarica();
}

function vistaPasso4() {
  const errore = h("p", { class: "errore", role: "alert", hidden: true });
  // G24-02: la cartella già salvata (tornando indietro dal passo 5) si vede
  const cart = h("input", { type: "text", id: "cartella", autocomplete: "off", value: (percorso() && percorso().cartella_scambio) || "" });
  const esito = h("p", { "aria-live": "polite" });
  const pid = S.pid;  // G25-02: il percorso di questo passo
  // G30-01 (audit giro 30): le scritture del passo (Avanti, Salta) sono serializzate: mentre una è in corso tutti i
  // comandi del passo sono bloccati (anche Verifica e Indietro) e una verifica finita nel frattempo non riabilita Avanti
  let occupato = false;
  let scheda = null;
  const operazione = async fn => {
    if (occupato) return;
    occupato = true;
    const propri = [...scheda.querySelectorAll("input, button")];  // G48-04: e con loro il resto della schermata
    try { await bloccaDurante(controlliSchermata(propri[propri.length - 1]), fn, TESTO_BLOCCO, `cartella:${pid}`); }
    catch (e) { mostraErrore(errore, e.message); }
    finally { occupato = false; }
  };
  const avanti = h("button", { type: "button", disabled: true, onclick: () => {
    errore.hidden = true;
    const valore = verifica.valore();  // G25-02: si salva solo la cartella verificata, così com'era
    if (valore === null || S.pid !== pid) { impostaDisabilitato(avanti, true); errore.textContent = "Verifica di nuovo la cartella prima di continuare."; errore.hidden = false; return; }
    return operazione(async () => { await api("PATCH", `/api/percorsi/${pid}`, { cartella_scambio: valore.trim().replace(/^"|"$/g, "") }); await ricarica(); avviaSync(); vaiAlPasso(5); });  // G28, G29-03
  } }, "Avanti");
  const verifica = verificaLegata(cart, esito, () => { impostaDisabilitato(avanti, true); });
  scheda = h("div", { class: "scheda" },
    h("h2", {}, "4. Cartella di scambio con il collega"),
    h("p", {}, "Il programma condivide i dati con il collega scrivendo un piccolo file in una cartella che entrambi vedete (Google Drive, OneDrive…). Nessun dato passa da internet per opera del programma."),
    istruzioniCartella(),
    campo("Cartella di scambio", cart),
    h("div", { class: "barra" },
      // G26-01 (audit giro 26): lo stato di «Avanti» dipende dalla cartella verificata ora, non dall'esito della singola
      // risposta (una risposta superata non disabilita il pulsante abilitato da una verifica più recente)
      h("button", { type: "button", class: "secondario", onclick: async () => { if (occupato) return; impostaDisabilitato(avanti, true); await verifica.verifica(); if (!occupato) impostaDisabilitato(avanti, verifica.valore() === null); } }, "Verifica"),
      avanti,
      h("button", { type: "button", class: "secondario", onclick: () => {
        errore.hidden = true;
        return operazione(async () => {  // G30-01
          if (percorso() && percorso().cartella_scambio) await spegniCondivisione(pid);  // G24-02
          avvisa("La condivisione resta spenta: potrai attivarla più tardi dalla sezione Condivisione.");
          vaiAlPasso(5);
        });
      } }, "Salta: la condivisione resta spenta")),
    h("p", { class: "piccolo" }, "«Avanti» si attiva dopo una verifica riuscita: serve una cartella esistente in cui si possa scrivere."),
    esito, errore,
    // G24-04 (audit giro 24): il passo 3 corregge i dati del percorso: solo per chi li può modificare
    percorso() && percorso().puo_modificare_dati
      ? h("p", {}, h("button", { type: "button", class: "secondario", onclick: () => { if (!occupato) vaiAlPasso(3); } }, "Indietro")) : null);
  return legaVista(`cartella:${pid}`, scheda);  // G32, stessa forma
}

function vistaPasso5() {
  const zona = h("div", {});
  const concludi = h("button", { type: "button", disabled: true, id: "concludi" }, "Concludi");
  const mancano = h("div", { id: "mancano", "aria-live": "polite" });
  const pid = S.pid;
  legaControllo(chiaveAvvio(pid), concludi);
  concludi.addEventListener("click", async () => {
    // G29-03, stessa forma: le voci della checklist restano bloccate fino al cambio di schermata
    // G38-02 (audit giro 38): la conclusione ha la chiave del primo avvio, che portano anche le voci (comprese quelle
    // ridisegnate durante la conclusione) e «Indietro»; «Concludi» non si riattiva finché la conclusione non è finita
    try { await bloccaDurante(controlliSchermata(concludi), async () => {  // G48-04: anche le note delle voci
      await api("POST", `/api/percorsi/${pid}/avvio-completato`); await ricarica(); S.forzaWizard = false; S.vista = "scadenzario"; disegna(); avviaSync(); }, "Conclusione del primo avvio in corso…", chiaveAvvio(pid)); }
    catch (e) { avvisa(e.message, "errore"); }
  });
  const p = percorso();
  carica(async () => {
    await disegnaChecklist(zona, S.pid, d => {
      impostaDisabilitato(concludi, !d.completo);
      mancano.replaceChildren(d.completo ? h("p", { class: "ok-testo" }, "Tutto risolto: puoi concludere.")
        : h("div", { class: "avviso" }, h("strong", {}, "Per concludere mancano ancora:"), h("ul", {}, d.mancanti.map(m => h("li", {}, m)))));
    });
  });
  return h("div", {},
    h("div", { class: "scheda" }, h("h2", {}, "5. Documenti della scuola"),
      h("p", {}, `Percorso ${p ? p.anno_scolastico : ""}. Per ogni documento: carica il file, oppure indica a chi va richiesto, oppure segna che non è pertinente. I file restano sul tuo computer e non vengono modificati: il programma ne tiene una copia.`),
      // T7 (audit giro 2): la checklist è una convenzione del programma, non un elenco prescritto dal DM
      h("p", { class: "piccolo" }, "«Obbligatorio» vuol dire che il programma ne ha bisogno per organizzare il percorso: non è un elenco di documenti prescritto dal DM 226/2022.")),
    zona, h("div", { class: "scheda" }, mancano, concludi),
    // G24-04 (audit giro 24): la regola dipende dal percorso salvato (chi lo ha creato), non dalla scelta fatta in
    // questa pagina, che un riavvio dimentica
    p && p.puo_modificare_dati ? h("p", {}, legaControllo(chiaveAvvio(pid), h("button", { class: "secondario", onclick: () => vaiAlPasso(4) }, "Indietro"))) : null);
}

const chiaveAvvio = pid => `avvio:${pid}`;

// ------------------------------------------------------------------ checklist (primo avvio e sezione Documenti)

// G27-03, stessa forma (§4.2): dopo un salvataggio in una voce si ridisegna solo quella voce, così ciò che si sta
// scrivendo o il file scelto in un'altra voce non si perdono
async function disegnaChecklist(zona, pid, alCambio, soloTipo) {
  const dati = await api("GET", `/api/percorsi/${pid}/checklist`);
  if (alCambio) alCambio(dati);
  const docs = await api("GET", `/api/percorsi/${pid}/documenti`);
  const aggiorna = tipo => disegnaChecklist(zona, pid, alCambio, tipo);
  const riga = v => rigaChecklist(pid, v, docs.filter(d => d.tipo === v.tipo), aggiorna);
  const vecchia = soloTipo ? [...zona.children].find(el => el.dataset.tipo === soloTipo) : null;
  const voce = soloTipo ? dati.voci.find(v => v.tipo === soloTipo) : null;
  if (vecchia && voce) {
    for (const el of vecchia.querySelectorAll("input, textarea, select")) campiModificati.delete(el);
    vecchia.replaceWith(riga(voce));
    segnaBozza();
  } else zona.replaceChildren(...dati.voci.map(riga));
}

function rigaChecklist(pid, v, docs, aggiorna) {
  const msg = h("p", { class: "errore", role: "alert", hidden: true });
  const errore = t => mostraErrore(msg, t);
  const file = h("input", { type: "file", id: `file-${v.tipo}` });
  const chi = h("input", { type: "text", id: `chi-${v.tipo}`, value: v.esito && v.esito !== "caricato" ? v.nota : "" });
  let stato;
  if (v.esito === "caricato") stato = h("p", { class: "ok-testo" }, "Caricato: ", docs.map(d => `${d.nome_originale} — ${d.copertura_testo}`).join("; "));
  else if (v.esito === "non_disponibile") stato = h("p", { class: "avviso" }, `Non disponibile — da richiedere a ${v.nota}`);
  else if (v.esito === "non_pertinente") stato = h("p", { class: "piccolo" }, v.nota ? `Segnato come non pertinente: ${v.nota}` : "Segnato come non pertinente.");
  else stato = h("p", { class: v.obbligatorio ? "errore" : "piccolo" }, v.obbligatorio ? "Da risolvere." : "Facoltativo: puoi lasciarlo vuoto.");
  const avvisiDoc = docs.flatMap(d => d.avvisi).map(a => h("p", { class: "avviso" }, a));
  const chiaveVoce = `voce:${pid}:${v.tipo}`;
  const voce = h("fieldset", { class: "voce", "data-tipo": v.tipo },
    h("legend", {}, `${v.nome} — ${v.obbligatorio ? "obbligatorio" : "facoltativo"}`),
    h("p", { class: "piccolo" }, v.perche), stato, avvisiDoc,
    h("div", { class: "azioni-voce" },
      campo(`File per «${v.nome}»`, sceltaFile(file)),
      h("button", { type: "button", onclick: async () => {
        msg.hidden = true;
        if (!file.files.length) return errore("Scegli prima un file con il pulsante «Scegli il file…».");
        const fd = new FormData(); fd.append("tipo", v.tipo); fd.append("file", file.files[0]);
        try { await bloccaDurante([voce], async () => { const d = await api("POST", `/api/percorsi/${pid}/documenti`, fd); avvisa(`Caricato «${d.nome_originale}»: ${d.copertura_testo}.`); (d.avvisi || []).forEach(x => avvisa(x, "avviso")); await aggiorna(v.tipo); }, TESTO_BLOCCO, chiaveVoce); }
        catch (e) { errore(e.message); }
      } }, "Carica il file")),
    h("div", { class: "azioni-voce" },
      campo("Se non lo hai: a chi richiederlo, oppure perché non serve", chi),
      h("button", { type: "button", class: "secondario", onclick: async () => {
        msg.hidden = true;
        if (!chi.value.trim()) return errore("Scrivi a chi va richiesto questo documento (per esempio «segreteria» o «dirigente»).");
        try { await bloccaDurante([voce], async () => { await api("POST", `/api/percorsi/${pid}/checklist`, { tipo: v.tipo, esito: "non_disponibile", nota: chi.value }); await aggiorna(v.tipo); }, TESTO_BLOCCO, chiaveVoce); }
        catch (e) { errore(e.message); }
      } }, "Segna non disponibile"),
      h("button", { type: "button", class: "secondario", onclick: async () => {
        msg.hidden = true;
        if (v.obbligatorio && !chi.value.trim()) return errore("Documento obbligatorio: scrivi nel campo il motivo per cui non è pertinente.");
        try { await bloccaDurante([voce], async () => { await api("POST", `/api/percorsi/${pid}/checklist`, { tipo: v.tipo, esito: "non_pertinente", nota: chi.value }); await aggiorna(v.tipo); }, TESTO_BLOCCO, chiaveVoce); }
        catch (e) { errore(e.message); }
      } }, "Non pertinente")),
    msg);
  legato(chiaveAvvio(pid), voce);  // G38-02: bloccata (con il motivo) anche durante la conclusione del primo avvio
  return legato(chiaveVoce, voce);  // G32, stessa forma: una voce ridisegnata durante il salvataggio nasce bloccata
}

// ------------------------------------------------------------------ scadenzario

async function vistaScadenzario() {
  // G24-01 (audit giro 24): i compiti appartengono a questa vista e al suo percorso, non a uno stato globale
  const pid = S.pid;
  let compiti = await api("GET", `/api/percorsi/${pid}/compiti`);
  const corpo = h("tbody", {});
  const info = h("p", { class: "piccolo", "aria-live": "polite" });
  // G31-02, stessa forma (§4.2): vale la rilettura avviata per ultima; una più vecchia arrivata dopo non ridisegna
  let ultimaLetturaCompiti = 0;
  const ricaricaCompiti = async () => {
    const mia = ++ultimaLetturaCompiti;
    const nuovi = await api("GET", `/api/percorsi/${pid}/compiti`);
    if (mia !== ultimaLetturaCompiti) return;
    compiti = nuovi;
    aggiornaTabella();
  };
  const aggiornaTabella = () => {
    const fil = compiti.filter(c => {
      if (S.filtri.miei && !c.puo_cambiare_stato) return false;
      if (S.filtri.dafare && !["da_fare", "in_corso"].includes(c.stato_complessivo)) return false;
      if (S.filtri.fase && c.fase !== S.filtri.fase) return false;
      return true;
    });
    corpo.replaceChildren(...fil.map(c => rigaCompito(c, compiti.indexOf(c) + 1, aggiornaTabella, ricaricaCompiti)));
    info.textContent = `${fil.length} compiti mostrati su ${compiti.length}.`;
  };
  const filtri = h("div", { class: "barra", role: "group", "aria-label": "Filtri", "data-non-bozza": "1" },
    h("label", { class: "in-linea" }, h("input", { type: "checkbox", checked: S.filtri.miei, onchange: e => { S.filtri.miei = e.target.checked; aggiornaTabella(); } }), "Solo quelli che aggiorno io" /* D-111 (collaudo C5): per il tutor comprende i compiti della Scuola */),
    h("label", { class: "in-linea" }, h("input", { type: "checkbox", checked: S.filtri.dafare, onchange: e => { S.filtri.dafare = e.target.checked; aggiornaTabella(); } }), "Da fare"),
    h("label", { class: "in-linea" }, "Fase ", selezione([["", "Tutte le fasi"], ...Object.entries(S.stato.fasi)], S.filtri.fase, { onchange: e => { S.filtri.fase = e.target.value; aggiornaTabella(); } })),
    h("button", { onclick: () => dialogoCompito(null, aggiornaDopoScrittura) }, "Nuovo compito"));
  const legenda = h("div", { class: "legenda", "aria-label": "Legenda dei colori" }, h("strong", {}, "Chi: "),
    ["tutor", "neoassunto", "entrambi", "scuola"].map(k => h("span", { class: "chi-" + k }, NOME_RUOLO[k])),
    h("span", { class: "scaduta", style: "background:#fde8e8" }, "scadenza passata"), h("span", { style: "background:#fff4cc" }, "entro 7 giorni"));
  const colonne = ["N.", "Fase", "Attività", "Chi", "Scadenza", "Natura", "Giorni mancanti", "Stato", "Modulo", "Consegna a", "Fonte", "Note", "Azioni"];
  aggiornaTabella();
  return h("div", {}, h("h2", {}, `Scadenzario ${percorso().anno_scolastico}`), filtri, legenda,
    h("div", { class: "tabella-scroll" }, h("table", {}, h("caption", { class: "piccolo" }, "Un compito per riga. Le scadenze non indicate nei documenti restano vuote: il programma non le inventa."),
      h("thead", {}, h("tr", {}, colonne.map(c => h("th", { scope: "col" }, c)))), corpo)), info);
}

function rigaCompito(c, n, aggiornaTabella, ricaricaCompiti) {
  const chiuso = ["fatto", "non_applicabile"].includes(c.stato_complessivo);
  let classe = chiuso ? "chiuso" : "";
  let etichetta = null;
  if (c.giorni_mancanti !== null && !chiuso) {
    if (c.giorni_mancanti < 0) { classe = "scaduta"; etichetta = `scaduta da ${-c.giorni_mancanti} giorni`; }
    else if (c.giorni_mancanti <= 7) { classe = "imminente"; etichetta = c.giorni_mancanti === 0 ? "scade oggi" : "entro 7 giorni"; }
  }
  const [testoNatura, spiegaNatura] = NATURA[c.natura_scadenza];
  const naturaEl = c.natura_scadenza === "stimata"
    ? h("em", { class: "stimata", title: spiegaNatura, tabindex: "0" }, testoNatura)
    : h("span", { title: spiegaNatura }, testoNatura);
  const proprio = c.puo_cambiare_stato;
  const valore = proprio ? c[`stato_${ruolo()}`] : c.stato_complessivo;
  const sel = selezione(Object.entries(NOME_STATO), valore, {
    "aria-label": `Stato di «${c.titolo}»`, disabled: !proprio, "data-non-bozza": "1",
    onchange: async ev => {
      const nuovo = ev.target.value;
      try {
        // G31, stessa forma (§4.2): lo stato non si cambia di nuovo finché il cambio precedente non è salvato e riletto
        // G32-01 (audit giro 32): il blocco è dell'operazione sullo stato di questo compito, non del selettore: un
        // ridisegno della tabella (filtri) durante il salvataggio crea un selettore già bloccato
        await bloccaDurante([sel], async () => {
          const r = await api("POST", `/api/compiti/${c.id}/stato`, { stato: nuovo });
          Object.assign(c, r);
          await ricaricaCompiti();  // G24-01: i compiti del percorso della vista, non del percorso selezionato ora
        }, "Salvataggio dello stato in corso…", `stato:${c.id}`);
      } catch (e) { avvisa(e.message, "errore"); aggiornaTabella(); }
    },
  });
  const modulo = c.documento_tipo ? S.stato.tipi_documento[c.documento_tipo].nome : "";
  return h("tr", { class: classe, "data-id": c.id },
    h("td", {}, n), h("td", {}, S.stato.fasi[c.fase] || c.fase),
    h("td", {}, h("strong", {}, c.titolo), c.descrizione ? h("div", { class: "piccolo" }, c.descrizione) : null),
    h("td", { class: "chi chi-" + c.proprietario }, NOME_RUOLO[c.proprietario]),
    h("td", {}, c.scadenza ? fmtData(c.scadenza) : "—", c.scadenza && fuoriAnnoScolastico(c.scadenza) ? h("div", { class: "avviso piccolo avviso-fuori-anno" }, "Fuori dall'anno scolastico del percorso: controlla la data.") : null), h("td", {}, naturaEl),
    h("td", {}, c.giorni_mancanti === null ? "" : String(c.giorni_mancanti), etichetta ? h("span", { class: "etichetta-giorni" }, etichetta) : null),
    h("td", {}, legato(`stato:${c.id}`, sel),
      h("span", { class: "piccolo stato-complessivo" }, `Complessivo: ${NOME_STATO[c.stato_complessivo]}`),
      proprio ? null : h("span", { class: "motivo" }, c.motivo_stato)),
    h("td", {}, modulo), h("td", {}, c.consegna_a), h("td", { class: "piccolo" }, c.fonte), h("td", { class: "piccolo" }, c.note),
    h("td", {}, h("button", { class: "secondario", disabled: !c.puo_modificare, onclick: () => dialogoCompito(c, aggiornaDopoScrittura) }, "Modifica"),
      c.puo_modificare ? null : h("span", { class: "motivo" }, c.motivo_modifica)));
}

function dialogoCompito(c, fatto) {
  const nuovo = c === null;
  const f = {
    titolo: h("input", { type: "text", value: nuovo ? "" : c.titolo }),
    fase: selezione(Object.entries(S.stato.fasi), nuovo ? "avvio" : c.fase),
    prop: selezione(S.stato.proprietari.map(k => [k, NOME_RUOLO[k]]), nuovo ? ruolo() : c.proprietario),
    descr: h("textarea", {}, nuovo ? "" : c.descrizione),
    scad: campoData(nuovo ? "" : (c.scadenza || "")),
    modulo: selezione([["", "Nessuno"], ...Object.entries(S.stato.tipi_documento).map(([k, v]) => [k, v.nome])], nuovo ? "" : (c.documento_tipo || "")),
    ore: h("input", { type: "number", step: "any", value: nuovo || c.ore === null ? "" : String(c.ore) }),
    consegna: h("input", { type: "text", value: nuovo ? "" : c.consegna_a }),
    note: h("textarea", {}, nuovo ? "" : c.note),
    fonte: h("input", { type: "text", value: nuovo ? "" : c.fonte }),
  };
  const errore = h("p", { class: "errore", role: "alert", hidden: true });
  let salvando = false;  // G35-01, stessa forma: durante il salvataggio Esc non chiude la finestra
  const dlg = h("dialog", { "aria-labelledby": "titolo-dialogo" },
    h("form", { method: "dialog", onsubmit: async ev => {
      ev.preventDefault(); errore.hidden = true;
      const dati = { titolo: f.titolo.value, fase: f.fase.value, proprietario: f.prop.value, descrizione: f.descr.value,
        documento_tipo: f.modulo.value || null, ore: f.ore.value === "" ? null : Number(f.ore.value), consegna_a: f.consegna.value, note: f.note.value };
      if (!nuovo || f.fonte.value.trim()) dati.fonte = f.fonte.value;
      const contesto = contestoScrittura();  // G27-03
      const campiForm = [...ev.currentTarget.elements];
      try {
        if (nuovo || (c.scadenza || "") !== f.scad.iso) dati.scadenza = f.scad.iso || null;   // se non la tocco resta della natura che ha
        salvando = true;
        try { await bloccaDurante(campiForm, () => nuovo ? api("POST", `/api/percorsi/${contesto.pid}/compiti`, dati) : api("PATCH", `/api/compiti/${c.id}`, dati)); }  // G28, stessa forma
        finally { salvando = false; }
        dlg.close(); dlg.remove(); avvisa(nuovo ? "Compito aggiunto." : "Compito aggiornato."); fatto(contesto);
      } catch (e) { mostraErrore(errore, e.message); }
    } },
      h("h2", { id: "titolo-dialogo" }, nuovo ? "Nuovo compito" : "Modifica compito"),
      campo("Titolo", f.titolo), campo("Fase", f.fase), campo("Chi lo deve fare", f.prop), campo("Descrizione", f.descr),
      campo("Scadenza (lascia vuoto se non è indicata)", f.scad, "Se inserisci una data, il programma la segna «inserita a mano»."), avvisoDataFuoriAnno(f.scad),
      campo("Modulo da usare", f.modulo), campo("Ore formative associate", f.ore), campo("Consegna a", f.consegna), campo("Note", f.note),
      campo(nuovo ? "Fonte (facoltativa: altrimenti «inserito a mano»)" : "Fonte", f.fonte),
      errore,
      h("div", { class: "barra" }, h("button", { type: "submit" }, "Salva"),
        h("button", { type: "button", class: "secondario", onclick: () => { dlg.close(); dlg.remove(); } }, "Annulla"))));
  document.body.append(dlg);
  dlg.addEventListener("cancel", ev => { if (salvando) ev.preventDefault(); else dlg.remove(); });
  dlg.showModal();
}

// ------------------------------------------------------------------ ore

async function vistaOre() {
  const d = await api("GET", `/api/percorsi/${S.pid}/ore`);
  const mie = d.categorie_del_ruolo;
  const barre = d.contatore.categorie.map(c => {
    const pc = Math.min(100, Math.round(100 * c.ore / c.soglia));
    const massimo = c.tipo_soglia === "massimo";  // R12 (audit giro 1): per gli incontri 6 ore è un tetto "di norma"
    const esito = massimo
      ? (c.oltre_soglia ? h("div", { class: "avviso piccolo" }, `Oltre il limite ordinario di ${fmt(c.soglia)} ore.`) : h("div", { class: "ok-testo piccolo" }, `Entro il limite ordinario di ${fmt(c.soglia)} ore.`))
      : (c.sotto_soglia ? h("div", { class: "piccolo" }, `Mancano ${fmtOre(c.mancanti)} ore alla soglia.`) : h("div", { class: "ok-testo piccolo" }, "Soglia raggiunta."));
    return h("div", { class: "scheda", "data-categoria": c.categoria },
      h("strong", {}, NOME_CATEGORIA[c.categoria]), massimo ? ` — ${fmt(c.ore)} ore (di norma fino a ${fmt(c.soglia)})` : ` — ${fmt(c.ore)} ore su ${fmt(c.soglia)}`,
      h("div", { class: "piccolo" }, `Regola: ${c.regola} (${c.fonte})`),
      h("div", { class: "barra-ore" + (c.sotto_soglia ? " sotto" : ""), role: "progressbar", "aria-valuemin": "0", "aria-valuemax": String(c.soglia), "aria-valuenow": String(Math.min(c.ore, c.soglia)), "aria-valuetext": massimo ? `${fmt(c.ore)} ore registrate; limite ordinario ${fmt(c.soglia)} ore` : `${fmt(c.ore)} ore registrate; soglia ${fmt(c.soglia)} ore`, "aria-label": NOME_CATEGORIA[c.categoria] }, h("div", { style: `width:${pc}%` })),
      esito);
  });
  const errore = h("p", { class: "errore", role: "alert", hidden: true });
  const f = {
    cat: h("select", {}, Object.keys(NOME_CATEGORIA).map(k => h("option", { value: k, disabled: !mie.includes(k) }, NOME_CATEGORIA[k] + (mie.includes(k) ? "" : " (non è tua)")))),
    data: campoData(""), ore: h("input", { type: "number", step: "any" }), descr: h("input", { type: "text" }),
  };
  f.cat.value = mie[0];
  const spiega = ruolo() === "tutor"
    ? "Il tutor registra le ore di peer to peer. Incontri, laboratori e formazione online li registra il neoassunto: le vedi qui sotto ma non puoi aggiungerle."
    : "Il neoassunto registra incontri, laboratori e formazione online. Le ore di peer to peer le registra il tutor: le vedi qui sotto ma non puoi aggiungerle.";
  return h("div", {}, h("h2", {}, "Ore di formazione"),
    h("p", {}, h("strong", {}, `Totale: ${fmt(d.contatore.totale)} ore su ${fmt(d.contatore.soglia_totale)}`), d.contatore.sotto_soglia ? " — sotto la soglia di 50 ore." : " — soglia raggiunta."),
    // G41-01 (audit giro 41): le attività con una data fuori dall'anno scolastico non si contano, e lo si dice
    d.contatore.avviso_fuori_anno ? h("p", { class: "avviso", id: "ore-fuori-anno" }, d.contatore.avviso_fuori_anno) : null,
    barre,
    h("form", { class: "scheda", onsubmit: async ev => {
      ev.preventDefault(); errore.hidden = true;
      const c = contestoScrittura(ev.currentTarget);  // G27-03
      try { await api("POST", `/api/percorsi/${c.pid}/ore`, { categoria: f.cat.value, data: f.data.iso, ore: f.ore.value, descrizione: f.descr.value }); avvisa("Attività registrata."); aggiornaDopoScrittura(c); }
      catch (e) { mostraErrore(errore, e.message); }
    } }, h("h3", {}, "Registra un'attività"), h("p", { class: "piccolo" }, spiega),
      campo("Categoria", f.cat), campo("Data", f.data), campo("Ore (massimo 12)", f.ore), campo("Descrizione", f.descr), errore, h("button", { type: "submit" }, "Registra")),
    h("h3", {}, "Attività registrate"),
    d.attivita.length ? h("div", { class: "tabella-scroll" }, h("table", {}, h("thead", {}, h("tr", {}, ["Data", "Categoria", "Ore", "Descrizione", "Registrata da", ""].map(t => h("th", { scope: "col" }, t)))),
      h("tbody", {}, d.attivita.map(a => h("tr", { class: a.fuori_anno ? "fuori-anno" : null }, h("td", {}, fmtData(a.data), a.fuori_anno ? h("div", { class: "avviso piccolo" }, "Fuori dall'anno scolastico: non conteggiata.") : null), h("td", {}, NOME_CATEGORIA[a.categoria]), h("td", {}, fmtOre(a.ore)), h("td", {}, a.descrizione), h("td", {}, NOME_RUOLO[a.registrata_da]),
        h("td", {}, a.puo_eliminare ? h("button", { class: "secondario", onclick: () => carica(async () => { const c = contestoScrittura(); await api("DELETE", `/api/ore/${a.id}`); aggiornaDopoScrittura(c); }) }, "Elimina")
          : h("span", { class: "motivo" }, `Registrata dal ${a.registrata_da}: solo lui può eliminarla.`))))))) : h("p", {}, "Nessuna attività registrata."));
}

// ------------------------------------------------------------------ giorni

async function vistaGiorni() {
  const g = await api("GET", `/api/percorsi/${S.pid}/giorni`);
  const errore = h("p", { class: "errore", role: "alert", hidden: true });
  // mesi dell'anno scolastico del percorso (settembre–agosto): niente campo "mese" nativo in lingua del browser
  const inizio = Number(percorso().anno_scolastico.slice(0, 4));
  const NOMI_MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre"];
  const mesiAnno = [...Array(12)].map((_, i) => { const m = (8 + i) % 12, a = inizio + (i >= 4 ? 1 : 0); return [`${String(a).padStart(4, "0")}-${String(m + 1).padStart(2, "0")}`, `${NOMI_MESI[m]} ${a}`]; });  // G24-05: anno a 4 cifre
  const f = { mese: selezione(mesiAnno, mesiAnno[0][0]), s: h("input", { type: "number" }), d: h("input", { type: "number" }) };
  const nomeMese = v => (mesiAnno.find(x => x[0] === v) || [v, v])[1];
  const form = g.puo_modificare
    ? h("form", { class: "scheda", onsubmit: async ev => {
      ev.preventDefault(); errore.hidden = true;
      const c = contestoScrittura(ev.currentTarget);  // G27-03
      try { await api("PUT", `/api/percorsi/${c.pid}/giorni/${f.mese.value}`, { giorni_servizio: f.s.value, giorni_didattici: f.d.value }); avvisa("Mese registrato."); aggiornaDopoScrittura(c); }
      catch (e) { mostraErrore(errore, e.message); }
    } }, h("h3", {}, "Registra o correggi un mese"), campo("Mese", f.mese), campo("Giorni di servizio", f.s), campo("Di cui giorni di attività didattica", f.d), errore, h("button", { type: "submit" }, "Salva il mese"))
    : h("p", { class: "avviso" }, g.motivo_modifica + " Qui puoi solo consultarli.");
  return h("div", {}, h("h2", {}, "Giorni di servizio"),
    h("div", { class: "scheda" },
      h("p", {}, `Servizio: ${g.servizio} giorni su ${g.soglia_servizio} — attività didattica: ${g.didattici} su ${g.soglia_didattici}.`),
      h("p", { class: g.raggiunte ? "ok-testo" : "piccolo" }, g.raggiunte ? "Soglie raggiunte." : "Soglie non ancora raggiunte."),
      h("p", { class: "piccolo" }, `Soglie ridotte in proporzione alla percentuale di orario (${percorso().percentuale_orario}%). ${g.fonte}.`)),
    form,
    g.mesi.length ? h("div", { class: "tabella-scroll" }, h("table", {}, h("thead", {}, h("tr", {}, ["Mese", "Giorni di servizio", "Giorni di attività didattica", ""].map(t => h("th", { scope: "col" }, t)))),
      h("tbody", {}, g.mesi.map(m => h("tr", {}, h("td", {}, nomeMese(m.mese)), h("td", {}, m.giorni_servizio), h("td", {}, m.giorni_didattici),
        // D-030: eliminare un mese (si propaga al tutor); serve anche per poter correggere l'anno scolastico
        h("td", {}, g.puo_modificare ? h("button", { class: "secondario", "aria-label": `Elimina ${nomeMese(m.mese)}`, onclick: () => carica(async () => {
          const c = contestoScrittura();
          await api("DELETE", `/api/percorsi/${c.pid}/giorni/${m.mese}`); avvisa(`${nomeMese(m.mese)} eliminato.`); aggiornaDopoScrittura(c);
        }) }, "Elimina") : null)))))) : h("p", {}, "Nessun mese registrato."));
}

// ------------------------------------------------------------------ documenti

async function vistaDocumenti() {
  const docs = await api("GET", `/api/percorsi/${S.pid}/documenti`);
  const zona = h("div", {});
  const lista = docs.length ? h("div", { class: "tabella-scroll" }, h("table", {}, h("thead", {}, h("tr", {}, ["Documento", "Tipo", "Testo estratto", "Avvisi", "Caricato", ""].map(t => h("th", { scope: "col" }, t)))),
    h("tbody", {}, docs.map(d => h("tr", {}, h("td", {}, h("a", { href: `/api/documenti/${d.id}/file` }, d.nome_originale)),
      h("td", {}, S.stato.tipi_documento[d.tipo].nome), h("td", {}, d.copertura_testo),
      h("td", {}, d.avvisi.length ? d.avvisi.map(a => h("div", { class: "avviso" }, a)) : "—"),
      h("td", {}, `${fmtOra(d.caricato_il)} (${NOME_RUOLO[d.caricato_da]})`),
      h("td", {}, d.puo_eliminare ? h("button", { class: "secondario", onclick: () => carica(async () => { const c = contestoScrittura(); await api("DELETE", `/api/documenti/${d.id}`); avvisa("Documento tolto (la copia resta in quarantena nella cartella dei dati)."); aggiornaDopoScrittura(c); }) }, "Elimina")
        : h("span", { class: "motivo" }, "Caricato dall'altro ruolo: solo lui può eliminarlo."))))))) : h("p", {}, "Nessun documento caricato.");
  await disegnaChecklist(zona, S.pid, null);
  return h("div", {}, h("h2", {}, "Documenti"),
    h("p", { class: "piccolo" }, "I file originali non vengono mai modificati: il programma ne conserva una copia. I documenti restano su questo computer e non passano dalla condivisione con il collega."),
    lista, h("h3", {}, "Checklist dei documenti della scuola"), zona);
}

// ------------------------------------------------------------------ punti aperti

async function vistaPunti() {
  const punti = await api("GET", `/api/percorsi/${S.pid}/punti`);
  const errore = h("p", { class: "errore", role: "alert", hidden: true });
  const f = { d: h("input", { type: "text" }), c: h("textarea", {}), a: h("input", { type: "text" }) };
  return h("div", {}, h("h2", {}, "Punti aperti"),
    h("p", { class: "piccolo" }, "Cose che non sono chiare dai documenti e vanno chieste a qualcuno. Ogni punto lo chiude chi lo ha aperto."),
    h("form", { class: "scheda", onsubmit: async ev => {
      ev.preventDefault(); errore.hidden = true;
      const c = contestoScrittura(ev.currentTarget);  // G27-03
      try { await api("POST", `/api/percorsi/${c.pid}/punti`, { domanda: f.d.value, cosa_dicono_documenti: f.c.value, a_chi_chiedere: f.a.value }); aggiornaDopoScrittura(c); }
      catch (e) { mostraErrore(errore, e.message); }
    } }, h("h3", {}, "Nuovo punto aperto"), campo("Domanda", f.d), campo("Cosa dicono i documenti", f.c), campo("A chi chiedere", f.a), errore, h("button", { type: "submit" }, "Aggiungi")),
    punti.length ? punti.map(p => cartaPunto(p)) : h("p", {}, "Nessun punto aperto."));
}

function cartaPunto(p) {
  const risposta = h("textarea", { "aria-label": `Risposta a «${p.domanda}»` }, p.risposta);
  const errore = h("p", { class: "errore", role: "alert", hidden: true });
  return h("div", { class: "scheda", "data-stato": p.stato },
    h("h3", {}, p.domanda, " ", h("span", { class: "piccolo" }, p.stato === "chiuso" ? "(chiuso)" : "(aperto)")),
    p.cosa_dicono_documenti ? h("p", {}, h("strong", {}, "Cosa dicono i documenti: "), p.cosa_dicono_documenti) : null,
    p.a_chi_chiedere ? h("p", {}, h("strong", {}, "A chi chiedere: "), p.a_chi_chiedere) : null,
    p.stato === "chiuso" ? h("p", {}, h("strong", {}, "Risposta: "), p.risposta) : (p.puo_modificare ? [legato(`punto:${p.id}`, risposta), errore,
      legato(`punto:${p.id}`, h("button", { onclick: async ev => {
        errore.hidden = true;
        const bloccati = [risposta, ev.currentTarget];  // G28, stessa forma
        if (!risposta.value.trim()) { errore.textContent = "Scrivi la risposta prima di chiudere il punto."; errore.hidden = false; return; }
        const c = contestoScrittura(risposta.parentElement);
        try { await bloccaDurante(bloccati, () => api("PATCH", `/api/punti/${p.id}`, { risposta: risposta.value, stato: "chiuso" }), TESTO_BLOCCO, `punto:${p.id}`); aggiornaDopoScrittura(c); }
        catch (e) { mostraErrore(errore, e.message); }
      } }, "Chiudi con la risposta"))] : h("p", { class: "avviso" }, p.motivo_modifica)),
    p.stato === "chiuso" && p.puo_modificare ? h("button", { class: "secondario", onclick: () => carica(async () => { const c = contestoScrittura(); await api("PATCH", `/api/punti/${p.id}`, { stato: "aperto" }); aggiornaDopoScrittura(c); }) }, "Riapri") : null);
}

// ------------------------------------------------------------------ condivisione

async function vistaCondivisione() {
  const pid = S.pid;  // G25-01 (audit giro 25): ogni operazione di questa vista riguarda questo percorso
  const c = await api("GET", `/api/percorsi/${pid}/condivisione`);
  const esito = h("p", { "aria-live": "polite" });
  const cart = h("input", { type: "text", value: c.cartella || "" });
  const verifica = verificaLegata(cart, esito);
  const stato = [];
  if (!c.attiva) stato.push(h("p", { class: "avviso" }, c.messaggio));
  else {
    stato.push(h("dl", {}, h("dt", {}, "Cartella"), h("dd", {}, c.cartella),
      h("dt", {}, "Ultima scrittura del mio file"), h("dd", {}, c.ultima_scrittura ? fmtOra(c.ultima_scrittura) : "mai"),
      h("dt", {}, "Ultima lettura del file del collega"), h("dd", {}, c.ultima_lettura ? fmtOra(c.ultima_lettura) : "mai (da quando il programma è aperto)"),
      h("dt", {}, "File del collega presente dal"), h("dd", {}, c.file_altro_ruolo ? fmtOra(c.file_altro_ruolo) : "non ancora presente"),
      h("dt", {}, "Esito dell'ultima sincronizzazione"), h("dd", {}, c.ultima_sincronizzazione ? `${esitoSincronizzazione(c.ultima_sincronizzazione)} (${fmtOra(c.ultima_sincronizzazione.ora)}) ${c.ultima_sincronizzazione.messaggio || ""}` : "nessuna ancora")));
    c.avvisi.forEach(a => stato.push(h("p", { class: "avviso" }, a)));
    (c.ultima_sincronizzazione && c.ultima_sincronizzazione.avvisi || []).forEach(a => stato.push(h("p", { class: "avviso" }, a)));
  }
  // G30-01, stessa forma (§4.2): «Salva la cartella» e «Spegni la condivisione» sono serializzati; mentre uno è in
  // corso i comandi della vista sono bloccati, così uno spegnimento non può essere seguito da un salvataggio più vecchio
  let occupato = false;
  let radice = null;
  const operazione = fn => carica(async () => {
    if (occupato) return;
    occupato = true;
    try { await bloccaDurante([...radice.querySelectorAll("input, button")], fn, TESTO_BLOCCO, `cartella:${pid}`); } finally { occupato = false; }
  });
  radice = h("div", {}, h("h2", {}, "Condivisione con il collega"),
    h("div", { class: "scheda" }, stato,
      h("button", { disabled: !c.attiva, onclick: () => carica(async () => {
        const cs = contestoScrittura();  // G27-03
        const r = await sincronizza(true).catch(e => { avvisa(e.message, "errore"); return null; });
        if (r) { avvisaSync(r); }
        aggiornaDopoScrittura(cs);
      }) }, "Sincronizza ora"),
      c.attiva ? null : h("p", { class: "piccolo" }, "Il pulsante si attiva quando indichi una cartella di scambio qui sotto."),
      h("p", { class: "piccolo" }, "La sincronizzazione parte da sola all'apertura e poi ogni 5 minuti, se la cartella è impostata.")),
    h("div", { class: "scheda" }, h("h3", {}, c.attiva ? "Cambia la cartella di scambio" : "Attiva la condivisione"), istruzioniCartella(),
      campo("Cartella di scambio", cart),
      h("div", { class: "barra" },
        h("button", { class: "secondario", onclick: () => verifica.verifica() }, "Verifica"),
        h("button", { onclick: () => operazione(async () => {
          const valore = cart.value, generazione = generazioneVista, cs = contestoScrittura(cart.closest(".scheda"));
          if (!(await verifica.verifica())) return;
          // G25-01: se durante la verifica sono cambiati percorso, sezione o cartella, non si salva nulla
          if (S.pid !== pid || generazioneVista !== generazione || verifica.valore() !== valore) {
            avvisa("Salvataggio annullato: durante la verifica sono cambiati il percorso, la sezione o la cartella.", "errore");
            return;
          }
          await api("PATCH", `/api/percorsi/${pid}`, { cartella_scambio: valore.trim().replace(/^"|"$/g, "") });
          await ricarica();
          if (S.pid === pid) { avvisa("Cartella di scambio salvata."); avviaSync(); aggiornaDopoScrittura(cs); }
        }) }, "Salva la cartella"),
        c.attiva ? h("button", { class: "secondario", onclick: () => operazione(async () => { const cs = contestoScrittura(); await spegniCondivisione(pid); aggiornaDopoScrittura(cs); }) }, "Spegni la condivisione") : null),
      esito));
  return legaVista(`cartella:${pid}`, radice);  // G32, stessa forma: una vista ridisegnata durante il salvataggio nasce bloccata
}

// ------------------------------------------------------------------ assistente AI

async function vistaAssistente() {
  const imp = S.stato.impostazioni;
  const radice = h("div", {}, h("h2", {}, "Assistente AI"));
  if (!imp.ai_attiva) {
    radice.append(h("div", { class: "scheda" },
      h("p", {}, "L'assistente è spento. Il programma funziona pienamente anche senza: l'assistente può solo aiutarti a leggere i documenti della scuola e proporre compiti o domande, che tu approvi una per una."),
      h("p", { class: "piccolo" }, "Finché è spento il programma non invia nulla in rete."),
      legato("impostazioni-ai", h("button", { onclick: ev => carica(async () => { const c = contestoScrittura(); await bloccaDurante([ev.currentTarget], async () => { await api("POST", "/api/impostazioni", { ai_attiva: true }); await ricarica(); }, TESTO_BLOCCO, "impostazioni-ai"); aggiornaDopoScrittura(c); }) }, "Accendi l'assistente"))));
    return radice;
  }
  const chiaviPresenti = await api("GET", "/api/chiavi");
  const docs = await api("GET", `/api/percorsi/${S.pid}/documenti`);
  const servizio = imp.ai_servizio;
  const info = S.stato.servizi.find(s => s.id === servizio);
  const selServ = selezione(S.stato.servizi.map(s => [s.id, s.nome]), servizio);
  const modello = h("input", { type: "text", value: (imp.ai_modello || {})[servizio] || "" });
  // C-G7 (collaudo B, 5/12/2026; D-109): l'indirizzo di Ollama si imposta dall'interfaccia, con la regola del server
  // (solo indirizzi del computer stesso). Prima era impostabile solo dall'API.
  const indirizzoOllama = h("input", { type: "text", id: "indirizzo-ollama", value: imp.ollama_url || "" });
  const msgImp = h("p", { "aria-live": "polite" });
  radice.append(h("div", { class: "scheda" },
    h("div", { class: "barra" }, h("strong", {}, "L'assistente è acceso."),
      legato("impostazioni-ai", h("button", { class: "secondario", onclick: ev => carica(async () => { const c = contestoScrittura(); await bloccaDurante([ev.currentTarget], async () => { await api("POST", "/api/impostazioni", { ai_attiva: false }); dimenticaMessaggiPonte(); await ricarica(); }, TESTO_BLOCCO, "impostazioni-ai"); aggiornaDopoScrittura(c); }) }, "Spegni l'assistente"))),
    campo("Servizio", legato("impostazioni-ai", selServ)),
    servizio !== "ponte" ? campo("Modello (puoi cambiarlo se il fornitore lo rinomina)", legato("impostazioni-ai", modello)) : h("p", { class: "piccolo" }, "Con il ponte non serve nessuna chiave: il programma prepara un messaggio che copi nella chat che usi di solito, poi incolli qui la risposta."),
    servizio === "ollama" ? campo("Indirizzo di Ollama", legato("impostazioni-ai", indirizzoOllama), "Lascia http://127.0.0.1:11434 se non hai cambiato le impostazioni di Ollama. Sono ammessi solo indirizzi del tuo computer (127.0.0.1, localhost o ::1).") : null,
    // G32-02 (audit giro 32): le scritture delle impostazioni dell'assistente (servizio, modello, accensione) sono
    // una sola operazione per volta, fino alla rilettura: due salvataggi non possono arrivare in ordine inverso
    legato("impostazioni-ai", h("button", { onclick: ev => carica(async () => {
      const c = contestoScrittura(selServ.closest(".scheda"));  // G27-03
      await bloccaDurante([ev.currentTarget], async () => {
        await api("POST", "/api/impostazioni", { ai_servizio: selServ.value, ...(selServ.value !== "ponte" && selServ.value === servizio ? { ai_modello: { [servizio]: modello.value } } : {}), ...(selServ.value === "ollama" && servizio === "ollama" ? { ollama_url: indirizzoOllama.value.trim() } : {}) });
        await ricarica(); avvisa("Scelta salvata.");
      }, TESTO_BLOCCO, "impostazioni-ai");
      aggiornaDopoScrittura(c);
    }) }, "Salva la scelta")), msgImp));
  if (info && ["openai", "anthropic", "gemini"].includes(servizio)) {
    const chiave = h("input", { type: "password", autocomplete: "off", id: "chiave-api" });
    // G31-01 (audit giro 31): salvataggio ed eliminazione della chiave si escludono: mentre uno è in corso sono
    // bloccati il campo e entrambi i pulsanti
    const comandiChiave = () => [...chiave.closest(".scheda").querySelectorAll("input, button")];
    radice.append(legaVista(`chiave:${servizio}`, h("div", { class: "scheda" }, h("h3", {}, `Chiave API di ${info.nome}`),
      ...statoChiave(chiaviPresenti, servizio),
      campo("Chiave API", chiave, "Viene tenuta nel portachiavi del sistema; se non c'è, vale solo finché il programma resta aperto."),
      h("div", { class: "barra" },
        h("button", { onclick: () => carica(async () => { const c = contestoScrittura(chiave.closest(".scheda")); const r = await bloccaDurante(comandiChiave(), () => api("POST", `/api/chiavi/${servizio}`, { chiave: chiave.value }), TESTO_BLOCCO, `chiave:${servizio}`); if (r === undefined) return; chiave.value = ""; avvisa(r.avviso || "Chiave salvata.", r.avviso ? "errore" : "ok"); aggiornaDopoScrittura(c); }) }, "Salva la chiave"),
        mostraEliminaChiave(chiaviPresenti, servizio) ? h("button", { class: "secondario", onclick: () => carica(async () => { const c = contestoScrittura(); let r; try { r = await bloccaDurante(comandiChiave(), () => api("DELETE", `/api/chiavi/${servizio}`), TESTO_BLOCCO, `chiave:${servizio}`); } catch (e) { rileggiDopoErrore(c); throw e; } if (r && r.avviso) avvisa(r.avviso, "errore"); aggiornaDopoScrittura(c); }) }, "Elimina la chiave") : null))));
  }
  // ---- richiesta
  const scelti = new Set();
  const elencoDocs = docs.length ? h("fieldset", {}, h("legend", {}, "Documenti da far leggere all'assistente"),
    docs.map(d => h("label", { class: "in-linea" }, h("input", { type: "checkbox", onchange: e => { e.target.checked ? scelti.add(d.id) : scelti.delete(d.id); } }), `${d.nome_originale} — ${d.copertura_testo}`)))
    : h("p", { class: "avviso" }, "Non c'è ancora nessun documento caricato: caricane uno nella sezione Documenti.");
  const risultato = h("div", { "aria-live": "polite" });
  const zonaProposte = h("div", {});
  // G28-03 (audit giro 28): l'arrivo di nuove proposte non sostituisce quella che l'utente sta correggendo; la
  // sostituisce solo la sua approvazione o il suo rifiuto (`consumata`)
  const correzioniInCorso = () => [...zonaProposte.querySelectorAll("input, textarea, select")].some(el => campiModificati.has(el));
  // G30-02 (audit giro 30): vale solo la lettura avviata per ultima; una risposta più vecchia arrivata dopo non
  // sostituisce lo stato più recente (per esempio ripresentando una proposta già approvata)
  let ultimaLettura = 0;
  const aggiornaProposte = consumata => carica(async () => {
    if (!consumata && correzioniInCorso()) { avvisa("Sono arrivate nuove proposte: le vedrai dopo aver approvato o rifiutato quella che stai correggendo."); return; }
    const mia = ++ultimaLettura;
    const nuova = await vistaProposte(aggiornaProposte);
    if (mia !== ultimaLettura) return;
    if (!consumata && correzioniInCorso()) { avvisa("Sono arrivate nuove proposte: le vedrai dopo aver approvato o rifiutato quella che stai correggendo."); return; }
    zonaProposte.replaceChildren(nuova);
  });
  if (servizio === "ponte") radice.append(richiestaPonte(elencoDocs, scelti, risultato, aggiornaProposte));
  else radice.append(richiestaDiretta(servizio, info, elencoDocs, scelti, risultato, aggiornaProposte));
  radice.append(risultato, h("h3", {}, "Proposte dell'assistente"), zonaProposte);
  aggiornaProposte();
  return radice;
}

function avvisoPrivacy(servizio, info, procedi) {
  // avviso prima del primo uso con un servizio in rete (si ricorda per servizio, nelle impostazioni)
  // G3-08 (audit giro 3): vale solo il consenso booleano true; anche il ponte ha il suo avviso
  if (!info || !(info.in_rete || info.avviso_copia) || (S.stato.impostazioni.ai_privacy_ok || {})[servizio] === true) return procedi();
  const cosa = "il testo dei documenti scelti e, per alcune richieste, l'elenco dei compiti del percorso (titoli, scadenze, stati)";
  const testo = info.avviso_copia
    ? `Il messaggio che prepari contiene ${cosa}. Il programma non invia nulla, ma se incolli il messaggio in una chat esterna (ChatGPT, Claude, Gemini o altre) lo invii tu a quel servizio. Non scegliere documenti con dati personali di alunni o di colleghi e, prima di incollarlo, togli dal messaggio ciò che non serve.`
    // G69-03 (audit giro 69): Ollama elabora sul computer, salvo i modelli «cloud», che inviano i dati in rete
    : servizio === "ollama"
      ? `Con Ollama ${cosa} vengono elaborati sul tuo computer; se scegli un modello «cloud» di Ollama, invece, vengono inviati ai server di Ollama su internet. Non scegliere documenti con dati personali di alunni o di colleghi. L'invio avviene solo quando premi il pulsante di invio.`
      : `Vengono inviati a ${info.nome}, un servizio esterno su internet, ${cosa}. Non scegliere documenti con dati personali di alunni o di colleghi. L'invio avviene solo quando premi il pulsante di invio.`;
  // G35-01 (audit giro 35): conferma e annullamento si escludono. Mentre il consenso si salva, «Annulla» (e il tasto
  // Esc) non chiudono la finestra; se la finestra è stata annullata, la prosecuzione non parte.
  let inCorso = false, annullato = false;
  const chiudi = () => { annullato = true; dlg.close(); dlg.remove(); };
  const continua = h("button", { onclick: () => carica(async () => {
    if (inCorso || annullato) return;
    inCorso = true;
    try {
      await bloccaDurante([continua, annulla], async () => {
        await api("POST", "/api/impostazioni", { ai_privacy_ok: { [servizio]: true } }); await ricarica();
      }, "Salvataggio della scelta in corso: la richiesta parte appena è finito.");
    } finally { inCorso = false; }
    if (annullato) return;
    dlg.close(); dlg.remove(); procedi();
  }) }, "Ho capito, continua");
  const annulla = h("button", { class: "secondario", onclick: () => { if (!inCorso) chiudi(); } }, "Annulla");
  const dlg = h("dialog", { "aria-labelledby": "titolo-privacy" },
    h("h2", { id: "titolo-privacy" }, "Avviso sulla privacy"),
    h("p", {}, testo),
    h("div", { class: "barra" }, continua, annulla));
  dlg.addEventListener("cancel", ev => { ev.preventDefault(); if (!inCorso) chiudi(); });
  document.body.append(dlg); dlg.showModal();
}

// G37-01/02 (audit giro 37): le richieste all'assistente di un percorso (richiesta diretta, preparazione e
// importazione del ponte) sono una sola operazione per volta, legata per chiave come le scritture (D-067): una vista
// ridisegnata mentre una richiesta è in corso nasce bloccata, e alla fine viene riletta (G37-03)
const chiaveAssistente = pid => `assistente:${pid}`;

function richiestaDiretta(servizio, info, elencoDocs, scelti, risultato, aggiornaProposte) {
  const testo = h("textarea", { id: "richiesta" });
  const chiave = chiaveAssistente(S.pid);
  return legaVista(chiave, h("div", { class: "scheda" }, h("h3", {}, "Chiedi all'assistente"),
    campo("Cosa vuoi chiedere?", testo, "Per esempio: «Elenca i compiti con scadenza nel decreto di nomina»."), elencoDocs,
    info.in_rete ? h("p", { class: "avviso" }, `Il testo dei documenti scelti viene inviato a ${info.nome}.`) : null,
    h("button", { onclick: ev => {
      if (!testo.value.trim()) { avvisa("Scrivi cosa vuoi chiedere all'assistente.", "errore"); return; }
      const invia = ev.currentTarget;
      const pid = S.pid, richiesta = testo.value, documenti = [...scelti];  // G25-01, stessa forma: catturati al clic
      avvisoPrivacy(servizio, info, () => carica(async () => {
        // G36-02, stessa forma (§4.2): una richiesta per volta; il risultato mostrato è quello dell'ultima inviata
        // G37-01: la chiave è quella del percorso da cui parte la richiesta; un errore fa fallire l'operazione (niente
        // rilettura della vista superata, G35-02) e si mostra dopo lo sblocco
        let errore = null;
        try {
          await bloccaDurante([testo, invia, ...elencoDocs.querySelectorAll("input")], async () => {
            risultato.replaceChildren(h("p", {}, "Attendo la risposta dell'assistente…"));
            // G25-03 (audit giro 25): il servizio che l'utente vede è una condizione della richiesta
            const r = await api("POST", `/api/percorsi/${pid}/ai/esegui`, { richiesta, documenti_ids: documenti, servizio_atteso: servizio });
            const esito = `${r.proposte.length} proposte create (nessuna è ancora un dato: le decidi tu nella sezione Assistente AI).`;
            risultato.replaceChildren(h("div", { class: "scheda" }, h("p", {}, esito),
              r.errori.map(e => h("p", { class: "avviso" }, e)), (r.avvisi || []).map(x => h("p", { class: "avviso" }, x)), r.dichiarazioni.flatMap(d => (d.copertura || []).map(c => h("p", { class: "piccolo" }, c)))));
            // G36-01 (audit giro 36): se nel frattempo l'utente ha cambiato sezione, esito ed errori diventano avvisi
            if (!risultato.isConnected) { avvisa(esito); [...r.errori, ...(r.avvisi || [])].forEach(e => avvisa(e, "avviso")); }
          }, "Richiesta all'assistente in corso: i comandi si riattivano appena arriva la risposta.", chiaveAssistente(pid));
        } catch (e) { errore = e; }
        if (errore) {
          const riquadro = h("p", { class: "errore", role: "alert" });
          risultato.replaceChildren(riquadro);
          mostraErrore(riquadro, errore.message);  // G36-01: visibile anche se la sezione è cambiata
          return;
        }
        if (risultato.isConnected) aggiornaProposte();
      }));
    } }, "Invia la richiesta all'assistente")));
}

// G38-01 (audit giro 38): il messaggio preparato non è un dato dell'archivio, quindi una rilettura non lo ritrova.
// Si conserva per percorso finché il programma resta aperto (solo in memoria, come quando era nella pagina): una
// vista del ponte ridisegnata durante la preparazione, o riaperta dopo, mostra l'ultimo messaggio preparato.
const messaggiPonte = new Map();        // pid -> risposta di «prepara» { messaggio, copertura, subagente }
// G39-01 (audit giro 39): ogni volta che i messaggi vengono dimenticati (assistente spento) cambia l'epoca; una
// preparazione partita in un'epoca precedente non conserva né mostra il suo messaggio
let epocaPonte = 0;
function dimenticaMessaggiPonte() {
  messaggiPonte.clear();
  epocaPonte++;
}

function mostraMessaggioPonte(zonaMsg, r, ripreso = false) {
  const pre = h("textarea", { readonly: true, id: "messaggio-ponte", "aria-label": "Messaggio da copiare", rows: "10" }, r.messaggio);
  // G39-02 (audit giro 39): il messaggio dice per quale subagente è stato preparato (la risposta va importata con quello)
  const sub = (r.subagente || "").replaceAll("_", " ");
  zonaMsg.replaceChildren(h("p", { class: "piccolo" }, ripreso
    ? `Ultimo messaggio preparato per questo percorso, per «${sub}» (con l'istruzione e i documenti scelti allora):`
    : `Messaggio pronto per «${sub}»:`), pre,
    h("button", { class: "secondario", onclick: async () => {
      // G8-07 (audit giro 8): «copiato» solo se la copia è riuscita davvero
      let copiato = false;
      try { await navigator.clipboard.writeText(r.messaggio); copiato = true; }
      catch (e) { pre.focus(); pre.select(); try { copiato = document.execCommand("copy") === true; } catch (e2) { copiato = false; } }
      if (copiato) avvisa("Messaggio copiato negli appunti.");
      else { pre.focus(); pre.select(); avvisa("Copia automatica non riuscita: il testo è selezionato, premi Ctrl+C (Cmd+C su Mac).", "errore"); }
    } }, "Copia"), ...r.copertura.map(c => h("p", { class: c.testo_disponibile === false ? "avviso" : "piccolo" }, `Copertura: ${c.dichiarazione}`)));  // G7-02: la stessa frase inviata all'assistente
}

function richiestaPonte(elencoDocs, scelti, risultato, aggiornaProposte) {
  const sub = selezione(S.stato.subagenti.map(s => [s.nome, `${s.nome.replaceAll("_", " ")} — ${s.descrizione}`]), S.stato.subagenti[0].nome);
  const istr = h("textarea", {});
  const zonaMsg = h("div", { "aria-live": "polite", id: "zona-messaggio-ponte" });
  let ultimaPreparazione = 0;
  const incolla = h("textarea", { id: "risposta-incollata" });
  const errore = h("p", { class: "errore", role: "alert", hidden: true });
  const chiave = chiaveAssistente(S.pid);
  if (messaggiPonte.has(S.pid)) {  // G38-01
    const conservato = messaggiPonte.get(S.pid);
    mostraMessaggioPonte(zonaMsg, conservato, true);
    // G39-02: la vista riaperta propone il subagente del messaggio, così la risposta si importa con il suo schema
    if ([...sub.options].some(o => o.value === conservato.subagente)) sub.value = conservato.subagente;
  }
  // G37-02 (audit giro 37): preparazione e importazione condividono la chiave del percorso: si escludono a vicenda e
  // ciascuna blocca tutti i comandi del ponte, che tornano esattamente come erano quando l'operazione finisce
  return legaVista(chiave, h("div", { class: "scheda" }, h("h3", {}, "Ponte copia-incolla"),
    h("ol", {}, h("li", {}, "Scegli cosa far fare e i documenti, poi premi «Prepara messaggio»."), h("li", {}, "Copia il messaggio e incollalo nella chat che usi di solito."), h("li", {}, "Copia la risposta della chat e incollala qui sotto.")),
    campo("Cosa deve fare l'assistente", sub), campo("Istruzione (facoltativa)", istr), elencoDocs,
    h("button", { onclick: ev => { const bottone = ev.currentTarget; const pid = S.pid, dati = { subagente: sub.value, istruzione: istr.value, documenti_ids: [...scelti] }; avvisoPrivacy("ponte", S.stato.servizi.find(x => x.id === "ponte"), () => carica(async () => {
      // G36-02 (audit giro 36): una preparazione per volta (scelte bloccate fino al messaggio) e vale solo l'ultima
      const mia = ++ultimaPreparazione;
      const epoca = epocaPonte;  // G39-01
      await bloccaDurante([sub, istr, bottone, ...elencoDocs.querySelectorAll("input")], async () => {
      const r = await api("POST", `/api/percorsi/${pid}/ai/ponte/prepara`, dati);  // G25-01, stessa forma
      if (mia !== ultimaPreparazione) return;
      if (epoca !== epocaPonte) return;  // G39-01: l'assistente è stato spento durante la preparazione
      r.subagente = dati.subagente;  // G39-02
      messaggiPonte.set(pid, r);  // G38-01
      // il messaggio va nella zona del ponte che è nella pagina ora (anche se la vista è stata ridisegnata); se il
      // ponte di quel percorso non è aperto, un avviso dice dove trovarlo
      const attuale = document.getElementById("zona-messaggio-ponte");
      const zona = zonaMsg.isConnected ? zonaMsg : (attuale && S.pid === pid ? attuale : null);
      if (zona) mostraMessaggioPonte(zona, r);
      else avvisa("Messaggio del ponte pronto: lo trovi nella sezione Assistente AI.");
      }, "Preparazione del messaggio in corso: i comandi si riattivano appena è pronto.", chiaveAssistente(pid));
    })); } }, "Prepara messaggio"), zonaMsg,
    h("h4", {}, "Incolla la risposta"), campo("Risposta della chat", incolla), errore,
    h("button", { onclick: async ev => {
      errore.hidden = true;
      const pid = S.pid;
      try {
        const r = await bloccaDurante([incolla, ev.currentTarget], () => api("POST", `/api/percorsi/${pid}/ai/ponte/importa`, { subagente: sub.value, testo: incolla.value }),
          "Importazione della risposta in corso: i comandi si riattivano appena è finita.", chiaveAssistente(pid));
        if (r === undefined) return;  // rifiutata perché un'altra richiesta è in corso: il motivo è già un avviso
        incolla.value = ""; avvisa(`${r.proposte.length} proposte importate: nessuna è ancora un dato.`); (r.avvisi || []).forEach(x => avvisa(x, "avviso")); aggiornaProposte();  // G29-04
      } catch (e) { mostraErrore(errore, e.message); }
    } }, "Importa la risposta")));
}

async function vistaProposte(aggiorna) {
  const tutte = await api("GET", `/api/percorsi/${S.pid}/ai/proposte?stato=in_attesa`);
  if (!tutte.length) return h("p", {}, "Nessuna proposta in attesa.");
  const p = tutte[0];
  const c = p.contenuto;
  const titoliCompiti = new Map(c.piano ? (await api("GET", `/api/percorsi/${S.pid}/compiti`)).map(x => [x.id, x.titolo]) : []);
  const cit = p.citazione;
  let esito;
  const dove = x => x.senza_pagine ? "nel testo unico" : `a pagina ${x.pagina}`;  // G2-07 (audit giro 2)
  // D-058 (decisione del committente): il programma non dichiara mai che la citazione è nel documento; avvisa solo
  // quando non la trova nel testo che ha letto
  if (p.verifica_citazione === "trovata") esito = h("p", { id: "esito-citazione" }, `Riferimento indicato dall'assistente ${dove(cit)}: il programma non attesta che il brano sia nel documento, controllalo sull'originale.`);
  else if (p.verifica_citazione === "non_trovata") esito = h("p", { class: "errore" }, "Citazione NON riscontrata nel testo che il programma ha letto, nella posizione indicata: controllala sull'originale prima di approvare."  /* G50-03 (audit giro 50): l'esito riguarda il testo letto, non il documento */);
  else esito = h("p", { class: "avviso" }, "Nessuna citazione: la proposta non si può verificare sul documento.");
  const campi = {};
  let editor;
  if (p.tipo === "nuovo_compito") {
    campi.titolo = h("input", { type: "text", value: c.titolo });
    campi.descrizione = h("textarea", {}, c.descrizione || "");
    campi.proprietario = selezione(S.stato.proprietari.map(k => [k, NOME_RUOLO[k]]), c.proprietario);
    campi.fase = selezione(Object.entries(S.stato.fasi), c.fase);
    campi.scadenza = campoData(c.scadenza || "");
    campi.consegna_a = h("input", { type: "text", value: c.consegna_a || "" });
    editor = [campo("Titolo", campi.titolo), campo("Descrizione", campi.descrizione), campo("Chi lo deve fare", campi.proprietario), campo("Fase", campi.fase),
      campo("Scadenza", campi.scadenza), avvisoDataFuoriAnno(campi.scadenza), campo("Consegna a", campi.consegna_a)];
    if (c.scadenza) {
      // D-054: una data proposta dall'assistente si registra sempre come inserita da te
      editor.push(h("p", { class: "piccolo" }, "Approvando, la data si registra come inserita da te (natura «utente»): la citazione resta nella fonte come riferimento, da controllare sul documento originale."));
    }
  } else if (p.tipo === "punto_aperto") {
    campi.domanda = h("input", { type: "text", value: c.domanda });
    campi.cosa_dicono_documenti = h("textarea", {}, c.cosa_dicono_documenti || "");
    campi.a_chi_chiedere = h("input", { type: "text", value: c.a_chi_chiedere || "" });
    editor = [campo("Domanda", campi.domanda), campo("Cosa dicono i documenti", campi.cosa_dicono_documenti), campo("A chi chiedere", campi.a_chi_chiedere)];
  } else {
    editor = [h("p", {}, c.risposta || ""), (c.citazioni || []).map(x => h("blockquote", {}, `«${x.testo}»`)),
      // G29-05 (audit giro 29): ogni nota del piano porta il titolo del compito a cui si riferisce
      c.piano ? h("ul", { class: "piano" }, c.piano.map(x => h("li", {}, h("strong", {}, titoliCompiti.get(x.compito_id) || "Compito non più presente nel percorso"), ": ", x.nota))) : null, c.non_riscontrato ? h("p", { class: "piccolo" }, `Non riscontrato: ${c.non_riscontrato}`) : null,
      h("p", { class: "piccolo" }, "Questa è una risposta informativa: approvarla non aggiunge dati al percorso.")];
  }
  const pulsanti = [];
  const errore = h("p", { class: "errore", role: "alert", hidden: true });
  const scheda = h("div", { class: "scheda proposta", "data-proposta": p.id },
    h("p", { class: "piccolo" }, `Proposta 1 di ${tutte.length} — tipo: ${p.tipo.replaceAll("_", " ")} — da: ${p.subagente.replaceAll("_", " ")}`),
    cit && cit.testo ? h("blockquote", {}, `«${cit.testo}»`, h("div", { class: "piccolo" }, `${cit.nome_documento || "documento"}, ${cit.senza_pagine ? "testo unico" : "pagina " + cit.pagina}`)) : null,
    esito, p.contenuto.nota_verifica ? h("p", { class: "piccolo" }, p.contenuto.nota_verifica) : null,
    h("p", { class: "piccolo" }, "Puoi correggere i campi prima di approvare. Nulla entra nei tuoi dati finché non premi «Approva»."),
  );
  pulsanti.push(
      h("button", { onclick: async () => {
        errore.hidden = true;
        const mod = {};
        try {
          for (const [k, el] of Object.entries(campi)) { const v = "iso" in el ? el.iso : el.value; const orig = c[k] ?? ""; if (v !== orig && !(v === "" && orig === null)) mod[k] = v || null; }
          await bloccaDurante([...Object.values(campi), ...pulsanti], async () => { await api("POST", `/api/proposte/${p.id}/approva`, { modifiche: mod }); avvisa("Proposta approvata."); await aggiorna(true); }, TESTO_BLOCCO, `proposta:${p.id}`); }
        catch (e) { mostraErrore(errore, e.message); }
      } }, "Approva"),
      h("button", { class: "secondario", onclick: async () => {
        try { await bloccaDurante([...Object.values(campi), ...pulsanti], async () => { await api("POST", `/api/proposte/${p.id}/rifiuta`); avvisa("Proposta rifiutata."); await aggiorna(true); }, TESTO_BLOCCO, `proposta:${p.id}`); }
        catch (e) { mostraErrore(errore, e.message); }
      } }, "Rifiuta"));
  // G32, stessa forma (§4.2): campi e pulsanti della proposta sono legati all'operazione sulla proposta; se la
  // scheda viene ridisegnata mentre l'approvazione è in corso, la nuova nasce già bloccata
  scheda.append(legato(`proposta:${p.id}`, h("fieldset", { class: "senza-bordo" }, editor, errore, h("div", { class: "barra" }, ...pulsanti))));
  return scheda;
}

// ------------------------------------------------------------------ impostazioni

async function vistaImpostazioni() {
  const s = S.stato;
  const esci = h("p", { "aria-live": "polite" });
  return h("div", {}, h("h2", {}, "Impostazioni"),
    h("div", { class: "scheda" }, h("h3", {}, "Esporta"),
      h("div", { class: "barra" },
        h("a", { class: "pulsante", href: `/api/percorsi/${S.pid}/esporta/xlsx`, download: "" }, "Esporta in Excel"),
        h("a", { class: "pulsante", href: `/api/percorsi/${S.pid}/esporta/ics`, download: "" }, "Esporta il calendario (.ics)"),
        h("a", { class: "pulsante secondario", href: "/api/backup", download: "" }, "Scarica il backup")),
      h("p", { class: "piccolo" }, "Il backup contiene i dati e il testo estratto dei documenti, ma non i file dei documenti caricati.")),
    h("div", { class: "scheda" }, h("h3", {}, "Ripristinare un backup"),
      // G3-06 (audit giro 3): qui l'archivio non è mai vuoto, quindi niente pulsante destinato a essere rifiutato
      h("p", {}, "Un backup si ripristina solo su un programma ancora vuoto, per non sovrascrivere nulla: per esempio su un computer nuovo. Lì, al primo avvio, trovi «Oppure: ripristina un backup» sotto la scelta del ruolo.")),
    h("div", { class: "scheda" }, h("h3", {}, "Chiudi il programma"),
      h("button", { class: "pericolo", onclick: async () => {
        try { const r = await api("POST", "/api/esci"); esci.textContent = r.messaggio; esci.className = "ok-testo"; clearInterval(timerSync); }
        catch (e) { esci.textContent = e.message; esci.className = "errore"; }
      } }, "Chiudi il programma"), esci),
    h("div", { class: "scheda" }, h("h3", {}, "Informazioni"),
      h("dl", {}, h("dt", {}, "Programma"), h("dd", {}, s.app), h("dt", {}, "Versione"), h("dd", {}, s.versione),
        h("dt", {}, "Editore"), h("dd", {}, s.editore), h("dt", {}, "Licenza"), h("dd", {}, s.licenza),
        // D-116: dove stanno davvero i dati (nel pacchetto dello Store è una cartella nascosta del pacchetto)
        h("dt", {}, "Cartella dei dati"), h("dd", { class: "percorso-dati" }, s.cartella_dati || "—"))));
}

inizio();
