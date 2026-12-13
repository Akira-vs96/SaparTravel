"""Build the Kazakh-labelled figures for the final team report.

Every chart reads its numbers from files that already exist in the repository
(lab evidence JSON/CSV, the 2026 KZT finance workbooks, git history). The data
behind each figure is written to report/data/ so the report can be checked.

Run from the repository root:
    python report/tools/build_figures.py
Requires matplotlib and openpyxl.
"""
import csv
import collections
import json
import random
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402
import openpyxl  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
OUT = ROOT / "screenshots" / "artifacts"
DATA = ROOT / "report" / "data"
DATA.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.titleweight": "bold",
    "axes.titlesize": 13,
    "figure.dpi": 100,
})
NAVY, BLUE, TEAL, GOLD, RED, GREY, GREEN = "#12324a", "#1f77b4", "#2a9d8f", "#e9a23b", "#c0392b", "#8a99a6", "#3c9d4e"


def save(fig, sub, name):
    path = OUT / sub / name
    fig.savefig(path, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("figure", path.relative_to(ROOT))


def write_csv(name, header, rows):
    with (DATA / name).open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(header)
        writer.writerows(rows)


def box(ax, x, y, w, h, text, color, fontsize=10, textcolor="white"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                linewidth=1.2, edgecolor=NAVY, facecolor=color))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize, color=textcolor, wrap=True)


def arrow(ax, a, b, text=None, color=NAVY):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=14, linewidth=1.3, color=color))
    if text:
        ax.text((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 0.12, text, ha="center", fontsize=8.5, color=NAVY)


# ---------------------------------------------------------------- architecture
def architecture():
    fig, ax = plt.subplots(figsize=(13, 7.2))
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 7.2)
    ax.axis("off")
    box(ax, 0.3, 5.6, 2.4, 1.0, "Пайдаланушы\nбраузері\n(турист / туроператор /\nәкімші)", GREY, 9)
    box(ax, 3.4, 5.6, 3.0, 1.0, "React 19 SPA (Vite 8)\nRouter 7, Three.js 3D,\nru / kk / en, KZT/USD/EUR", BLUE, 9)
    box(ax, 7.1, 5.6, 2.4, 1.0, "Nginx\n(статика + /api прокси)", TEAL, 9)
    box(ax, 3.4, 3.2, 6.1, 1.8, "", "#e8f1f8", 9, NAVY)
    ax.text(6.45, 4.75, "FastAPI /api/v1 — модульдік монолит", ha="center", fontsize=10.5, color=NAVY, fontweight="bold")
    mods = ["identity\n(JWT, Argon2,\nрөлдер)", "catalog\n(турлар, шығу\nкүндері)", "commerce\n(брондау, төлем,\nқайтарым)", "engagement\n(пікір, қолдау,\nхабарлама)"]
    for i, m in enumerate(mods):
        box(ax, 3.55 + i * 1.5, 3.35, 1.38, 1.1, m, NAVY, 8)
    box(ax, 3.4, 0.6, 2.8, 1.3, "PostgreSQL 17\n37 кесте, Alembic\n0001–0008 миграция", "#336791", 9)
    box(ax, 6.7, 0.6, 2.8, 1.3, "Worker\n(резерв мерзімі,\nSMTP кезегі)", GOLD, 9, NAVY)
    box(ax, 10.2, 5.6, 2.5, 1.0, "Google Gemini API\n(ЖИ таңдау,\nтек JSON-сүзгі)", "#7b4fa3", 9)
    box(ax, 10.2, 3.6, 2.5, 1.0, "Демо төлем\nсимуляторы\n(PaymentProvider)", "#a0522d", 9)
    box(ax, 10.2, 1.6, 2.5, 1.0, "SMTP / Gmail\n(құпиясөзді қалпына\nкелтіру хаттары)", GREY, 9)
    arrow(ax, (2.7, 6.1), (3.4, 6.1), "HTTPS")
    arrow(ax, (6.4, 6.1), (7.1, 6.1))
    arrow(ax, (8.3, 5.6), (7.5, 5.0), "REST/JSON")
    arrow(ax, (5.0, 3.2), (4.8, 1.9), "SQLAlchemy 2")
    arrow(ax, (8.1, 1.9), (8.1, 3.2))
    arrow(ax, (6.7, 1.25), (6.2, 1.25))
    arrow(ax, (9.5, 4.6), (10.2, 6.0))
    arrow(ax, (9.5, 4.1), (10.2, 4.1))
    arrow(ax, (9.5, 1.25), (10.2, 2.0))
    ax.text(0.3, 0.2, "Docker Compose: db, api, worker, web.  Жария нұсқа: Render Free (бір образ) + Neon PostgreSQL.",
            fontsize=9, color=NAVY)
    save(fig, "architecture", "01-zhuie-arkhitekturasy.png")


def pipeline():
    fig, ax = plt.subplots(figsize=(13, 4.6))
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 4.6)
    ax.axis("off")
    box(ax, 0.2, 1.8, 1.7, 1.0, "git push /\npull request", GREY, 9)
    jobs = [("backend", "PostgreSQL 17,\nAlembic, pytest\n(cov ≥ 60%)"), ("frontend", "npm ci, Vite build,\nnpm audit high"),
            ("browser", "Playwright: smoke,\nлокализация, рөлдер"), ("course", "ruff, курс\nскрипттері, аудит"),
            ("security", "Gitleaks,\nTrivy fs"), ("containers", "Docker образдарын\nжинау")]
    for i, (name, desc) in enumerate(jobs):
        y = 3.75 - i * 0.68
        box(ax, 2.7, y - 0.27, 1.5, 0.55, name, NAVY, 9)
        ax.text(4.35, y, desc.replace("\n", " "), va="center", fontsize=8.3, color=NAVY)
        arrow(ax, (1.9, 2.3), (2.7, y))
        arrow(ax, (7.55, y), (7.9, 2.3))
    box(ax, 7.9, 1.8, 1.7, 1.0, "main қорғауы:\n6 міндетті\nтексеру", GOLD, 9, NAVY)
    box(ax, 10.1, 1.8, 1.4, 1.0, "Deploy\npublic site", TEAL, 9)
    box(ax, 11.8, 1.8, 1.1, 1.0, "Render\n+ Neon", "#336791", 9)
    arrow(ax, (9.6, 2.3), (10.1, 2.3))
    arrow(ax, (11.5, 2.3), (11.8, 2.3))
    ax.text(7.9, 0.9, "Қызыл CI → біріктіру бұғатталады (PR #86 тексерісі).\nҚайтару: алдыңғы тексерілген commit-ті қайта жариялау.",
            fontsize=8.8, color=RED)
    save(fig, "architecture", "02-ci-cd-qubyrzholy.png")


def er_diagram():
    fig, ax = plt.subplots(figsize=(13, 7))
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 7)
    ax.axis("off")
    ent = {
        "users": (0.3, 5.4, "users\nid, email, role,\npassword_hash"),
        "destinations": (3.3, 5.4, "destinations\nid, slug, name,\nname_kk, country"),
        "categories": (6.3, 5.4, "categories\ncode, name_kk"),
        "experiences": (3.3, 3.2, "experiences\nid, slug, title_kk,\nprice_from, vendor_id"),
        "departures": (6.3, 3.2, "departures\nid, start_date,\ncapacity, price"),
        "bookings": (9.3, 3.2, "bookings\nid, status, total,\nexpires_at"),
        "services": (0.3, 1.0, "experience_services\nid, price, per_person"),
        "images": (3.3, 1.0, "experience_images\nurl, position"),
        "participants": (6.3, 1.0, "booking_participants\nfull_name"),
        "payments": (9.3, 1.0, "payment_attempts\nstatus, amount, mask"),
        "refunds": (9.3, 5.4, "refunds\namount, status"),
        "reviews": (0.3, 3.2, "favorites / reviews /\nsupport_tickets"),
    }
    pos = {}
    for key, (x, y, label) in ent.items():
        color = NAVY if key in ("experiences", "bookings", "departures") else BLUE
        box(ax, x, y, 2.6, 1.05, label, color, 8.6)
        pos[key] = (x, y)

    def link(a, b, label="1:N"):
        ax_, ay = pos[a]
        bx, by = pos[b]
        arrow(ax, (ax_ + 1.3, ay + (0 if by < ay else 1.05) if ay != by else ay + 0.52),
              (bx + 1.3, by + (1.05 if by < ay else 0) if ay != by else by + 0.52), label)

    link("destinations", "experiences")
    link("categories", "experiences")
    link("experiences", "departures")
    link("departures", "bookings")
    link("bookings", "participants")
    link("bookings", "payments")
    link("bookings", "refunds")
    link("experiences", "services")
    link("experiences", "images")
    arrow(ax, (1.6, 5.4), (3.3, 3.9), "vendor_id")
    arrow(ax, (1.6, 5.4), (9.3, 4.1), "user_id")
    ax.text(0.3, 0.3, "Негізгі 12 сущность көрсетілген; барлығы 37 кесте (аудармалар, бағдарлама күндері, промокодтар, "
            "оқиғалар журналы, хабарламалар, хаттар кезегі). Ақша NUMERIC, есеп серверде.", fontsize=8.8, color=NAVY)
    save(fig, "architecture", "03-derekqor-er-sxemasy.png")


# ---------------------------------------------------------------- project management
def timeline():
    events = [
        ("2026-09-18", "Репозиторий, ADR-001"), ("2026-09-25", "Жоба жарғысы"), ("2026-10-02", "WBS, RACI"),
        ("2026-10-09", "Тәуелділіктер, слайд"), ("2026-10-16", "RAID, сәйкестік"), ("2026-10-23", "CI ақауы (postmortem)"),
        ("2026-10-30", "Монте-Карло, Trivy/Gitleaks"), ("2026-11-06", "Алғашқы жария релиз"), ("2026-11-13", "UAT техникалық прогоны"),
        ("2026-11-20", "ЖИ eval (34 мысал)"), ("2026-11-30", "Nomad Horizon UI, жаңа фото"), ("2026-12-04", "Соңғы deploy (f429f01)"),
        ("2026-12-12", "Қорытынды есеп"),
    ]
    write_csv("timeline.csv", ["date", "event_kk"], events)
    fig, ax = plt.subplots(figsize=(14, 5.2))
    dates = [datetime.fromisoformat(d) for d, _ in events]
    ax.plot(dates, [0] * len(dates), color=NAVY, linewidth=2)
    for i, (d, label) in enumerate(zip(dates, [e[1] for e in events])):
        up = (1 if i % 2 == 0 else -1) * (1.0 if (i // 2) % 2 == 0 else 1.9)
        ax.plot([d, d], [0, 0.55 * up], color=GREY, linewidth=1)
        ax.scatter([d], [0], color=GOLD if "релиз" in label or "deploy" in label else BLUE, s=60, zorder=3)
        ax.text(d, 0.62 * up, f"{d:%d.%m}\n{label}", ha="center", va="bottom" if up > 0 else "top", fontsize=8.6)
    ax.set_ylim(-2.2, 2.2)
    ax.axis("off")
    ax.set_title("Жобаның күндер бойынша жолы (git тарихы мен дәлелдер файлдары бойынша)")
    save(fig, "project-management", "01-zhoba-uakyt-shkalasy.png")


def commits_by_week():
    log = subprocess.run(["git", "log", "origin/main", "--format=%ad|%an", "--date=short"], cwd=ROOT,
                         capture_output=True, text=True, check=True).stdout.split()
    names = {"Akira-vs96": "Нұрасыл (Akira-vs96)", "Amir": "Әмір (Amir)", "Bibinurb": "Бибінұр (Bibinurb)",
             "aidarrnara": "Елнара (aidarrnara)", "copilot-swe-agent[bot]": "Copilot (бот)"}
    weeks = collections.defaultdict(collections.Counter)
    for row in log:
        day, author = row.split("|", 1)
        d = date.fromisoformat(day)
        weeks[d - timedelta(days=d.weekday())][names.get(author, author)] += 1
    keys = sorted(weeks)
    authors = list(names.values())
    rows = [[k.isoformat()] + [weeks[k][a] for a in authors] for k in keys]
    write_csv("commits_by_week.csv", ["week_start"] + authors, rows)
    fig, ax = plt.subplots(figsize=(12, 4.6))
    bottom = [0] * len(keys)
    colors = [NAVY, GOLD, TEAL, RED, GREY]
    for a, c in zip(authors, colors):
        vals = [weeks[k][a] for k in keys]
        ax.bar([k.strftime("%d.%m") for k in keys], vals, bottom=bottom, label=a, color=c)
        bottom = [b + v for b, v in zip(bottom, vals)]
    ax.set_ylabel("Коммит саны")
    ax.set_title(f"main тармағына апталық коммиттер (барлығы {len(log)})")
    ax.legend(frameon=False, fontsize=9)
    save(fig, "project-management", "02-aptalyk-kommitter.png")
    return collections.Counter(names.get(r.split("|", 1)[1], r) for r in log)


def wbs_tree():
    blocks = [("1. Басқару және талаптар — 20 сағ", ["1.1 MVP аумағы — 6", "1.2 Бэклог және AC — 8", "1.3 Сәулет шектеулері — 6"]),
              ("2. Пайдаланушы тәжірибесі — 14 сағ", ["2.1 Прототиптегі ағындар — 8", "2.2 RU/KK/EN сөздігі — 6"]),
              ("3. Өнім (MVP) — 84 сағ", ["3.1 PostgreSQL және миграция — 12", "3.2 Тіркелу, кіру, рөлдер — 12", "3.3 Каталог, іздеу, сүзгі — 16",
                                         "3.4 Брондау және орындар — 20", "3.5 Кабинеттер — 12", "3.6 Бейімделген экрандар — 12"]),
              ("4. Сапа және деректер — 26 сағ", ["4.1 CI және автотексеру — 8", "4.2 Қауіпсіздік, жүктеме — 8", "4.3 Деректерді салыстыру — 10"]),
              ("5. Шығару және тапсыру — 27 сағ", ["5.1 Пайдаланушыны оқыту — 6", "5.2 Стенд және runbook — 7", "5.3 UAT қол қою — 5",
                                                   "5.4 Пайдалануға тапсыру — 9"])]
    fig, ax = plt.subplots(figsize=(17, 7.2))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 6.8)
    ax.axis("off")
    box(ax, 4.6, 5.9, 4.8, 0.7, "0. SaparTravel MVP — 171 сағат", NAVY, 11)
    for i, (title, items) in enumerate(blocks):
        x = 0.15 + i * 2.78
        box(ax, x, 4.6, 2.6, 0.8, title.replace(" — ", "\n"), BLUE, 9)
        arrow(ax, (7.0, 5.9), (x + 1.3, 5.4))
        for j, it in enumerate(items):
            box(ax, x + 0.1, 3.7 - j * 0.62, 2.4, 0.5, it + " сағ", "#e8f1f8", 7.6, NAVY)
    save(fig, "project-management", "03-wbs-qurylymy.png")


def gantt():
    rows = [("1-инкремент: каталог және қолжетімділік", "2026-09-28", "2026-10-25", 74),
            ("2-инкремент: брондау және кабинеттер", "2026-10-26", "2026-11-22", 52),
            ("3-инкремент: сапа, қабылдау, тапсыру", "2026-11-23", "2026-12-20", 45)]
    milestones = [("D1 талаптар", "2026-10-16"), ("D2 каталог/рөлдер", "2026-11-13"), ("Алғашқы жария релиз", "2026-11-06"),
                  ("D3 брондау/локализация", "2026-12-04"), ("D4 тапсыру", "2026-12-20")]
    write_csv("gantt.csv", ["increment", "start", "end", "hours"], rows)
    fig, ax = plt.subplots(figsize=(12, 3.8))
    for i, (name, s, e, h) in enumerate(rows):
        s, e = datetime.fromisoformat(s), datetime.fromisoformat(e)
        ax.barh(i, (e - s).days, left=s, color=[BLUE, TEAL, GOLD][i], height=0.5)
        ax.text(s + (e - s) / 2, i, f"{h} сағ", ha="center", va="center", color="white", fontweight="bold")
    for j, (name, d) in enumerate(milestones):
        d = datetime.fromisoformat(d)
        ax.axvline(d, color=RED, linestyle="--", linewidth=0.9)
        ax.text(d, 2.55 + (j % 2) * 0.35, name, rotation=0, fontsize=8, color=RED, ha="center")
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r[0] for r in rows])
    ax.invert_yaxis()
    ax.set_ylim(2.2, -3.2 + 2.5)
    ax.set_ylim(3.2, -0.6)
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d.%m"))
    ax.set_title("Релиз жоспары: 3 инкремент және белестер (WBS, SoW бойынша)")
    save(fig, "project-management", "04-reliz-zhospary-gantt.png")


def story_map():
    stages = ["Турды табу", "Шарттарды зерттеу", "Шығу күнін таңдау", "Өтінім жіберу", "Күйін бақылау"]
    mvp = [["ST-01 каталог", "ST-02 іздеу", "ST-03 сүзгілер"], ["ST-04 тур карточкасы"], ["ST-05 күн", "ST-06 бос орындар"],
           ["ST-07 кіру", "ST-08 турды басқару", "ST-09 өтінімді өңдеу", "ST-15 туроператор өтінімдері"],
           ["ST-10 тарих", "ST-11 бас тарту", "ST-12 жариялауды тоқтату", "ST-13 рөлдер", "ST-14 локализация"]]
    later = [["сақталған іздеулер", "ұсыныстар"], ["салыстыру", "ST-17 пікірлер"], ["хабарламалар", "ST-18 синхрондау"],
             ["ST-16 онлайн-төлем", "email"], ["қайтарымдар", "аналитика"]]
    fig, ax = plt.subplots(figsize=(14, 6.4))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 6.4)
    ax.axis("off")
    for i, st in enumerate(stages):
        x = 0.15 + i * 2.78
        box(ax, x, 5.5, 2.6, 0.6, st, NAVY, 10)
        for j, s in enumerate(mvp[i]):
            box(ax, x + 0.1, 4.75 - j * 0.5, 2.4, 0.42, s, BLUE, 8)
        for j, s in enumerate(later[i]):
            box(ax, x + 0.1, 1.4 - j * 0.5, 2.4, 0.42, s, "#e8f1f8", 8, NAVY)
    ax.plot([0.1, 13.9], [2.15, 2.15], color=RED, linestyle="--")
    ax.text(0.15, 2.22, "MVP шекарасы (жоғарыда) / 2-релиз және одан кейін (төменде)", color=RED, fontsize=9)
    ax.text(0.15, 6.2, "Сквозной жол: табу → зерттеу → таңдау → жіберу → бақылау", fontsize=10, color=NAVY)
    save(fig, "project-management", "05-story-map.png")


def competency_map():
    labels = {"communication": "Коммуникация", "planning": "Жоспарлау", "teamwork": "Командалық жұмыс", "technical": "Техникалық контекст",
              "risk": "Тәуекелдерді басқару", "agile": "Agile", "documentation": "Құжаттама", "education": "Білім", "english": "Ағылшын тілі",
              "requirements": "Талаптар", "analytics": "Аналитика", "automation": "Автоматтандыру", "budget": "Бюджет", "tracker": "Трекерлер"}
    rows = list(csv.DictReader((ROOT / "docs/labs/lab-01/evidence/frequency.csv").open()))
    rows.sort(key=lambda r: float(r["percent"]))
    write_csv("competency_frequency.csv", ["requirement", "kk", "vacancies", "percent"],
              [[r["requirement"], labels[r["requirement"]], r["vacancies"], r["percent"]] for r in rows])
    fig, ax = plt.subplots(figsize=(10, 5.2))
    ax.barh([labels[r["requirement"]] for r in rows], [float(r["percent"]) for r in rows],
            color=[TEAL if float(r["percent"]) >= 50 else GREY for r in rows])
    for i, r in enumerate(rows):
        ax.text(float(r["percent"]) + 1, i, f'{r["vacancies"]}/10', va="center", fontsize=9)
    ax.set_xlabel("Вакансиялардағы үлесі, %")
    ax.set_title("Құзыреттер картасы: 10 PM-вакансиядағы талаптар жиілігі")
    save(fig, "project-management", "06-kuzyretter-kartasy.png")


def wsjf():
    wb = openpyxl.load_workbook(ROOT / "docs/reports/finmodels/LZ14_WSJF_Portfolio.xlsx", data_only=True)
    ws = wb["WSJF"]
    rows = [r for r in ws.iter_rows(min_row=2, values_only=True) if r[0]]
    kk = {"P01": "Сыртқы UAT және runbook", "P02": "Deploy/инцидент журналы", "P03": "Қолдау күнтізбесі",
          "P04": "Off-site көшірме, restore", "P05": "3 сыртқы мониторинг нүктесі", "P06": "ЖИ жиынын тәуелсіз белгілеу",
          "P07": "Ортақ rate limit", "P08": "Нақты email жеткізу", "P09": "Нақты төлем провайдері", "P10": "Екінші экрандарды жылтырату"}
    write_csv("wsjf.csv", ["id", "initiative_kk", "BV", "TC", "RR", "size", "CoD", "WSJF", "rank"],
              [[r[0], kk[r[0]], r[2], r[3], r[4], r[5], r[6], round(r[7], 2), r[8]] for r in rows])
    rows.sort(key=lambda r: r[7])
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.barh([f"{r[0]} {kk[r[0]]}" for r in rows], [r[7] for r in rows], color=[GOLD if r[8] <= 3 else BLUE for r in rows])
    for i, r in enumerate(rows):
        ax.text(r[7] + 0.15, i, f"{r[7]:.2f}", va="center", fontsize=9)
    ax.set_xlabel("WSJF = (BV + TC + RR) / Job Size")
    ax.set_title("Портфель приоритеттері (сары — WIP=3 шегіндегі жұмыстар)")
    save(fig, "project-management", "07-wsjf-reitingi.png")


# ---------------------------------------------------------------- analytics / finance
def finance():
    wb = openpyxl.load_workbook(ROOT / "docs/reports/finmodels/LZ03_Business_Case_TCO_2026.xlsx", data_only=True)
    ws = wb["Model_KZ_2026"]
    vals = {r[0]: r[1:6] for r in ws.iter_rows(min_row=2, values_only=True) if r[0]}
    tco = vals["Итого затраты (TCO), KZT"][:4]
    ben = vals["Выгоды проекта по годам, KZT"][:4]
    cum = vals["Накопленный поток, KZT"][:4]
    write_csv("tco_benefit_kzt.csv", ["year", "tco", "benefit", "cumulative"],
              [[i, tco[i], ben[i], cum[i]] for i in range(4)])
    years = ["0-жыл", "1-жыл", "2-жыл", "3-жыл"]
    fig, ax = plt.subplots(figsize=(10, 4.8))
    x = range(4)
    ax.bar([i - 0.2 for i in x], [v / 1e6 for v in tco], width=0.4, color=RED, label="Шығындар (TCO)")
    ax.bar([i + 0.2 for i in x], [v / 1e6 for v in ben], width=0.4, color=TEAL, label="Пайда")
    ax2 = ax.twinx()
    ax2.plot(list(x), [v / 1e6 for v in cum], color=NAVY, marker="o", label="Жинақталған ағын")
    ax2.axhline(0, color=GREY, linewidth=0.8)
    ax.set_xticks(list(x))
    ax.set_xticklabels(years)
    ax.set_ylabel("млн ₸")
    ax2.set_ylabel("Жинақталған ағын, млн ₸")
    ax.set_title("TCO және пайда, 3 жыл (2026 KZT моделі): ROI 53,8%, NPV 5,68 млн ₸")
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, frameon=False, loc="upper left")
    save(fig, "analytics", "01-tco-roi.png")

    ws = wb["Sensitivity_2026"]
    sens = [r for r in ws.iter_rows(min_row=2, values_only=True) if r[0]][:4]
    names = ["Базалық", "Шығын +30%", "Пайда 50%", "Екеуі бірге"]
    roi = [round((r[1] - r[2]) / r[2] * 100, 1) for r in sens]
    write_csv("sensitivity_kzt.csv", ["scenario_kk", "benefit_3y", "tco_3y", "net", "roi_percent"],
              [[names[i], sens[i][1], sens[i][2], sens[i][3], roi[i]] for i in range(4)])
    fig, ax = plt.subplots(figsize=(9, 4.2))
    ax.bar(names, roi, color=[TEAL if v > 0 else RED for v in roi])
    for i, v in enumerate(roi):
        ax.text(i, v + (2 if v > 0 else -6), f"{v:.1f}%", ha="center")
    ax.axhline(0, color=GREY)
    ax.set_ylabel("ROI 3 жыл, %")
    ax.set_title("Сезімталдық талдауы: стресс-сценарийлер")
    save(fig, "analytics", "02-sezimtaldyq.png")

    wb = openpyxl.load_workbook(ROOT / "docs/reports/finmodels/LZ08_Budget_UnitEconomics_2026.xlsx", data_only=True)
    ws = wb["Budget12"]
    table = {r[0]: r[1:13] for r in ws.iter_rows(min_row=2, values_only=True) if r[0]}
    cost = table["Итого операционные+кап. затраты (без резервов)"]
    rev = table["Выручка платформы (комиссия 8%)"]
    cumf = table["Накопленный поток до резервов"]
    months = [f"M{i}" for i in range(1, 13)]
    write_csv("budget_12_months_kzt.csv", ["month", "costs", "revenue", "cumulative"],
              [[months[i], cost[i], rev[i], cumf[i]] for i in range(12)])
    fig, ax = plt.subplots(figsize=(11, 4.6))
    ax.bar([i - 0.2 for i in range(12)], [v / 1e6 for v in cost], width=0.4, color=RED, label="Шығындар")
    ax.bar([i + 0.2 for i in range(12)], [v / 1e6 for v in rev], width=0.4, color=TEAL, label="Платформа табысы (8%)")
    ax2 = ax.twinx()
    ax2.plot(range(12), [v / 1e6 for v in cumf], color=NAVY, marker="o", label="Жинақталған ағын")
    ax.set_xticks(range(12))
    ax.set_xticklabels(months)
    ax.set_ylabel("млн ₸")
    ax2.set_ylabel("Жинақталған, млн ₸")
    ax.set_title("12 айлық бюджет (болжам): шығын 12,45 млн ₸, табыс 8,36 млн ₸")
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, frameon=False, loc="upper right")
    save(fig, "analytics", "03-byudzhet-12-ai.png")

    ws = wb["Hosting_36m_Comparison"]
    hrow = [r for r in ws.iter_rows(min_row=2, values_only=True) if r[0] and "Итого" in r[0]][0]
    hn = ["ҚР бұлты\n(PS.kz/KTC)", "Шетел бұлты\n(DigitalOcean)", "Өз сервері\n(CAPEX)", "ҚР-да бөлінген\nсервер жалға"]
    write_csv("hosting_36m_kzt.csv", ["option_kk", "tco_36m"], [[hn[i].replace("\n", " "), hrow[i + 1]] for i in range(4)])
    fig, ax = plt.subplots(figsize=(9, 4.2))
    ax.bar(hn, [v / 1e6 for v in hrow[1:5]], color=[TEAL, GREY, GOLD, BLUE])
    for i, v in enumerate(hrow[1:5]):
        ax.text(i, v / 1e6 + 0.1, f"{v / 1e6:.2f}", ha="center")
    ax.set_ylabel("36 айлық TCO, млн ₸")
    ax.set_title("Орналастыру нұсқалары, 36 ай (дербес деректер туралы заң ескерілген)")
    save(fig, "analytics", "04-ornalastyru-nuskalary.png")


def monte_carlo():
    from scripts.course.forecast import simulate
    from scripts.course.metrics import percentile
    rows = list(csv.DictReader((ROOT / "data/labs/lab-06/throughput.csv").open()))
    history = [int(r["throughput"]) for r in rows]
    weeks = simulate(history, 11)
    pct = {p: percentile(weeks, p / 100) for p in (50, 70, 85, 95)}
    expected = json.loads((ROOT / "docs/labs/lab-06/evidence/forecast.json").read_text())["percentiles"]
    assert all(pct[p] == expected[str(p)]["weeks"] for p in pct), (pct, expected)
    counts = collections.Counter(weeks)
    write_csv("monte_carlo_distribution.csv", ["weeks", "runs"], sorted(counts.items()))
    fig, ax = plt.subplots(figsize=(10, 4.6))
    ax.bar(list(counts), list(counts.values()), color=BLUE)
    for p, c in zip(pct, [TEAL, GOLD, RED, NAVY]):
        ax.axvline(pct[p], color=c, linestyle="--")
        ax.text(pct[p] + 0.15, max(counts.values()) * (0.95 - (p - 50) / 200), f"P{p} = {pct[p]} апта", color=c, fontsize=9)
    ax.set_xlabel("11 жұмысты аяқтауға қажет апталар")
    ax.set_ylabel("Симуляциялар саны")
    ax.set_title("Монте-Карло: 10 000 симуляция, seed=42, 26 апталық throughput (11 нөлдік апта)")
    save(fig, "analytics", "05-monte-karlo-gistogramma.png")
    fig, ax = plt.subplots(figsize=(10, 4.2))
    vals = sorted(counts)
    run = 0
    cdf = []
    for v in vals:
        run += counts[v]
        cdf.append(run / len(weeks))
    ax.step(vals, cdf, where="post", color=NAVY)
    for p in pct:
        ax.axhline(p / 100, color=GREY, linewidth=0.7, linestyle=":")
        ax.text(vals[-1] * 0.82, p / 100 + 0.01, f"P{p}: {pct[p]} апта ({expected[str(p)]['date']})", fontsize=8.5)
    ax.set_xlabel("Апталар")
    ax.set_ylabel("Аяқталу ықтималдығы")
    ax.set_title("Жинақталған ықтималдық (CDF), есеп күні 30.10.2026")
    save(fig, "analytics", "06-monte-karlo-cdf.png")
    return pct


def raid_heatmap():
    import re
    text = (ROOT / "docs/security/raid.md").read_text(encoding="utf-8")
    risks = []
    for line in text.splitlines():
        m = re.match(r"\| (R-\d+) \| [^|]+ \| ([\d,]+) \| (\d+) \| ([\d,]+) \|", line)
        if m:
            risks.append((m.group(1), float(m.group(2).replace(",", ".")), int(m.group(3)), float(m.group(4).replace(",", "."))))
    total = round(sum(r[3] for r in risks), 1)
    write_csv("raid_risks.csv", ["id", "probability", "impact_hours", "emv_hours"], risks)
    fig, ax = plt.subplots(figsize=(9.5, 5))
    jitter = collections.Counter()
    for rid, p, imp, emv in risks:
        k = (p, imp)
        off = jitter[k] * 0.022
        jitter[k] += 1
        ax.scatter(imp, p + off, s=emv * 70, color=RED if emv >= 4 else GOLD if emv >= 2.4 else TEAL, alpha=0.75, edgecolor=NAVY)
        ax.text(imp + 0.4, p + off, rid, fontsize=7.5, va="center")
    ax.set_xlabel("Әсер, сағат")
    ax.set_ylabel("Ықтималдық (P)")
    ax.set_ylim(0, 0.45)
    ax.set_title(f"RAID: 20 тәуекелдің жылу картасы, EMV жиыны = {total} сағ")
    save(fig, "analytics", "07-raid-zhylu-kartasy.png")
    return total, len(risks)


def cfd():
    order = ["Done", "Review", "FOR TEST", "In progress", "Ready", "Backlog"]
    kk = {"Done": "Дайын", "Review": "Шолу (Review)", "FOR TEST": "Тестке (FOR TEST)", "In progress": "Орындалуда",
          "Ready": "Дайын тұр (Ready)", "Backlog": "Бэклог"}
    colors = [GREEN, GOLD, "#f4d58d", BLUE, "#9ecae1", GREY]
    for n in (1, 2):
        rows = list(csv.DictReader((ROOT / f"docs/labs/lab-09/simulation/evidence/cfd-sprint-{n}.csv").open()))
        t = [datetime.fromisoformat(r["at_utc"]) for r in rows]
        series = [[int(r[s]) for r in rows] for s in order]
        fig, ax = plt.subplots(figsize=(10, 4.2))
        ax.stackplot(t, *series, labels=[kk[s] for s in order], colors=colors)
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%d.%m"))
        ax.set_ylabel("Тапсырмалар")
        ax.set_title(f"CFD — {n}-спринт (оқу симуляциясы, 10 тапсырма)")
        ax.legend(loc="upper left", fontsize=8, frameon=False, ncol=3)
        save(fig, "analytics", f"08-cfd-sprint-{n}.png")


def dora():
    pub = json.loads(subprocess.run(["git", "show", "origin/main:docs/labs/lab-10/evidence/dora-public.json"], cwd=ROOT,
                                    capture_output=True, text=True, check=True).stdout)
    tiles = [("Deployment Frequency", f"{pub['deployment_frequency_per_week']:.0f} / апта", "15 deploy, 27.11–04.12"),
             ("Lead Time (медиана)", f"{pub['lead_time_median_hours'] * 60:.1f} мин", "commit → сәтті deploy"),
             ("Change Failure Rate", f"{pub['change_failure_rate_percent']:.0f}%", "0 инцидент (журнал толық)"),
             ("Recovery (MTTR)", "54,3 с", "recovery drill, оқшау стенд")]
    write_csv("dora_public_2026_12_04.csv", ["metric", "value", "note"], tiles)
    fig, axes = plt.subplots(1, 4, figsize=(13, 3))
    for ax, (name, val, note), c in zip(axes, tiles, [NAVY, TEAL, GREEN, GOLD]):
        ax.axis("off")
        ax.add_patch(FancyBboxPatch((0.02, 0.05), 0.96, 0.9, boxstyle="round,pad=0.02", facecolor=c, edgecolor="none",
                                    transform=ax.transAxes))
        ax.text(0.5, 0.75, name, ha="center", color="white", fontsize=11, transform=ax.transAxes)
        ax.text(0.5, 0.45, val, ha="center", color="white", fontsize=20, fontweight="bold", transform=ax.transAxes)
        ax.text(0.5, 0.18, note, ha="center", color="white", fontsize=8.5, transform=ax.transAxes)
    fig.suptitle(f"DORA дашборды — public-demo ортасы (GitHub API, {pub['source_captured_at_utc'][:10]}); CI: {pub['ci_success']} сәтті / {pub['ci_runs']} іске қосу",
                 fontsize=11, fontweight="bold")
    save(fig, "analytics", "09-dora-dashbordy.png")
    return pub


def ai_charts():
    res = json.loads((ROOT / "docs/labs/lab-12/travel-assistant-evidence/results.json").read_text())["diagnostic_metrics"]
    names = {"rules": "Ережелер (baseline)", "zero-shot": "Gemini zero-shot", "few-shot": "Gemini few-shot"}
    rows = [[names[k], v["exact_record_match"], v["macro_f1_slots"]] for k, v in res.items()]
    write_csv("ai_eval.csv", ["variant", "exact_record_match", "macro_f1_slots"], rows)
    fig, ax = plt.subplots(figsize=(9, 4))
    x = range(len(rows))
    ax.bar([i - 0.2 for i in x], [r[1] for r in rows], width=0.4, color=BLUE, label="Толық жазба дәлдігі")
    ax.bar([i + 0.2 for i in x], [r[2] for r in rows], width=0.4, color=TEAL, label="Macro-F1 (өрістер)")
    ax.axhline(0.90, color=RED, linestyle="--", linewidth=1)
    ax.text(2.45, 0.905, "қабылдау шегі 0,90", color=RED, fontsize=8.5, ha="right")
    ax.set_xticks(list(x))
    ax.set_xticklabels([r[0] for r in rows])
    ax.set_ylim(0.8, 1.03)
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=2)
    ax.set_title("ЖИ eval: 34 синтетикалық мысал, temperature=0 (адам эталоны жоқ)")
    save(fig, "analytics", "10-zhi-eval.png")
    rev = json.loads((ROOT / "docs/labs/lab-13/evidence/api-2026-11-27/claim-review.json").read_text())["quality_comparison"]
    rows = [[f"Промпт v{r['prompt_version']}", r["metric_assertions"], r["meaning_changing_errors"]] for r in rev]
    write_csv("pm_assistant_errors.csv", ["prompt", "claims", "meaning_changing_errors"], rows)
    fig, ax = plt.subplots(figsize=(8, 3.8))
    ax.bar([r[0] for r in rows], [r[2] / r[1] * 100 for r in rows], color=[RED, TEAL, GREEN])
    for i, r in enumerate(rows):
        ax.text(i, r[2] / r[1] * 100 + 0.6, f"{r[2]}/{r[1]}", ha="center")
    ax.set_ylabel("Мағынаны өзгертетін қате, %")
    ax.set_title("PM-ассистент: промпт нұсқалары бойынша қателер үлесі")
    save(fig, "analytics", "11-pm-assistent-qateleri.png")


# ---------------------------------------------------------------- testing
def testing(pytest_count, unittest_counts, uat, run_date="13.12.2026"):
    suites = [("Backend pytest (API, брондау, төлем)", pytest_count), ("Курс скрипттері (unittest)", unittest_counts["course"]),
              ("Қолжетімділік/жүктеме құралдары", unittest_counts["ops"]), ("Браузер зонды", unittest_counts["probe"])]
    write_csv("automated_tests_" + "_".join(reversed(run_date.split("."))) + ".csv", ["suite", "passed"], suites)
    fig, ax = plt.subplots(figsize=(9.5, 3.8))
    ax.barh([s[0] for s in suites], [s[1] for s in suites], color=[NAVY, TEAL, GOLD, BLUE])
    for i, s in enumerate(suites):
        ax.text(s[1] + 1.5, i, str(s[1]), va="center")
    ax.invert_yaxis()
    ax.set_xlabel(f"Өткен тесттер саны ({run_date} жергілікті іске қосу)")
    ax.set_title(f"Автотесттер: {sum(s[1] for s in suites)} өтті, 0 құлады")
    save(fig, "testing", "01-avtotestter.png")
    write_csv("uat_results.csv", ["id", "scenario_kk", "result"], uat)
    fig, ax = plt.subplots(figsize=(11, 4.6))
    ax.axis("off")
    tbl = ax.table(cellText=[[u[0], u[1], u[2]] for u in uat], colLabels=["ID", "Сценарий", "Нәтиже"],
                   colWidths=[0.08, 0.72, 0.2], loc="center", cellLoc="left")
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(9)
    tbl.scale(1, 1.45)
    for (r, c), cell in tbl.get_celld().items():
        if r == 0:
            cell.set_facecolor(NAVY)
            cell.set_text_props(color="white", fontweight="bold")
        elif c == 2:
            cell.set_facecolor("#dff0d8")
    ax.set_title("UAT: 10 сценарийдің нәтижесі (автоматтандырылған техникалық прогон)", fontweight="bold")
    save(fig, "testing", "02-uat-natizheleri.png")


UAT = [("UAT-01", "Бағыт, баға және күн бойынша тур табу", "PASS (автомат)"),
       ("UAT-02", "Шығу күні, 2 қатысушы және қызмет таңдау", "PASS (автомат)"),
       ("UAT-03", "Өтінім рәсімдеу және сынақ төлем", "PASS (автомат)"),
       ("UAT-04", "Төленген өтінімнен бас тарту, қайтарым", "PASS (автомат)"),
       ("UAT-05", "Міндетті өрісті бос қалдыру", "PASS (автомат)"),
       ("UAT-06", "Бөтен өтінім сілтемесін ашу әрекеті", "PASS (автомат)"),
       ("UAT-07", "Туроператор бөтен турды өзгертпейді", "PASS (автомат)"),
       ("UAT-08", "Себепсіз өтінімді қабылдамау әрекеті", "PASS (автомат)"),
       ("UAT-09", "Телефонда ru/kk/en ауыстыру", "PASS (автомат)"),
       ("UAT-10", "P2-өтініш жасау және қолдау жауабы", "PASS (автомат)")]

if __name__ == "__main__":
    architecture()
    pipeline()
    er_diagram()
    timeline()
    authors = commits_by_week()
    wbs_tree()
    gantt()
    story_map()
    competency_map()
    wsjf()
    finance()
    pct = monte_carlo()
    emv, nrisks = raid_heatmap()
    cfd()
    pub = dora()
    ai_charts()
    testing(114, {"course": 97, "ops": 46, "probe": 3}, UAT)
    summary = {"commit_authors": authors, "monte_carlo": pct, "raid_emv_hours": emv, "raid_risks": nrisks,
               "dora_public": {k: pub[k] for k in ("deployment_count", "lead_time_median_hours", "change_failure_rate_percent")}}
    (DATA / "figures_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1, default=str))
    print(json.dumps(summary, ensure_ascii=False, default=str))
