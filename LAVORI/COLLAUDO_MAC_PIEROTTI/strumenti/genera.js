// Genera istruzioni e scheda di riscontro del collaudo su Mac (parte indicata come argomento).
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, BorderStyle, ShadingType,
  AlignmentType, HeadingLevel, PageBreak, LevelFormat, Footer, PageNumber,
} = require("docx");

const C = require(path.resolve(process.argv[2]));
const OUT = process.argv[3];
const FONT = "Arial";
const LARG = 9638; // A4, margini 1134 (2 cm): 11906 - 2*1134
const BORDO = { style: BorderStyle.SINGLE, size: 4, color: "999999" };
const BORDI = { top: BORDO, bottom: BORDO, left: BORDO, right: BORDO };
const CASELLA = "☐";

const stili = {
  default: { document: { run: { font: FONT, size: 22 } } },
  paragraphStyles: [
    { id: "Title", name: "Title", basedOn: "Normal", run: { font: FONT, size: 36, bold: true, color: "1F3864" },
      paragraph: { spacing: { before: 0, after: 120 } } },
    { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
      run: { font: FONT, size: 28, bold: true, color: "1F3864" },
      paragraph: { spacing: { before: 240, after: 120 }, keepNext: true, outlineLevel: 0 } },
    { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
      run: { font: FONT, size: 24, bold: true, color: "1F3864" },
      paragraph: { spacing: { before: 200, after: 80 }, keepNext: true, outlineLevel: 1 } },
  ],
};
const numerazione = {
  config: [
    { reference: "punti", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT,
      style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] },
    { reference: "passi", levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT,
      style: { paragraph: { indent: { left: 540, hanging: 360 } } } }] },
  ],
};
const sezione = (figli) => ({
  properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1134, right: 1134, bottom: 1134, left: 1134 } } },
  footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER,
    children: [new TextRun({ text: "Pagina ", size: 18, color: "777777" }), new TextRun({ children: [PageNumber.CURRENT], size: 18, color: "777777" })] })] }) },
  children: figli,
});

const p = (testo, op = {}) => new Paragraph({ spacing: { after: 100 }, ...op, children: [].concat(testo).map((t) => typeof t === "string" ? new TextRun(t) : t) });
const g = (t) => new TextRun({ text: t, bold: true });
const punto = (testo) => p(testo, { numbering: { reference: "punti", level: 0 }, spacing: { after: 60 } });
const passo = (testo, istanza) => p(testo, { numbering: { reference: "passi", level: 0, instance: istanza }, spacing: { after: 60 } });

function cella(figli, larghezza, op = {}) {
  return new TableCell({ borders: BORDI, width: { size: larghezza, type: WidthType.DXA },
    margins: { top: 80, bottom: 80, left: 120, right: 120 }, ...op, children: figli });
}
function riga2(etichetta, figli, altezza) {
  const L1 = 2300, L2 = LARG - L1;
  return new TableRow({ height: altezza ? { value: altezza, rule: "atLeast" } : undefined, cantSplit: false, children: [
    cella([p(g(etichetta), { spacing: { after: 0 } })], L1, { shading: { fill: "E8EEF7", type: ShadingType.CLEAR, color: "auto" } }),
    cella(figli, L2),
  ] });
}
const tabella = (righe, colonne) => new Table({ width: { size: LARG, type: WidthType.DXA }, columnWidths: colonne, rows: righe });

// ------------------------------------------------------------------ scheda di riscontro
function scheda() {
  const figli = [
    new Paragraph({ style: "Title", children: [new TextRun(`Tutor & Prova su Mac — Scheda di riscontro, Parte ${C.parte} di 3`)] }),
    p("Compila questa scheda mentre fai le prove, seguendo l'ordine. Per ogni prova: fai i passi, confronta con «Cosa dovresti vedere», segna con una X l'esito e quello che ti è successo, aggiungi note e, se puoi, una schermata. Le istruzioni complete sono nell'altro file."),
    new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun("Prima di cominciare")] }),
    tabella([
      riga2("Nome", [p("")]),
      riga2("Data", [p("")]),
      riga2("Chip del Mac", [p(`${CASELLA} Apple (M1, M2, M3, M4…)     ${CASELLA} Intel → fermati e avvisa Massimo`), p("Dove si vede: menu Apple (la mela in alto a sinistra) → Informazioni su questo Mac.", { spacing: { after: 0 } })]),
      riga2("Versione di macOS", [p("(per esempio macOS 15 Sequoia; si vede nella stessa finestra)")]),
      riga2("Browser che si apre", [p(`${CASELLA} Safari   ${CASELLA} Chrome   ${CASELLA} Firefox   ${CASELLA} Altro: ________`)]),
      riga2("Cartella condivisa", [p(`${CASELLA} Vedo nel Finder la cartella condivisa da Massimo (Google Drive)`)]),
    ], [2300, LARG - 2300]),
  ];
  C.prove.forEach((pr, i) => {
    figli.push(new Paragraph({ children: [new PageBreak()] }));
    const extra = [pr.insieme ? "Insieme a Massimo" : null, pr.facoltativa ? "Facoltativa" : null].filter(Boolean).join(" · ");
    figli.push(new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun(`Prova ${pr.n} — ${pr.titolo}`)] }));
    figli.push(p([new TextRun({ text: `Righe del protocollo: ${pr.righe}`, color: "777777", size: 18 }), extra ? new TextRun({ text: `   ·   ${extra}`, bold: true, color: "C00000", size: 20 }) : new TextRun("")]));
    const righe = [];
    if (pr.prima) righe.push(riga2("Prima di iniziare", [p(pr.prima, { spacing: { after: 0 } })]));
    righe.push(riga2("Cosa fare", pr.fare.map((f) => passo(f, i + 10))));
    righe.push(riga2("Cosa dovresti vedere", [p(pr.vedere, { spacing: { after: 0 } })]));
    righe.push(riga2("Cosa ti è successo (segna tutto quello che vale)", pr.scenari.map((s) => p(`${CASELLA}  ${s}`, { spacing: { after: 60 } })).concat([p(`${CASELLA}  Altro (scrivi nelle note)`, { spacing: { after: 0 } })])));
    righe.push(riga2("Esito", [p(`${CASELLA} Come atteso      ${CASELLA} Diverso dall'atteso      ${CASELLA} Non fatto`, { spacing: { after: 0 } })]));
    righe.push(riga2("Note libere (testo dei messaggi, dubbi, impressioni)", [p("")], 1700));
    righe.push(riga2("Schermata (incollala qui)", [p("")], 3600));
    figli.push(tabella(righe, [2300, LARG - 2300]));
  });
  figli.push(new Paragraph({ children: [new PageBreak()] }));
  figli.push(new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun("Osservazioni generali")] }));
  figli.push(p("Qualunque cosa ti abbia colpito: testi poco chiari, passi difficili, cose che ti aspettavi e non ci sono, lentezze."));
  figli.push(tabella([new TableRow({ height: { value: 6000, rule: "atLeast" }, children: [cella([p("")], LARG)] })], [LARG]));
  figli.push(p(""));
  figli.push(p([g("Fine. "), "Salva la scheda e mandala a Massimo."]));
  return new Document({ styles: stili, numbering: numerazione, sections: [sezione(figli)] });
}

// ------------------------------------------------------------------ istruzioni
function istruzioni() {
  const figli = [
    new Paragraph({ style: "Title", children: [new TextRun(`Tutor & Prova su Mac — Istruzioni, Parte ${C.parte} di 3`)] }),
    p("Grazie dell'aiuto! Stai provando sul tuo Mac il programma che aiuta tutor e neoassunto a seguire l'anno di formazione e prova. Tu lo usi come neoassunto, Massimo come tutor dal suo computer Windows. Non devi sapere niente di informatica: basta seguire i passi e scrivere quello che vedi."),
    new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun("Cosa ti serve")] }),
    punto("Il tuo Mac. Controlla che il chip sia Apple (M1, M2, M3, M4…): menu Apple (la mela in alto a sinistra) → Informazioni su questo Mac. Se c'è scritto Intel, non andare avanti e avvisa Massimo."),
    punto("Il file TutorProva-macos.zip, che ti manda Massimo."),
    punto("Google Drive per desktop installato sul Mac, con la cartella condivisa da Massimo visibile nel Finder. Se la cartella compare solo in «Condivisi con me», apri Google Drive sul sito, fai clic destro sulla cartella e scegli «Aggiungi scorciatoia a Il mio Drive»: dopo qualche minuto la vedi nel Finder, sotto Google Drive → Il mio Drive."),
    punto("Un PDF della scuola che hai sul Mac (per esempio il PTOF)."),
    punto("La scheda di riscontro (l'altro file) e circa un'ora di tempo."),
    new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun("Come compilare la scheda")] }),
    punto("Fai le prove nell'ordine della scheda. Ogni prova ha i passi da fare e «Cosa dovresti vedere»."),
    punto(["Per segnare una casella ☐ selezionala e scrivi al suo posto una ", g("X"), "."]),
    punto("Nella lista «Cosa ti è successo» segna tutto quello che vale, anche più di una voce."),
    punto("Nelle note scrivi il testo esatto dei messaggi che compaiono, soprattutto se qualcosa non va come previsto."),
    punto(["Schermata: premi ", g("Cmd + Ctrl + Maiusc + 4"), ", trascina un rettangolo sulla parte da fotografare, poi fai clic nel riquadro «Schermata» della scheda e premi ", g("Cmd + V"), ". (Con Cmd + Maiusc + 4 senza Ctrl la schermata finisce invece sulla Scrivania: puoi trascinarla nel riquadro.)"]),
    new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun("Regole semplici")] }),
    punto("Tutto quello che fai è una prova: alla fine del collaudo si riparte puliti. Non caricare documenti con dati personali di alunni."),
    punto("L'unica «chiave» da usare è quella finta scritta nella prova 14. Non inserire password o chiavi vere nel programma."),
    punto("Se una prova non va come previsto, non è colpa tua: è proprio quello che cerchiamo. Scrivilo e passa alla prova successiva."),
    punto("Se il programma non si apre proprio (prova 1), fermati e avvisa Massimo."),
    punto("Le prove segnate «Insieme a Massimo» richiedono che anche lui faccia qualcosa sul suo computer: mettetevi d'accordo (anche al telefono)."),
    punto("La prova 15 usa il Terminale ed è facoltativa: se non ti senti a tuo agio, segna «Non fatto»."),
    new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun("Il primo avvio su Mac, in breve")] }),
    p("Il Mac può bloccare la prima apertura perché il programma non è ancora distribuito dall'App Store. È previsto:"),
    passo("Chiudi l'avviso con «Fine» (non «Sposta nel Cestino»).", 1),
    passo("Apri Impostazioni di Sistema → Privacy e sicurezza.", 1),
    passo("Scorri in fondo e premi «Apri comunque», poi conferma con password o Touch ID.", 1),
    p("Dalla volta successiva il programma si apre normalmente con un doppio clic."),
    new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun("Alla fine")] }),
    punto(`Salva la scheda con il nome Scheda_Mac_Parte${C.parte}_Pierotti.docx e mandala a Massimo (mail o Google Drive).`),
    punto("Lascia il programma installato: le parti 2 e 3 arriveranno dopo che questa è andata bene."),
  ];
  return new Document({ styles: stili, numbering: numerazione, sections: [sezione(figli)] });
}

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(path.join(OUT, `Istruzioni_Collaudo_Mac_Parte${C.parte}.docx`), await Packer.toBuffer(istruzioni()));
  fs.writeFileSync(path.join(OUT, `Scheda_Riscontro_Mac_Parte${C.parte}.docx`), await Packer.toBuffer(scheda()));
  console.log("ok");
})();
