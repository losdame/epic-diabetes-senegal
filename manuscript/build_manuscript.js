// Builds the manuscript (.docx) from manuscript_{fr,en}.md, the tables in outputs/tables/{lang}
// and the figures in outputs/figures/{lang}.   Usage: node build_manuscript.js fr|en
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell, AlignmentType, HeadingLevel,
  WidthType, BorderStyle, TabStopType, LineRuleType, Footer, PageNumber, LineNumberRestartFormat, VerticalAlign,
} = require("docx");

const lang = process.argv[2] || "fr";
const ROOT = path.resolve(__dirname, "..");
const md = fs.readFileSync(path.join(__dirname, `manuscript_${lang}.md`), "utf8");
const FONT = "Times New Roman";
const TEXT_W = 9071; // A4 width minus 2 x 2.5 cm margins, in DXA
const SZ = 24;       // 12 pt body

// ---------------------------------------------------------------- inline markup
// **bold**, _{sub}, ^{sup}
function runs(text, base = {}) {
  const out = [];
  const re = /(\*\*[^*]+\*\*|_\{[^}]*\}|\^\{[^}]*\})/g;
  let last = 0, m;
  while ((m = re.exec(text)) !== null) {
    if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), font: FONT, ...base }));
    const tok = m[0];
    if (tok.startsWith("**")) out.push(...runs(tok.slice(2, -2), { ...base, bold: true }));
    else if (tok.startsWith("_{")) out.push(new TextRun({ text: tok.slice(2, -1), font: FONT, subScript: true, ...base }));
    else out.push(new TextRun({ text: tok.slice(2, -1), font: FONT, superScript: true, ...base }));
    last = m.index + tok.length;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), font: FONT, ...base }));
  return out;
}

// ---------------------------------------------------------------- helpers
function pngSize(file) {
  const b = fs.readFileSync(file);
  return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
}

function parseCSV(text) {
  text = text.replace(/^\uFEFF/, "");
  const rows = []; let row = [], cell = "", q = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (q) {
      if (c === '"' && text[i + 1] === '"') { cell += '"'; i++; }
      else if (c === '"') q = false;
      else cell += c;
    } else if (c === '"') q = true;
    else if (c === ",") { row.push(cell); cell = ""; }
    else if (c === "\n" || c === "\r") {
      if (c === "\r" && text[i + 1] === "\n") i++;
      row.push(cell); rows.push(row); row = []; cell = "";
    } else cell += c;
  }
  if (cell.length || row.length) { row.push(cell); rows.push(row); }
  return rows.filter(r => r.some(x => x.trim() !== ""));
}

const RULE = { style: BorderStyle.SINGLE, size: 8, color: "000000" };
const THIN = { style: BorderStyle.SINGLE, size: 4, color: "000000" };
const NONE = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };

function caption(label, size = 22) {
  const m = label.match(/^([^–]+–)\s*(.*)$/);
  const kids = m ? [new TextRun({ text: m[1] + " ", bold: true, font: FONT, size }), new TextRun({ text: m[2], font: FONT, size })]
                 : [new TextRun({ text: label, bold: true, font: FONT, size })];
  return kids;
}

function note(text) {
  return new Paragraph({ children: runs(text, { size: 18, color: "333333" }), spacing: { before: 60, after: 240, line: 240 } });
}

function table(name, cap, nt) {
  const file = path.join(ROOT, "outputs", "tables", lang, `${name}.csv`);
  const rows = parseCSV(fs.readFileSync(file, "utf8"));
  const ncol = rows[0].length;
  const len = Array.from({ length: ncol }, (_, j) => Math.max(...rows.map(r => (r[j] || "").length)));
  const weights = len.map((l, j) => Math.max(6, Math.min(l, j === 0 ? 46 : 34)));
  const longest = Array.from({ length: ncol }, (_, j) => Math.max(...rows.map(r => Math.max(...(r[j] || "").split(/\s+/).map(w => w.length)))));
  const minW = longest.map(l => l * 105 + 220);
  const free = TEXT_W - minW.reduce((a, b) => a + b, 0);
  const tot = weights.reduce((a, b) => a + b, 0);
  let widths = weights.map((w, j) => Math.floor(minW[j] + Math.max(0, free) * w / tot));
  widths[0] += TEXT_W - widths.reduce((a, b) => a + b, 0);
  const trs = rows.map((r, i) => new TableRow({
    tableHeader: i === 0,
    cantSplit: true,
    children: r.map((txt, j) => new TableCell({
      width: { size: widths[j], type: WidthType.DXA },
      verticalAlign: VerticalAlign.CENTER,
      margins: { top: 50, bottom: 50, left: 80, right: 80 },
      borders: {
        top: i === 0 ? RULE : NONE,
        bottom: i === 0 ? THIN : (i === rows.length - 1 ? RULE : NONE),
        left: NONE, right: NONE,
      },
      children: [new Paragraph({
        alignment: j === 0 ? AlignmentType.LEFT : AlignmentType.CENTER,
        spacing: { before: 0, after: 0, line: 240 },
        children: runs(txt, { size: 18, bold: i === 0 }),
      })],
    })),
  }));
  return [
    new Paragraph({ children: caption(cap), keepNext: true, spacing: { before: 240, after: 100, line: 276 } }),
    new Table({ width: { size: TEXT_W, type: WidthType.DXA }, columnWidths: widths, rows: trs }),
    note(nt),
  ];
}

function figure(name, cap, nt) {
  const file = path.join(ROOT, "outputs", "figures", lang, `${name}.png`);
  const { w, h } = pngSize(file);
  const maxW = name.startsWith("FigureS1") ? 430 : 600; // px at 96 dpi (≈ 11.4 cm / 15.9 cm)
  const width = maxW, height = Math.round(maxW * h / w);
  return [
    new Paragraph({ alignment: AlignmentType.CENTER, keepNext: true, spacing: { before: 240, after: 80, line: 240, lineRule: LineRuleType.AUTO },
      children: [new ImageRun({ type: "png", data: fs.readFileSync(file), transformation: { width, height },
        altText: { title: cap, description: cap, name } })] }),
    new Paragraph({ children: caption(cap), keepNext: true, spacing: { before: 60, after: 40, line: 276 } }),
    note(nt),
  ];
}

function equation(src) {
  const m = src.match(/^(.*?)\s*\((\d+)\)\s*$/);
  const body = m ? m[1] : src, num = m ? `(${m[2]})` : "";
  return new Paragraph({
    tabStops: [{ type: TabStopType.CENTER, position: Math.round(TEXT_W / 2) }, { type: TabStopType.RIGHT, position: TEXT_W }],
    spacing: { before: 120, after: 120 },
    children: [new TextRun({ text: "\t", font: FONT }), ...runs(body.trim(), { italics: false }),
               new TextRun({ text: "\t" + num, font: FONT })],
  });
}

// ---------------------------------------------------------------- parse markdown
const meta = {};
const children = [];
let inRefs = false;
const blocks = md.split(/\n\s*\n/);
for (const raw of blocks) {
  const b = raw.trim();
  if (!b) continue;
  if (b.startsWith("%")) {
    for (const line of b.split("\n")) {
      const mm = line.match(/^%(\w+)\s+(.*)$/);
      if (mm) meta[mm[1]] = mm[2];
    }
    continue;
  }
  if (b.startsWith("### ")) { children.push(new Paragraph({ heading: HeadingLevel.HEADING_3, children: runs(b.slice(4)) })); continue; }
  if (b.startsWith("## ")) { children.push(new Paragraph({ heading: HeadingLevel.HEADING_2, children: runs(b.slice(3)) })); continue; }
  if (b.startsWith("# ")) {
    const t = b.slice(2);
    inRefs = /^(Références|References)$/.test(t);
    children.push(new Paragraph({ heading: HeadingLevel.HEADING_1, children: runs(t),
      pageBreakBefore: /^(Résumé|Abstract|Références|References|Annexe|Appendix|1\. Introduction)$/.test(t) }));
    continue;
  }
  if (b.startsWith("$$")) { children.push(equation(b.slice(2).trim())); continue; }
  const tm = b.match(/^\[\[(TABLE|FIGURE):([^|]+)\|([^|]+)\|([^\]]*)\]\]$/);
  if (tm) { children.push(...(tm[1] === "TABLE" ? table(tm[2], tm[3], tm[4]) : figure(tm[2], tm[3], tm[4]))); continue; }
  if (inRefs) {
    children.push(new Paragraph({ children: runs(b, { size: 22 }), indent: { left: 567, hanging: 567 },
      spacing: { after: 100, line: 276 } }));
    continue;
  }
  children.push(new Paragraph({ children: runs(b), alignment: AlignmentType.JUSTIFIED, spacing: { after: 160 } }));
}

// ---------------------------------------------------------------- title page
const title = [
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 1200, after: 240, line: 300 },
    children: [new TextRun({ text: meta.TITLE, bold: true, font: FONT, size: 32 })] }),
];
if (meta.SUBTITLE) title.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 480, line: 300 },
  children: [new TextRun({ text: meta.SUBTITLE, italics: true, font: FONT, size: 26 })] }));
title.push(
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 480, after: 80 },
    children: [new TextRun({ text: meta.AUTHOR, bold: true, font: FONT, size: 24 })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 80 },
    children: [new TextRun({ text: meta.AFFIL, font: FONT, size: 22 })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 80 },
    children: [new TextRun({ text: meta.EMAIL, font: FONT, size: 22 })] }),
);

const doc = new Document({
  creator: meta.AUTHOR, title: meta.TITLE,
  styles: {
    default: { document: { run: { font: FONT, size: SZ }, paragraph: { spacing: { line: 360, lineRule: LineRuleType.AUTO } } } },
    paragraphStyles: [
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: 28, bold: true }, paragraph: { spacing: { before: 360, after: 160 }, keepNext: true, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: 24, bold: true }, paragraph: { spacing: { before: 280, after: 120 }, keepNext: true, outlineLevel: 1 } },
      { id: "Heading3", name: "Heading 3", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: 24, bold: true, italics: true }, paragraph: { spacing: { before: 200, after: 100 }, keepNext: true, outlineLevel: 2 } },
    ],
  },
  sections: [{
    properties: {
      page: { size: { width: 11906, height: 16838 }, margin: { top: 1418, bottom: 1418, left: 1418, right: 1418 } },
      lineNumbers: { countBy: 1, restart: LineNumberRestartFormat.CONTINUOUS, distance: 300 },
    },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER,
      children: [new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 20 })] })] }) },
    children: [...title, ...children],
  }],
});

const out = path.join(ROOT, "manuscript", lang === "fr" ? "Manuscrit_EPIC_Diabete_Senegal_FR.docx" : "Manuscript_EPIC_Diabetes_Senegal_EN.docx");
Packer.toBuffer(doc).then(buf => { fs.writeFileSync(out, buf); console.log("written", out); });
