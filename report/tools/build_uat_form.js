const fs = require("fs");
const d = require("docx");
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType, AlignmentType, HeadingLevel, BorderStyle, PageOrientation } = d;
const out = process.argv[2];
const F = "Times New Roman";
const rows = [
 ["UAT-01","Бағыт, баға және күн бойынша тур табу","Тек сәйкес жарияланған турлар шығады; бос нәтиже түсіндіріледі"],
 ["UAT-02","Шығу күні, 2 қатысушы және қызмет таңдау","Растауға дейін толық KZT сомасы мен шарттар көрінеді; рәсімдеуден кейін сома өзгермейді"],
 ["UAT-03","Өтінім рәсімдеу және сынақ төлем","Растау, кабинеттегі өтінім, құжат және күнтізбе файлы бар"],
 ["UAT-04","Төленген өтінімнен бас тарту","Алдын ала сома нақты қайтарыммен сәйкес; мәртебе мен тарих жаңарды"],
 ["UAT-05","Міндетті өрісті бос қалдыру","Түсінікті ескерту; толтырылған өрістер сақталады; өтінім жасалмайды"],
 ["UAT-06","Бөтен өтінім сілтемесін ашу","Бөтен деректер көрсетілмейді, қатынас тыйылады"],
 ["UAT-07","Туроператор бөтен турды өзгерте алмайды","Өз өзгерісі сақталады; бөтен тур өзгермейді"],
 ["UAT-08","Өтінімді себепсіз қабылдамау әрекеті","Әрекет орындалмайды, себеп талап етіледі"],
 ["UAT-09","Телефонда ru/kk/en ауыстыру","Жазулар түсінікті; өрістер жоғалмайды; көлденең айналдыру жоқ"],
 ["UAT-10","P2-өтініш жасау және қолдау жауабы","Өтініш тіркеледі, басымдығы көрінеді, жауап хат алмасуда шығады"],
];
const border = { style: BorderStyle.SINGLE, size: 4, color: "808080" };
const borders = { top: border, bottom: border, left: border, right: border };
const cell = (text, w, o = {}) => new TableCell({ width: { size: w, type: WidthType.DXA }, borders, shading: o.fill ? { type: ShadingType.CLEAR, color: "auto", fill: o.fill } : undefined,
  margins: { top: 60, bottom: 60, left: 80, right: 80 },
  children: [new Paragraph({ children: [new TextRun({ text, font: F, size: o.size || 20, bold: !!o.bold })] })] });
const W = [1000, 2900, 3700, 1800, 1300, 3400, 1300]; // landscape A4 content ≈ 15400
const head = ["ID","Сценарий","PASS шарты","PASS / FAIL","Issue ID","Тексерушінің түсініктемесі","Уақыты"];
const table = new Table({ width: { size: W.reduce((a,b)=>a+b), type: WidthType.DXA }, columnWidths: W, rows: [
  new TableRow({ tableHeader: true, children: head.map((h,i)=>cell(h, W[i], { bold: true, fill: "D9E2F3" })) }),
  ...rows.map(r => new TableRow({ height: { value: 620, rule: "atLeast" }, children: [cell(r[0],W[0],{bold:true}), cell(r[1],W[1]), cell(r[2],W[2],{size:18}), cell("☐ PASS   ☐ FAIL",W[3],{size:18}), cell("",W[4]), cell("",W[5]), cell("",W[6])] })),
]});
const P = (t, o = {}) => new Paragraph({ spacing: { after: o.after ?? 120 }, alignment: o.align, children: [new TextRun({ text: t, font: F, size: o.size || 22, bold: !!o.bold })] });
const fieldTable = (pairs) => new Table({ width: { size: 15400, type: WidthType.DXA }, columnWidths: [4200, 11200], rows: pairs.map(([a,b]) => new TableRow({ height: { value: 520, rule: "atLeast" }, children: [cell(a, 4200, { bold: true, fill: "F2F2F2" }), cell(b, 11200)] })) });
const doc = new Document({
  styles: { default: { document: { run: { font: F, size: 22 } } } },
  sections: [{ properties: { page: { size: { width: 11906, height: 16838, orientation: PageOrientation.LANDSCAPE }, margin: { top: 720, bottom: 720, left: 720, right: 720 } } },
    children: [
      P("SaparTravel — пайдаланушының қабылдау тестілеуі (UAT) хаттамасы", { bold: true, size: 30, align: AlignmentType.CENTER, after: 80 }),
      P("Бұл форманы тәуелсіз тексеруші мен қол қоюшы қолмен толтырады. Автоматтандырылған тесттердің нәтижесі бұл хаттамаға енгізілмейді.", { size: 20, align: AlignmentType.CENTER, after: 200 }),
      fieldTable([["Күні мен уақыты",""],["Орта (жария сайт / жергілікті) және URL",""],["Құрылғылар мен браузерлер",""],["Ұйымдастырушы (аты-жөні, рөлі)",""],["Тәуелсіз тексеруші (аты-жөні, ұйымы, рөлі)",""]]),
      P("", { after: 120 }),
      table,
      P("", { after: 120 }),
      P("Жалпы шешім:   ☐ Қабылданды      ☐ Ескертулермен қабылданды      ☐ Қабылданбады", { bold: true, after: 120 }),
      P("Ескертулер мен шарттар: ______________________________________________________________________________________________", { after: 240 }),
      fieldTable([["Тәуелсіз тексеруші: аты-жөні",""],["Қолы",""],["Күні",""],["Қабылдаушы (тапсырыс беруші өкілі): аты-жөні, лауазымы",""],["Қолы",""],["Күні",""]]),
      P("", { after: 80 }),
      P("Қол қоюды тек осы адамдар өздері жасайды. Басқа адамның атынан қол қоюға, қолды көшіруге немесе электронды түрде имитациялауға болмайды.", { size: 18 }),
    ] }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(out, b); console.log("ok", out); });
