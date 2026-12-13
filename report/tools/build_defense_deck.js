// Kazakh defense deck for SaparTravel. Every number comes from report/data/*.csv,
// documentation/evidence/* or docs/labs/*; see the notes of each slide for its source.
// Run: NODE_PATH=<dir with pptxgenjs, react, react-dom, react-icons, sharp> node report/tools/build_defense_deck.js
const path = require("path");
const fs = require("fs");
const pptxgen = require("pptxgenjs");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const fi = require("react-icons/fi");

const REPO = path.resolve(__dirname, "../..");
const OUT = process.argv[2] || path.join(REPO, "docs/labs/lab-15/defense.pptx");
const SHOT = (n) => path.join(REPO, "screenshots/pages/desktop", n);
const PHOTO = (id) => path.join(REPO, "frontend/public/photos", `photo-${id}.jpg`);
const csv = (name) => {
  const [head, ...rows] = fs.readFileSync(path.join(REPO, "report/data", name), "utf8").trim().split(/\r?\n/);
  const split = (line) => line.match(/("([^"]*)"|[^,]+)/g).map((v) => v.replace(/^"|"$/g, ""));
  const keys = split(head);
  return rows.map((r) => Object.fromEntries(split(r).map((v, i) => [keys[i], v])));
};

const THEME = {
  name: "SaparTravel Nomad",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "13263B", lt1: "FFFFFF", dk2: "0B1F33", lt2: "EEF3F8",
    accent1: "0E7AC4", accent2: "E2A93B", accent3: "2E9E84", accent4: "C8553D",
    accent5: "6B7C8F", accent6: "8FB8DE", hlink: "0E7AC4", folHlink: "0B1F33",
  },
};
const HEX = THEME.colors;
const NAVY = HEX.dk2, INK = HEX.dk1, SKY = HEX.accent1, GOLD = HEX.accent2, TEAL = HEX.accent3,
  RUST = HEX.accent4, MUTED = HEX.accent5, MIST = HEX.lt2, ICE = HEX.accent6;

async function icon(Comp, color, size = 256) {
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color: "#" + color, size: String(size) }));
  const buf = await sharp(Buffer.from(svg)).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5
  pres.title = "SaparTravel — қорытынды қорғау";
  pres.subject = "IT-жобаларды басқару";
  pres.author = "SaparTravel командасы";
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  const C = pres.SchemeColor;
  const W = 13.333, H = 7.5, M = 0.6;

  // ---------- layouts ----------
  pres.defineSlideMaster({
    title: "CONTENT",
    background: { color: "FFFFFF" },
    margin: [0.5, 0.6, 0.6, 0.6],
    objects: [
      { placeholder: { options: { name: "eyebrow", type: "body", x: M, y: 0.38, w: 9, h: 0.3, fontSize: 11, bold: true, color: C.accent1, charSpacing: 2, margin: 0 }, text: "" } },
      { placeholder: { options: { name: "title", type: "title", x: M, y: 0.68, w: W - 2 * M, h: 0.85, fontFace: THEME.headFontFace, fontSize: 30, bold: true, color: C.text2, valign: "top", align: "left", margin: 0 }, text: "" } },
      { text: { text: "SaparTravel · IT-жобаларды басқару · 2026", options: { x: M, y: H - 0.42, w: 6, h: 0.25, fontSize: 9, color: C.accent5, margin: 0 } } },
    ],
    slideNumber: { x: W - M - 0.6, y: H - 0.42, w: 0.6, h: 0.25, fontSize: 9, color: MUTED, align: "right" },
  });
  pres.defineSlideMaster({
    title: "DARK",
    background: { color: NAVY },
    objects: [
      { placeholder: { options: { name: "eyebrow", type: "body", x: M, y: 0.6, w: 7, h: 0.3, fontSize: 12, bold: true, color: C.accent2, charSpacing: 2, margin: 0 }, text: "" } },
      { placeholder: { options: { name: "title", type: "title", x: M, y: 1.0, w: 7, h: 1.4, fontFace: THEME.headFontFace, fontSize: 54, bold: true, color: C.background1, valign: "top", align: "left", margin: 0 }, text: "" } },
    ],
  });

  const content = (section, eyebrow, title) => {
    const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
    s.addText(eyebrow, { placeholder: "eyebrow" });
    s.addText(title, { placeholder: "title" });
    return s;
  };
  // A screenshot sits in a white frame with a soft shadow — the deck's single visual motif.
  const shot = (s, file, x, y, w, name) => {
    const h = w / 1.6;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x - 0.06, y: y - 0.06, w: w + 0.12, h: h + 0.12, rectRadius: 0.08, fill: { color: C.background1 }, line: { color: "D5DEE8", width: 0.75 }, shadow: { type: "outer", color: "0B1F33", opacity: 0.18, blur: 12, offset: 3, angle: 90 }, objectName: name + " frame" });
    s.addImage({ path: file, x, y, w, h, objectName: name, altText: name });
    return h;
  };
  const badge = (s, n, x, y, d = 0.5, fill = C.accent2, color = C.text2) => {
    s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fill }, line: { type: "none" }, objectName: `step ${n}` });
    s.addText(String(n), { x, y, w: d, h: d, align: "center", valign: "middle", fontSize: 16, bold: true, color, margin: 0, isTextBox: true });
  };
  const iconDot = async (s, Comp, x, y, d, fill, name) => {
    s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fill }, line: { type: "none" }, objectName: name + " circle" });
    s.addImage({ data: await icon(Comp, "FFFFFF"), x: x + d * 0.25, y: y + d * 0.25, w: d * 0.5, h: d * 0.5, objectName: name + " icon", altText: name });
  };
  const chartText = { catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt", dataLabelFontFace: "+mn-lt", titleFontFace: "+mn-lt", legendFontFace: "+mn-lt",
    catAxisLabelFontSize: 11, valAxisLabelFontSize: 10, dataLabelFontSize: 11, catAxisLabelColor: "4A5A6B", valAxisLabelColor: "6B7C8F", dataLabelColor: "13263B",
    valGridLine: { color: "E3E9F0", size: 0.75 }, catGridLine: { style: "none" }, catAxisLineShow: false, valAxisLineShow: false };

  // ---------- 1. Title ----------
  pres.addSection({ title: "Кіріспе" });
  {
    const s = pres.addSlide({ masterName: "DARK", sectionTitle: "Кіріспе" });
    s.addImage({ path: PHOTO("1464822759023-fed622ff2c3b"), x: 7.4, y: 0, w: W - 7.4, h: H, sizing: { type: "cover", w: W - 7.4, h: H }, objectName: "Kolsai lakes photo", altText: "Алматы облысындағы тау көлі" });
    s.addText("IT-ЖОБАЛАРДЫ БАСҚАРУ · ҚОРЫТЫНДЫ ҚОРҒАУ", { placeholder: "eyebrow" });
    s.addText("SaparTravel", { placeholder: "title" });
    s.addText("Турларды іздеу, брондау және сынақ төлемі — бір жүйеде", { x: M, y: 2.35, w: 6.4, h: 1.0, fontSize: 22, color: "D7E3F0", margin: 0, isTextBox: true, valign: "top" });
    s.addText([
      { text: "Команда", options: { bold: true, color: GOLD, breakLine: true } },
      { text: "Абинсериков Нұрасыл · Айдар Елнара", options: { breakLine: true } },
      { text: "Баекеева Бибінұр · Бердебек Әмір" },
    ], { x: M, y: 4.55, w: 6.4, h: 1.1, fontSize: 15, color: "FFFFFF", margin: 0, isTextBox: true, valign: "top", paraSpaceAfter: 2 });
    s.addText("sapartravel.onrender.com   ·   2026 ж. желтоқсан", { x: M, y: 6.55, w: 6.4, h: 0.35, fontSize: 12, color: ICE, margin: 0, isTextBox: true });
    s.addNotes("Сәлемдесу. SaparTravel — шағын туроператорға арналған турларды іздеу, брондау және сынақ төлемі жүйесі. Сайт жария түрде Render + Neon-да жұмыс істейді. Фотосурет — сайттың өз каталогындағы Unsplash суреті (frontend/public/photos/sources.json).");
  }

  // ---------- 2. Problem ----------
  pres.addSection({ title: "Мәселе және шешім" });
  {
    const s = content("Мәселе және шешім", "МӘСЕЛЕ", "Шағын туроператор өтінімдерді әлі де қолмен өңдейді");
    const pains = [
      [fi.FiGrid, "Бос орындар кестеде", "Бір орынды екі клиентке сатып қою қаупі"],
      [fi.FiCreditCard, "Төлем мен құжат бөлек", "Чек, билет, растау әр арнамен жіберіледі"],
      [fi.FiPhoneCall, "Мәртебе телефонмен", "Клиент өтінімі қай кезеңде екенін білмейді"],
    ];
    for (let i = 0; i < pains.length; i++) {
      const y = 1.95 + i * 1.45;
      await iconDot(s, pains[i][0], M, y, 0.8, RUST, pains[i][1]);
      s.addText(pains[i][1], { x: M + 1.05, y: y - 0.02, w: 5.6, h: 0.45, fontSize: 20, bold: true, color: INK, margin: 0, isTextBox: true });
      s.addText(pains[i][2], { x: M + 1.05, y: y + 0.42, w: 5.6, h: 0.4, fontSize: 15, color: MUTED, margin: 0, isTextBox: true });
    }
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 7.75, y: 1.85, w: 4.98, h: 4.6, rectRadius: 0.15, fill: { color: MIST }, line: { type: "none" }, objectName: "stat card" });
    s.addText("БІР ӨТІНІМДІ ӨҢДЕУ", { x: 8.15, y: 2.15, w: 4.3, h: 0.3, fontSize: 11, bold: true, color: SKY, charSpacing: 2, margin: 0, isTextBox: true });
    s.addText([{ text: "30", options: { color: RUST } }, { text: " → ", options: { color: MUTED } }, { text: "8", options: { color: TEAL } }, { text: " мин", options: { fontSize: 30, color: INK } }],
      { x: 8.15, y: 2.5, w: 4.3, h: 1.2, fontFace: THEME.headFontFace, fontSize: 64, bold: true, margin: 0, isTextBox: true });
    s.addText("≈ 22 сағ/апта босайды", { x: 8.15, y: 3.75, w: 4.3, h: 0.5, fontSize: 22, bold: true, color: INK, margin: 0, isTextBox: true });
    s.addText("3-ЗЖ модельдік есебі: 60 синтетикалық өтінім, бес жұмыс күні. Нақты туроператорда өлшенбеген — мақсатты көрсеткіш ретінде жарғыда бекітілген.",
      { x: 8.15, y: 4.4, w: 4.3, h: 1.7, fontSize: 13, color: MUTED, margin: 0, isTextBox: true, valign: "top" });
    s.addNotes("Дерек көзі: docs/labs/lab-03/practice/README.md — 60 синтетикалық өтінім, орта уақыт 30 → 8 мин, 60 × 22 / 60 = 22 сағ/апта. Бұл модельдік есеп, нақты өлшеу емес; комиссияға осылай айтамыз.");
  }

  // ---------- 3. Solution / value ----------
  {
    const s = content("Мәселе және шешім", "ИДЕЯ ЖӘНЕ ҚҰНДЫЛЫҚ", "Өтінімнен құжатқа дейінгі жол бір жүйеде");
    shot(s, SHOT("01-bas-bet-1.png"), M, 1.9, 6.9, "Home page in Kazakh");
    const values = [
      [fi.FiDollarSign, "Баға серверде есептеледі", "Клиент сомасы емес, бекітілген тариф: KZT, қызметтер, промокод"],
      [fi.FiLock, "Орындар қорғалған", "Қатар брондауда PostgreSQL құлпы артық сатуға жол бермейді"],
      [fi.FiGlobe, "Үш тіл", "Қазақ, орыс, ағылшын; негізгісі — қазақ тілі"],
      [fi.FiMessageCircle, "ЖИ-кеңесші", "Сұранысты сүзгіге айналдырады, бағаны өзгертпейді"],
    ];
    for (let i = 0; i < values.length; i++) {
      const y = 1.9 + i * 1.08;
      await iconDot(s, values[i][0], 7.95, y, 0.62, SKY, values[i][1]);
      s.addText(values[i][1], { x: 8.75, y: y - 0.04, w: 4.0, h: 0.38, fontSize: 17, bold: true, color: INK, margin: 0, isTextBox: true });
      s.addText(values[i][2], { x: 8.75, y: y + 0.33, w: 4.0, h: 0.62, fontSize: 13, color: MUTED, margin: 0, isTextBox: true, valign: "top" });
    }
    s.addNotes("Скриншот: жергілікті Docker-ортадағы басты бет, қазақ тілі, 1440×900 (screenshots/pages/desktop/01-bas-bet-1.png).");
  }

  // ---------- 4. Audience ----------
  {
    const s = content("Мәселе және шешім", "МАҚСАТТЫ АУДИТОРИЯ", "Үш рөл — үш түрлі міндет");
    const roles = [
      ["16-brondaularym.png", "Саяхатшы", "Тур табады, салыстырады, брондап, сынақ төлем жасайды; PDF-билет пен күнтізбе файлын алады"],
      ["27-zhetkizushi-kabineti.png", "Туроператор", "Өз турларын, шығу күндерін, брондауларын және пікірлерін басқарады"],
      ["23-admin-analitika.png", "Әкімші", "Аналитика, төлемдер, қайтарымдар, модерация, пайдаланушылар және әрекеттер журналы"],
    ];
    const cw = 3.85, gap = 0.3;
    roles.forEach(([file, name, text], i) => {
      const x = M + i * (cw + gap);
      shot(s, SHOT(file), x, 1.95, cw, name + " screen");
      s.addText(name, { x, y: 4.6, w: cw, h: 0.45, fontSize: 20, bold: true, color: NAVY, margin: 0, isTextBox: true });
      s.addText(text, { x, y: 5.08, w: cw, h: 1.3, fontSize: 14, color: MUTED, margin: 0, isTextBox: true, valign: "top" });
    });
    s.addNotes("Рөлдер жүйеде нақты бар: traveler / vendor / admin. Скриншоттар — демо-аккаунттармен түсірілген қазақша беттер.");
  }

  // ---------- 5. Features ----------
  pres.addSection({ title: "Өнім" });
  {
    const s = content("Өнім", "НЕГІЗГІ МҮМКІНДІКТЕР", "MVP сценарийі толық жұмыс істейді");
    const feats = [
      [fi.FiSearch, "Каталог және сүзгілер", "24 бағыт; күн, бюджет, сапар түрі, құрлық бойынша іздеу"],
      [fi.FiColumns, "Турларды салыстыру", "3 турға дейін баға, ұзақтық және күндер қатар"],
      [fi.FiShoppingBag, "Брондау және сынақ төлемі", "Орын 15 минут сақталады; 3DS сценарийі; нақты ақша жоқ"],
      [fi.FiFileText, "PDF-билет және ICS", "Төлемнен кейін құжат пен күнтізбе файлы қазақ тілінде"],
      [fi.FiStar, "Пікірлер және модерация", "Тек сапарға қатысқан саяхатшы пікір қалдырады"],
      [fi.FiLifeBuoy, "Қолдау қызметі", "Өтінім, басымдық, бірінші жауап уақыты, хат алмасу"],
    ];
    const cw = 3.85, ch = 2.05;
    for (let i = 0; i < feats.length; i++) {
      const x = M + (i % 3) * (cw + 0.3), y = 1.95 + Math.floor(i / 3) * (ch + 0.3);
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: cw, h: ch, rectRadius: 0.12, fill: { color: MIST }, line: { type: "none" }, objectName: feats[i][1] + " card" });
      await iconDot(s, feats[i][0], x + 0.3, y + 0.3, 0.6, i % 2 ? TEAL : SKY, feats[i][1]);
      s.addText(feats[i][1], { x: x + 1.05, y: y + 0.32, w: cw - 1.25, h: 0.6, fontSize: 17, bold: true, color: INK, margin: 0, isTextBox: true, valign: "middle" });
      s.addText(feats[i][2], { x: x + 0.3, y: y + 1.05, w: cw - 0.6, h: 0.85, fontSize: 14, color: MUTED, margin: 0, isTextBox: true, valign: "top" });
    }
    s.addNotes("24 бағыт — каталогтағы жарияланған турлар саны (13.12.2026, жергілікті орта). Орынды сақтау уақыты — 15 минут (тур бетіндегі ескерту).");
  }

  // ---------- 6. Journey ----------
  {
    const s = content("Өнім", "ПАЙДАЛАНУШЫ ЖОЛЫ", "Іздеуден билетке дейін — бес қадам");
    const steps = [
      ["03-turler-katalogy-1.png", "Іздеу", "Каталог пен сүзгілер"],
      ["04-tur-sipattamasy-1.png", "Таңдау", "Бағдарлама, күн, баға"],
      ["14-tolem-resimdeu-1.png", "Рәсімдеу", "Қатысушылар, қызметтер"],
      ["16-brondaularym.png", "Төлем", "Сынақ карта, брондау"],
      ["17-bron-tolyk-1.png", "Құжаттар", "PDF-билет, ICS, бас тарту"],
    ];
    const cw = 2.25, gap = 0.2;
    steps.forEach(([file, name, text], i) => {
      const x = M + i * (cw + gap);
      badge(s, i + 1, x, 2.0);
      s.addText(name, { x: x + 0.62, y: 2.0, w: cw - 0.62, h: 0.5, fontSize: 18, bold: true, color: NAVY, margin: 0, isTextBox: true, valign: "middle" });
      shot(s, SHOT(file), x, 2.8, cw, name + " screen");
      s.addText(text, { x, y: 4.4, w: cw, h: 0.7, fontSize: 14, color: MUTED, margin: 0, isTextBox: true, valign: "top" });
    });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y: 5.35, w: W - 2 * M, h: 1.0, rectRadius: 0.12, fill: { color: MIST }, line: { type: "none" }, objectName: "journey note" });
    s.addText([{ text: "Тексерілді: ", options: { bold: true, color: TEAL } }, { text: "жол браузерлік автотесттермен (ru/kk/en, 360–1440 px) өтеді; бас тарту кезінде орын босайды, қайтарым тіркеледі." }],
      { x: M + 0.3, y: 5.35, w: W - 2 * M - 0.6, h: 1.0, fontSize: 15, color: INK, margin: 0, isTextBox: true, valign: "middle" });
    s.addNotes("Тірі демонстрация: sapartravel.onrender.com. Желі істемесе — жергілікті docker compose (localhost:5173). Дерек: browser_localization, browser_engagement тесттері 13.12.2026 PASS.");
  }

  // ---------- 7. Architecture ----------
  {
    const s = content("Өнім", "АРХИТЕКТУРА", "Модульдік монолит: қарапайым, тексерілетін, арзан");
    const box = (x, y, w, h, title, sub, fill, color = "FFFFFF", subColor = "D7E3F0", name = title) => {
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.1, fill: { color: fill }, line: { type: "none" }, objectName: name });
      s.addText([{ text: title, options: { bold: true, fontSize: 16, color, breakLine: true } }, { text: sub, options: { fontSize: 12, color: subColor } }],
        { x: x + 0.15, y, w: w - 0.3, h, margin: 0, isTextBox: true, valign: "middle", align: "center" });
    };
    const arrow = (x1, y1, x2, y2, name) => s.addShape(pres.shapes.LINE, { x: x1, y: y1, w: x2 - x1, h: y2 - y1, line: { color: "9AAABB", width: 1.75, endArrowType: "triangle" }, objectName: name });
    const y0 = 2.2, bh = 1.15, bw = (W - 2 * M - 3 * 0.45) / 4;
    box(M, y0, bw, bh, "Браузер", "React 19 · Vite · Three.js", SKY);
    arrow(M + bw, y0 + bh / 2, M + bw + 0.45, y0 + bh / 2, "arrow browser-nginx");
    box(M + bw + 0.45, y0, bw, bh, "Nginx", "статика + /api прокси", "2C4A6B");
    arrow(M + 2 * bw + 0.45, y0 + bh / 2, M + 2 * bw + 0.9, y0 + bh / 2, "arrow nginx-api");
    box(M + 2 * bw + 0.9, y0, bw, bh, "FastAPI", "баға, брондау, рөлдер", NAVY);
    arrow(M + 3 * bw + 0.9, y0 + bh / 2, M + 3 * bw + 1.35, y0 + bh / 2, "arrow api-db");
    box(M + 3 * bw + 1.35, y0, bw, bh, "PostgreSQL 17", "транзакция, орын құлпы", TEAL);
    const apiX = M + 2 * bw + 0.9, dbX = M + 3 * bw + 1.35;
    box(apiX, y0 + 1.75, bw, 1.0, "Gemini API", "тек сүзгілерді түсіну", "FFFFFF", NAVY, MUTED, "Gemini box");
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: apiX, y: y0 + 1.75, w: bw, h: 1.0, rectRadius: 0.1, fill: { type: "none" }, line: { color: GOLD, width: 1.5, dashType: "dash" }, objectName: "Gemini outline" });
    arrow(apiX + bw / 2, y0 + bh, apiX + bw / 2, y0 + 1.75, "arrow api-gemini");
    box(dbX, y0 + 1.75, bw, 1.0, "Worker", "мерзімі өткен резервтерді босатады", "5E7A96");
    s.addShape(pres.shapes.LINE, { x: dbX + bw / 2, y: y0 + bh, w: 0, h: 1.75 - bh, line: { color: "9AAABB", width: 1.75, beginArrowType: "triangle" }, objectName: "arrow worker-db" });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y: 5.35, w: W - 2 * M, h: 1.05, rectRadius: 0.12, fill: { color: MIST }, line: { type: "none" }, objectName: "delivery band" });
    s.addText([
      { text: "Жеткізу: ", options: { bold: true, color: NAVY } },
      { text: "GitHub Actions (6 тексеру) → бір Docker бейнесі → Render + Neon. " },
      { text: "Қағида: ", options: { bold: true, color: RUST } },
      { text: "ЖИ ақшаға, орындарға және қайтарымға қол тигізбейді — барлығын сервер есептейді." },
    ], { x: M + 0.3, y: 5.35, w: W - 2 * M - 0.6, h: 1.05, fontSize: 15, color: INK, margin: 0, isTextBox: true, valign: "middle" });
    s.addText("Браузер мен Nginx бір доменде; Gemini кілті тек серверде, клиент бандлына түспейді.", { x: M, y: 3.95, w: 5.2, h: 0.9, fontSize: 14, color: MUTED, margin: 0, isTextBox: true, valign: "top" });
    s.addNotes("Құрамы docker-compose.yml бойынша: db, api, worker, web (Nginx). CI-да 6 міндетті тексеру (security, course, containers, backend, frontend, browser) — branch protection JSON бойынша.");
  }

  // ---------- 8. AI ----------
  {
    const s = content("Өнім", "ЖИ-КЕҢЕСШІ (12–13-ЗЖ)", "Gemini сұранысты түсінеді, шешімді каталог береді");
    shot(s, SHOT("06-zhi-tandauy.png"), M, 1.95, 6.3, "AI assistant page");
    const ai = csv("ai_eval.csv");
    s.addChart(pres.charts.BAR, [{ name: "Exact match", labels: ai.map((r) => r.variant.replace(" (baseline)", "")), values: ai.map((r) => Number(Number(r.exact_record_match).toFixed(3))) }], {
      x: 7.25, y: 1.85, w: 5.5, h: 2.9, barDir: "bar", chartColors: [SKY], showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0.000",
      valAxisMinVal: 0, valAxisMaxVal: 1.15, valAxisHidden: true, showLegend: false, showTitle: true, title: "Сүзгілердің дәл сәйкестігі, 34 сұраныс", titleFontSize: 13, titleColor: INK, barGapWidthPct: 60, ...chartText,
    });
    const pm = csv("pm_assistant_errors.csv");
    s.addText([
      { text: "PM-көмекші: ", options: { bold: true, color: NAVY } },
      { text: `мағынаны бұрмалаған тұжырым v1-де ${pm[0].meaning_changing_errors}/${pm[0].claims}, v6-да ${pm[2].meaning_changing_errors}/${pm[2].claims}.`, options: { breakLine: true } },
      { text: "Шектеу: ", options: { bold: true, color: RUST } },
      { text: "eval синтетикалық (диагностикалық dry run); нақты сұраныстардағы сапа әлі өлшенбеген." },
    ], { x: 7.25, y: 4.95, w: 5.5, h: 1.45, fontSize: 14, color: INK, margin: 0, isTextBox: true, valign: "top", paraSpaceAfter: 6 });
    s.addNotes("Дерек: report/data/ai_eval.csv және docs/labs/lab-12/README.md (34 синтетикалық сұраныс, gemini-3.5-flash-lite, temperature 0, seed 42). PM-көмекші: report/data/pm_assistant_errors.csv (13-ЗЖ). Скриншот: жергілікті орта, Gemini кілтісіз — жауап бөлігі жария сайтта көрсетіледі.");
  }

  // ---------- 9. Team & PM ----------
  pres.addSection({ title: "Басқару" });
  {
    const s = content("Басқару", "КОМАНДА ЖӘНЕ ЖОБАНЫ БАСҚАРУ", "Гибридті модель: кезеңдер бекітілген, көлем икемді");
    const team = [
      ["Абинсериков Нұрасыл", "Product Owner · Fullstack/Backend", "Н"],
      ["Айдар Елнара", "Бизнес-талдаушы · Scrum Master", "Е"],
      ["Баекеева Бибінұр", "Product Manager · DB · Frontend", "Б"],
      ["Бердебек Әмір", "IT PM · QA · Delivery Manager", "Ә"],
    ];
    team.forEach(([name, role, init], i) => {
      const x = M + (i % 2) * 3.55, y = 1.95 + Math.floor(i / 2) * 1.55;
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.35, h: 1.35, rectRadius: 0.12, fill: { color: MIST }, line: { type: "none" }, objectName: name + " card" });
      badge(s, init, x + 0.25, y + 0.3, 0.7, i % 2 ? TEAL : SKY, "FFFFFF");
      s.addText([{ text: name, options: { bold: true, fontSize: 14, color: INK, breakLine: true } }, { text: role, options: { fontSize: 12, color: MUTED } }],
        { x: x + 1.15, y: y + 0.15, w: 2.1, h: 1.05, margin: 0, isTextBox: true, valign: "middle" });
    });
    const facts = [["96", "коммит main-де"], ["83", "issue трекерде"], ["4", "pull request"], ["20", "тәуекел RAID-та"]];
    facts.forEach(([n, l], i) => {
      const x = 8.15 + (i % 2) * 2.4, y = 1.95 + Math.floor(i / 2) * 1.55;
      s.addText(n, { x, y, w: 2.2, h: 0.85, fontFace: THEME.headFontFace, fontSize: 44, bold: true, color: NAVY, margin: 0, isTextBox: true });
      s.addText(l, { x, y: y + 0.85, w: 2.2, h: 0.4, fontSize: 14, color: MUTED, margin: 0, isTextBox: true });
    });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y: 5.2, w: W - 2 * M, h: 1.2, rectRadius: 0.12, fill: { color: MIST }, line: { type: "none" }, objectName: "pm note" });
    s.addText([
      { text: "ADR-001: ", options: { bold: true, color: NAVY } },
      { text: "мерзім мен кезеңдер бекітілген (АБ1, АБ2, қорғау), көлем бэклог арқылы басқарылады; тармақтар ≤ 3 күн, әр өзгеріс CI арқылы өтеді. " },
      { text: "Коммиттердің 84-і бір қатысушыда — білім бір адамда шоғырланған тәуекелі.", options: { color: RUST } },
    ], { x: M + 0.3, y: 5.2, w: W - 2 * M - 0.6, h: 1.2, fontSize: 14, color: INK, margin: 0, isTextBox: true, valign: "middle" });
    s.addNotes("Дерек: GitHub API, origin/main, 13.12.2026: 96 коммит (Akira-vs96 84, Amir 7, Bibinurb 2, Copilot 2, aidarrnara 1), 4 PR; issue саны — 04.12.2026 снимогы (78 ашық + 5 жабық). RAID: 20 тәуекел, EMV 62 сағ. Рөлдер — 1-ЗЖ жоба карточкасы.");
  }

  // ---------- 10. Schedule & risk ----------
  {
    const s = content("Басқару", "МЕРЗІМ ЖӘНЕ ТӘУЕКЕЛ (6–7-ЗЖ)", "Мерзім — бір күн емес, ықтималдық диапазоны");
    const mc = csv("monte_carlo_distribution.csv").filter((r) => Number(r.weeks) <= 20);
    s.addChart(pres.charts.BAR, [{ name: "Прогондар", labels: mc.map((r) => r.weeks), values: mc.map((r) => Number(r.runs)) }], {
      x: M, y: 1.85, w: 7.6, h: 4.5, barDir: "col", chartColors: [ICE], showValue: false, showLegend: false, barGapWidthPct: 25,
      showTitle: true, title: "Монте-Карло: 10 000 прогон, аяқталу аптасы", titleFontSize: 13, titleColor: INK,
      showCatAxisTitle: true, catAxisTitle: "апта", catAxisTitleFontSize: 11, catAxisTitleColor: "6B7C8F", ...chartText,
    });
    const tiles = [["9 апта", "P50 — тең ықтималдық", SKY], ["13 апта", "P85 — тапсырыс берушіге уәде", NAVY], ["62 сағ", "EMV тәуекел резерві (20 тәуекел)", RUST]];
    tiles.forEach(([n, l, c], i) => {
      const y = 1.95 + i * 1.5;
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 8.65, y, w: 4.08, h: 1.3, rectRadius: 0.12, fill: { color: MIST }, line: { type: "none" }, objectName: l + " tile" });
      s.addText(n, { x: 8.95, y: y + 0.1, w: 3.6, h: 0.7, fontFace: THEME.headFontFace, fontSize: 32, bold: true, color: c, margin: 0, isTextBox: true });
      s.addText(l, { x: 8.95, y: y + 0.8, w: 3.6, h: 0.4, fontSize: 14, color: MUTED, margin: 0, isTextBox: true });
    });
    s.addNotes("Дерек: report/data/monte_carlo_distribution.csv, figures_summary.json (P50 9, P85 13, P95 16 апта), RAID EMV 62,0 сағ. Нөлдік апталар (сессия, ауру) алынып тасталмаған, rng(42).");
  }

  // ---------- 11. Finance ----------
  {
    const s = content("Басқару", "ҚАРЖЫ (3, 8-ЗЖ)", "3 жылда өтеледі — бірақ тек базалық сценарийде");
    const tco = csv("tco_benefit_kzt.csv");
    const mln = (v) => Math.round(Number(v) / 1e5) / 10;
    s.addChart(pres.charts.BAR, [
      { name: "Шығын (TCO)", labels: tco.map((r) => `${r.year}-жыл`), values: tco.map((r) => mln(r.tco)) },
      { name: "Пайда", labels: tco.map((r) => `${r.year}-жыл`), values: tco.map((r) => mln(r.benefit)) },
    ], {
      x: M, y: 1.85, w: 6.9, h: 4.5, barDir: "col", chartColors: [RUST, TEAL], showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0.0",
      showLegend: true, legendPos: "b", legendFontSize: 12, legendColor: "4A5A6B", showTitle: true, title: "Жылдар бойынша, млн ₸", titleFontSize: 13, titleColor: INK,
      valAxisHidden: true, barGapWidthPct: 50, ...chartText,
    });
    const sens = csv("sensitivity_kzt.csv");
    s.addChart(pres.charts.BAR, [{ name: "ROI, %", labels: sens.map((r) => r.scenario_kk), values: sens.map((r) => Number(r.roi_percent)) }], {
      x: 7.75, y: 1.85, w: 4.98, h: 3.2, barDir: "bar", chartColors: [TEAL, GOLD, RUST, RUST], showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0.0",
      catAxisLabelPos: "low", showLegend: false, showTitle: true, title: "3 жылдық ROI, % (сезімталдық)", titleFontSize: 13, titleColor: INK, valAxisHidden: true, valAxisMinVal: -60, valAxisMaxVal: 80, barGapWidthPct: 45, ...chartText,
    });
    s.addText([
      { text: "Хостинг: ", options: { bold: true, color: NAVY } },
      { text: "оқу стенді тегін тарифтерде (Render + Neon + Gemini Free). Коммерциялық іске қосуда ҚР дербес деректерін оқшаулау талабы шешуші." },
    ], { x: 7.75, y: 5.2, w: 4.98, h: 1.2, fontSize: 13, color: INK, margin: 0, isTextBox: true, valign: "top" });
    s.addNotes("Дерек: report/data/tco_benefit_kzt.csv, sensitivity_kzt.csv (3, 8-ЗЖ қаржы модельдері). Базалық ROI 53,8%; «Шығын +30%» 18,3%; «Пайда 50%» −23,1%; екеуі бірге −40,9%. Пайда — модельдік бағалау, нақты кіріс емес.");
  }

  // ---------- 12. Quality & security ----------
  pres.addSection({ title: "Сапа және нәтиже" });
  {
    const s = content("Сапа және нәтиже", "ТЕСТІЛЕУ ЖӘНЕ ҚАУІПСІЗДІК (10–11-ЗЖ)", "main тармағын алты міндетті тексеру қорғайды");
    s.addChart(pres.charts.BAR, [{ name: "Өткен тест", labels: ["Backend pytest", "Курс және сервис unittest", "Браузерлік экран/тіл/ен"], values: [114, 146, 45] }], {
      x: M, y: 1.85, w: 6.4, h: 3.0, barDir: "bar", chartColors: [TEAL], showValue: true, dataLabelPosition: "outEnd", valAxisHidden: true, valAxisMaxVal: 175,
      showLegend: false, showTitle: true, title: "13.12.2026 жергілікті іске қосу, өткен тесттер", titleFontSize: 13, titleColor: INK, barGapWidthPct: 55, ...chartText,
    });
    s.addText([
      { text: "Браузерлік сценарийлер: 7 / 8 өтті. ", options: { bold: true, color: INK } },
      { text: "Smoke-тест тек промокод қадамында құлады: жергілікті базадағы SAPAR10 мерзімі 29.11-де өткен. Қалған қадамдары (төлем, PDF, ICS, бас тарту) өтті." },
    ], { x: M, y: 5.05, w: 6.4, h: 1.35, fontSize: 13, color: MUTED, margin: 0, isTextBox: true, valign: "top" });
    const rows = [
      ["CI іске қосулары", "97 (70 сәтті)"],
      ["Deploy, 27.11–04.12", "15 / апта"],
      ["Lead time медианасы", "6,4 мин"],
      ["Trivy + Gitleaks (CI)", "өтті, 04.12"],
      ["npm audit", "0 осалдық"],
    ];
    s.addTable([
      [{ text: "Көрсеткіш", options: { bold: true, color: "FFFFFF", fill: { color: NAVY } } }, { text: "Мәні", options: { bold: true, color: "FFFFFF", fill: { color: NAVY } } }],
      ...rows.map((r, i) => r.map((t) => ({ text: t, options: { fill: { color: i % 2 ? "FFFFFF" : MIST } } }))),
    ], { x: 7.45, y: 1.95, w: 5.28, colW: [3.0, 2.28], fontSize: 14, color: INK, rowH: 0.52, border: { type: "none" }, margin: [0, 0.12, 0, 0.12], valign: "middle", objectName: "quality table" });
    s.addText("Ескерту: Trivy мен Gitleaks жергілікті ортада қайта іске қосылмады; соңғы нәтиже — CI security job.", { x: 7.45, y: 5.35, w: 5.28, h: 0.9, fontSize: 12, color: MUTED, margin: 0, isTextBox: true, valign: "top" });
    s.addNotes("Дерек: documentation/evidence/tests-2026-12-13/SUMMARY.md; GitHub API (CI 97 run: 70 success, 26 failure, 1 cancelled); report/data/dora_public_2026_12_04.csv. Smoke-тест құлауының себебі жергілікті деректе, кодта емес; CI-да таза seed қолданылады.");
  }

  // ---------- 13. Results (honest) ----------
  {
    const s = content("Сапа және нәтиже", "НӘТИЖЕЛЕР", "Не дайын және қорғауға дейін команда не істейді");
    const done = ["Жария сайт жұмыс істейді: sapartravel.onrender.com", "Қазақ тілі тексеріліп түзетілді: терминдер, күн, ақша", "Брондау, сынақ төлем, қайтарым, PDF-билет", "CI/CD, автотесттер, қауіпсіздік сканерлері", "Есеп пен 15 ЗЖ артефактілерінің тізілімі"];
    const todo = ["INT-01, INT-02 сұхбаттарын нақты респондентпен өткізу", "Тәуелсіз UAT: UAT-01…UAT-10, қол қойылған хаттама", "Ретроспектива: «Жақсы болды / Жақсарту / Әрекеттер»", "GitHub Project тақтасы мен branch protection скриншоттары", "Түзетулерді main-ге жіберіп, Weekly status-ты қайта іске қосу"];
    const col = async (x, title, items, Comp, color) => {
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.95, w: 5.9, h: 4.45, rectRadius: 0.14, fill: { color: MIST }, line: { type: "none" }, objectName: title + " column" });
      s.addText(title, { x: x + 0.35, y: 2.15, w: 5.2, h: 0.5, fontSize: 19, bold: true, color, margin: 0, isTextBox: true });
      for (let i = 0; i < items.length; i++) {
        const y = 2.85 + i * 0.7;
        s.addImage({ data: await icon(Comp, color), x: x + 0.35, y: y + 0.05, w: 0.3, h: 0.3, objectName: title + " mark " + (i + 1), altText: "" });
        s.addText(items[i], { x: x + 0.8, y, w: 4.85, h: 0.6, fontSize: 14, color: INK, margin: 0, isTextBox: true, valign: "top" });
      }
    };
    await col(M, "Дайын және тексерілген", done, fi.FiCheckCircle, TEAL);
    await col(M + 6.23, "Команданың қатысуы керек", todo, fi.FiUsers, "B7791F");
    s.addNotes("Адамдардың қатысуын қажет ететін жұмыстар әдейі «дайын» деп белгіленбеген: сұхбат, UAT қолы, ретро — нақты адамдармен өтуі тиіс. Материалдар: team_action_required/.");
  }

  // ---------- 14. Closing ----------
  {
    const s = pres.addSlide({ masterName: "DARK", sectionTitle: "Сапа және нәтиже" });
    s.addImage({ path: PHOTO("1519681393784-d120267933ba"), x: 7.4, y: 0, w: W - 7.4, h: H, sizing: { type: "cover", w: W - 7.4, h: H }, objectName: "Closing mountain photo", altText: "Таулы аспан астындағы шыңдар" });
    s.addText("ҚОРЫТЫНДЫ", { placeholder: "eyebrow" });
    s.addText("Рахмет!", { placeholder: "title" });
    s.addText("Үш сабақ, процесті өзгерткен:", { x: M, y: 2.3, w: 6.4, h: 0.45, fontSize: 18, bold: true, color: GOLD, margin: 0, isTextBox: true });
    const lessons = [
      "ЖИ CI мен deploy-ды шатастырды → әр тұжырым дерек кілтіне байланады",
      "Редизайннан кейін E2E құлады → 45 экран әр CI-да тексеріледі",
      "Alembic тізбегі үзілді → коммит алдында alembic heads",
    ];
    lessons.forEach((t, i) => {
      badge(s, i + 1, M, 2.95 + i * 0.95, 0.5, GOLD, NAVY);
      s.addText(t, { x: M + 0.75, y: 2.9 + i * 0.95, w: 5.9, h: 0.65, fontSize: 15, color: "FFFFFF", margin: 0, isTextBox: true, valign: "middle" });
    });
    s.addText("Сұрақтарыңызға дайынбыз  ·  sapartravel.onrender.com  ·  github.com/Akira-vs96/SaparTravel", { x: M, y: 6.6, w: 6.6, h: 0.5, fontSize: 12, color: ICE, margin: 0, isTextBox: true });
    s.addNotes("Сабақтар — 15-ЗЖ сабақтар тізілімінен. Сұрақтарға көшеміз.");
  }

  await pres.writeFile({ fileName: OUT });
  const { applyTheme } = require(process.env.PPTX_SKILL + "/scripts/apply_theme.js");
  await applyTheme(OUT, THEME);
  console.log("written", OUT);
})().catch((e) => { console.error(e); process.exit(1); });
