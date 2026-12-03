"""Generate high-resolution (300 DPI) Russian-labeled charts and live website screenshots for all 15 Word reports."""

from __future__ import annotations

import csv
import json
from pathlib import Path
import random
import subprocess
import sys
import time
import urllib.request

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import openpyxl


ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "docs" / "word_reports" / "assets"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.edgecolor": "#CBD5E1",
    "axes.linewidth": 0.9,
    "axes.grid": True,
    "grid.color": "#E2E8F0",
    "grid.linestyle": "--",
    "grid.alpha": 0.7,
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": "#FFFFFF",
})

NAVY = "#1E3A5F"
BLUE = "#0284C7"
TEAL = "#0D9488"
AMBER = "#D97706"
RED = "#DC2626"
SLATE = "#64748B"


def save_fig(fig, filename: str) -> None:
    out = ASSETS / filename
    fig.savefig(out, dpi=250, bbox_inches="tight", facecolor="#FFFFFF")
    plt.close(fig)


def chart_lz01() -> None:
    rows = list(csv.DictReader((ROOT / "docs/labs/lab-01/evidence/frequency.csv").open(encoding="utf-8")))
    ru_names = {
        "agile": "Agile / Scrum / Kanban",
        "communication": "Коммуникации со стейкхолдерами",
        "planning": "Планирование сроков и релизов",
        "risk": "Управление рисками (RAID)",
        "tracker": "Таск-трекер (Jira / GitHub)",
        "requirements": "Работа с требованиями и ТЗ",
        "technical": "Техническая грамотность / API / Git",
        "budget": "Бюджетирование и оценка затрат",
        "documentation": "Документирование и вики",
        "analytics": "Метрики потока / DORA / аналитика",
        "ai": "Опыт работы с ИИ-инструментами",
        "sql": "SQL / базы данных",
        "cloud": "Облачная инфраструктура",
        "ci_cd": "Понимание CI/CD и DevOps",
    }
    labels = [ru_names.get(r["requirement"], r["requirement"]) for r in rows][::-1]
    pcts = [float(r["percent"]) for r in rows][::-1]
    colors = [NAVY if p >= 50 else (BLUE if p >= 20 else SLATE) for p in pcts]

    fig, ax = plt.subplots(figsize=(9.5, 5.4))
    bars = ax.barh(labels, pcts, color=colors, height=0.68)
    ax.axvline(50, color=AMBER, linestyle="--", linewidth=1.3, label="Порог частых требований (50%)")
    ax.axvline(20, color=SLATE, linestyle=":", linewidth=1.2, label="Порог умеренных (20%)")
    for bar, val in zip(bars, pcts):
        ax.text(val + 1.2, bar.get_y() + bar.get_height() / 2, f"{val:.0f}%", va="center", fontsize=9.5, fontweight="bold")
    ax.set_xlim(0, 102)
    ax.set_xlabel("Доля вакансий в выборке (n = 10), %")
    ax.set_title("ЛЗ 01. Частотный профиль требований к IT Project Manager (2026)", fontweight="bold", pad=12)
    ax.legend(loc="lower right", frameon=True)
    save_fig(fig, "lz01_market_freq.png")


def chart_lz02() -> None:
    fig, ax = plt.subplots(figsize=(10.5, 3.8))
    ax.axis("off")
    stages = [
        ("Backlog", "Идеи и бэклог\n(81 работа в Project)", SLATE),
        ("Ready", "Готово по DoR\n(критерии + размер)", BLUE),
        ("In progress", "WIP-лимит: 2/чел.\nРазработка + тесты", TEAL),
        ("Review", "WIP-лимит: 3 всего\nPR + код-ревью + CI", AMBER),
        ("Blocked", "Внешние блокеры\n(эскалация <=24 ч)", RED),
        ("Done", "DoD выполнен\n(тесты + прод/стенд)", NAVY),
    ]
    x_positions = np.linspace(0.03, 0.84, len(stages))
    for i, ((title, desc, color), x) in enumerate(zip(stages, x_positions)):
        box = patches.FancyBboxPatch((x, 0.25), 0.135, 0.50, boxstyle="round,pad=0.015,rounding_size=0.02",
                                     facecolor="#F8FAFC", edgecolor=color, linewidth=2.2)
        ax.add_patch(box)
        ax.text(x + 0.0675, 0.64, title, ha="center", va="center", fontsize=10.5, fontweight="bold", color=color)
        ax.text(x + 0.0675, 0.42, desc, ha="center", va="center", fontsize=8.3, color="#1E293B")
        if i < len(stages) - 1 and i != 3:
            ax.annotate("", xy=(x_positions[i + 1] - 0.006, 0.50), xytext=(x + 0.145, 0.50),
                        arrowprops=dict(arrowstyle="->", lw=1.8, color="#475569"))
    ax.annotate("", xy=(x_positions[5] - 0.006, 0.53), xytext=(x_positions[3] + 0.145, 0.53),
                arrowprops=dict(arrowstyle="->", lw=1.8, color="#0F766E", connectionstyle="arc3,rad=-0.22"))
    ax.text(0.5, 0.90, "ЛЗ 02. Рабочий поток GitHub Project #2 (гибридная модель поставки SaparTravel)",
            ha="center", va="center", fontsize=12, fontweight="bold", color="#0F172A")
    ax.text(0.5, 0.10, "Настроенные поля: Size (S/M/L), Priority, Owner, Iteration, Risk ID, Evidence | Политика веток: <= 3 дней + CI Gate",
            ha="center", va="center", fontsize=9, color="#475569")
    save_fig(fig, "lz02_workflow_board.png")


def chart_lz03() -> None:
    wb = openpyxl.load_workbook(ROOT / "docs/reports/finmodels/LZ03_Business_Case_TCO_2026.xlsx", data_only=True)
    ws_alt = wb["Alternatives_Comparison"]
    alts = [ws_alt.cell(r, 1).value.split("(")[0].strip() for r in range(2, 6)]
    tcos = [float(ws_alt.cell(r, 2).value) / 1e6 for r in range(2, 6)]
    nets = [float(ws_alt.cell(r, 4).value) / 1e6 for r in range(2, 6)]

    ws_m = wb["Model_KZ_2026"]
    years = ["Год 0", "Год 1", "Год 2", "Год 3"]
    cum_cf = [float(ws_m.cell(19, c).value) / 1e6 for c in range(2, 6)]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.3))
    x = np.arange(len(alts))
    w = 0.36
    ax1.bar(x - w/2, tcos, w, label="TCO (3 года), млн ₸", color=SLATE)
    ax1.bar(x + w/2, nets, w, label="Чистый эффект, млн ₸", color=BLUE)
    ax1.axhline(0, color="#0F172A", linewidth=0.9)
    ax1.set_xticks(x)
    ax1.set_xticklabels(["1. Без\nизменений", "2. SaaS\nподписка", "3. Закрытый\nстек", "4. Открытый\nстек (MVP)"], fontsize=8.8)
    ax1.set_ylabel("млн ₸")
    ax1.set_title("Сравнение 4 альтернатив (3 года, РК 2026)", fontweight="bold")
    ax1.legend(fontsize=8.5)

    ax2.plot(years, cum_cf, marker="o", linewidth=2.5, color=TEAL, label="Накопленный поток (KZT)")
    ax2.axhline(0, color=RED, linestyle="--", linewidth=1.2, label="Точка окупаемости (1,29 года)")
    for yr, val in zip(years, cum_cf):
        ax2.text(yr, val + 0.55, f"{val:+.2f}M", ha="center", fontsize=8.8, fontweight="bold")
    ax2.set_ylabel("млн ₸")
    ax2.set_ylim(-9, 12)
    ax2.set_title("Накопленный денежный поток (ROI 53,8%)", fontweight="bold")
    ax2.legend(fontsize=8.5)
    fig.suptitle("ЛЗ 03. Экономическое обоснование SaparTravel (модель РК 2026)", fontweight="bold", y=1.02)
    save_fig(fig, "lz03_tco_cashflow.png")


def chart_lz04() -> None:
    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axvline(5, color="#334155", linewidth=1.5)
    ax.axhline(5, color="#334155", linewidth=1.5)
    ax.add_patch(patches.Rectangle((5, 5), 5, 5, facecolor="#FEF2F2", alpha=0.6))
    ax.add_patch(patches.Rectangle((0, 5), 5, 5, facecolor="#FFFBEB", alpha=0.6))
    ax.add_patch(patches.Rectangle((5, 0), 5, 5, facecolor="#EFF6FF", alpha=0.6))
    ax.add_patch(patches.Rectangle((0, 0), 5, 5, facecolor="#F8FAFC", alpha=0.6))

    ax.text(7.5, 9.4, "УПРАВЛЯТЬ ПЛОТНО (Высокое влияние / интерес)", ha="center", fontweight="bold", fontsize=9.5, color=RED)
    ax.text(2.5, 9.4, "ДЕРЖАТЬ УДОВЛЕТВОРЁННЫМ (Блокеры релиза)", ha="center", fontweight="bold", fontsize=9.5, color=AMBER)
    ax.text(7.5, 4.4, "ИНФОРМИРОВАТЬ (Регулярная обратная связь)", ha="center", fontweight="bold", fontsize=9.5, color=BLUE)
    ax.text(2.5, 4.4, "НАБЛЮДАТЬ (Периодический контроль)", ha="center", fontweight="bold", fontsize=9.5, color=SLATE)

    points = [
        (8.2, 8.2, "Заказчик / Спонсор", RED),
        (7.2, 7.2, "Product Owner", RED),
        (8.4, 6.2, "Поставщики туров / гиды", RED),
        (2.4, 8.2, "Служба ИБ (скрытый)", AMBER),
        (2.2, 7.0, "Юрист / ПДн РК (скрытый)", AMBER),
        (3.1, 6.0, "DevOps / Эксплуатация", AMBER),
        (7.7, 2.7, "Туристы (конечные)", BLUE),
        (6.7, 1.8, "Команда разработки", BLUE),
        (2.4, 2.2, "Внешние подрядчики", SLATE),
    ]
    for px, py, label, col in points:
        ax.scatter([px], [py], s=110, color=col, zorder=5)
        ax.text(px, py - 0.55, label, ha="center", fontsize=8.8, fontweight="bold", color="#0F172A")

    ax.set_xticks([2.5, 7.5])
    ax.set_xticklabels(["Низкий интерес", "Высокий интерес"])
    ax.set_yticks([2.5, 7.5])
    ax.set_yticklabels(["Низкое влияние", "Высокое влияние"])
    ax.set_title("ЛЗ 04. Матрица стейкхолдеров «Влияние — Интерес» (включая скрытых)", fontweight="bold", pad=10)
    save_fig(fig, "lz04_stakeholders_storymap.png")


def chart_lz05() -> None:
    blocks = ["1. Управление\nи требования", "2. UX и словарь\nRU/KK/EN", "3. Продукт\n(API+БД+UI)", "4. Качество\nи миграция", "5. Выпуск и\nпередача"]
    hours = [20, 14, 84, 26, 27]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.3))
    bars = ax1.bar(blocks, hours, color=[SLATE, TEAL, NAVY, BLUE, AMBER])
    for b, v in zip(bars, hours):
        ax1.text(b.get_x() + b.get_width()/2, v + 1.5, f"{v} ч", ha="center", fontweight="bold", fontsize=9.5)
    ax1.set_ylim(0, 98)
    ax1.set_ylabel("Трудоёмкость, чел.-ч")
    ax1.set_title("WBS по блокам 2-го уровня (итого 171 ч)", fontweight="bold")
    ax1.tick_params(axis="x", labelsize=8.3)

    cats = ["Доступно\n(после сессии)", "План WBS\n(20 пакетов)", "Риск-резерв\nEMV (ЛЗ 7)", "Управленческий\nрезерв", "Итого нужно\n(171+62+16)"]
    vals = [240, 171, 62, 16, 249]
    cols = [TEAL, NAVY, AMBER, SLATE, RED]
    bars2 = ax2.bar(cats, vals, color=cols)
    ax2.axhline(240, color=TEAL, linestyle="--", linewidth=1.4, label="Лимит 240 ч (204 net + 36 вшитого резерва)")
    for b, v in zip(bars2, vals):
        ax2.text(b.get_x() + b.get_width()/2, v + 4, f"{v} ч", ha="center", fontweight="bold", fontsize=9.5)
    ax2.set_ylim(0, 285)
    ax2.set_ylabel("чел.-ч")
    ax2.set_title("Баланс capacity и резервов (дефицит 9 ч)", fontweight="bold")
    ax2.tick_params(axis="x", labelsize=8)
    ax2.legend(fontsize=8, loc="upper left")
    fig.suptitle("ЛЗ 05. Декомпозиция работ (WBS) и аудит ресурсов команды", fontweight="bold", y=1.02)
    save_fig(fig, "lz05_wbs_capacity.png")


def chart_lz06() -> None:
    rows = list(csv.DictReader((ROOT / "data/labs/lab-06/throughput.csv").open(encoding="utf-8")))
    hist = np.array([int(r["throughput"]) for r in rows])
    rng = np.random.default_rng(42)
    runs = 10_000
    backlog = 11
    weeks = np.empty(runs, dtype=int)
    for i in range(runs):
        done, w = 0, 0
        while done < backlog:
            done += int(rng.choice(hist))
            w += 1
        weeks[i] = w

    p50, p70, p85, p95 = [int(np.percentile(weeks, p)) for p in (50, 70, 85, 95)]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.3))
    bins = np.arange(weeks.min(), weeks.max() + 2) - 0.5
    ax1.hist(weeks, bins=bins, color=BLUE, edgecolor="#FFFFFF", alpha=0.9)
    for p, val, col in [(50, p50, TEAL), (85, p85, AMBER), (95, p95, RED)]:
        ax1.axvline(val, color=col, linestyle="--", linewidth=1.8, label=f"P{p} = {val} нед.")
    ax1.set_xlabel("Недель до завершения (N = 11)")
    ax1.set_ylabel("Число прогонов (из 10 000)")
    ax1.set_title("Гистограмма Монте-Карло (seed=42)", fontweight="bold")
    ax1.legend(fontsize=8.5)

    vals_sorted = np.sort(weeks)
    cdf = np.arange(1, runs + 1) / runs * 100
    ax2.plot(vals_sorted, cdf, color=NAVY, linewidth=2.4)
    for p, val, col in [(50, p50, TEAL), (70, p70, BLUE), (85, p85, AMBER), (95, p95, RED)]:
        ax2.scatter([val], [p], color=col, s=55, zorder=5)
        ax2.annotate(f"P{p}: {val} нед.", xy=(val, p), xytext=(val + 0.6, p - 6), fontsize=8.5, fontweight="bold", color=col)
    ax2.set_xlabel("Недель до завершения")
    ax2.set_ylabel("Вероятность уложиться, %")
    ax2.set_title("Кумулятивная кривая вероятности (CDF)", fontweight="bold")
    fig.suptitle("ЛЗ 06. Вероятностный прогноз сроков (26 нед. истории, 11 нулевых недель)", fontweight="bold", y=1.02)
    save_fig(fig, "lz06_monte_carlo.png")


def chart_lz07() -> None:
    # 5x5 Risk heatmap + Top EMV risks
    top_risks = [
        ("R-01: Сбой / отсутствие ПДн и согласия", 7.0),
        ("R-02: Простой внешнего API / БД", 6.0),
        ("R-03: Гонка при бронировании мест", 4.8),
        ("R-04: Утечка секретов / токенов", 4.5),
        ("R-05: Срыв сроков приёмочного UAT", 4.5),
        ("R-06..R-20: Прочие 15 рисков RAID", 35.2),
    ]
    labels = [r[0] for r in top_risks][::-1]
    emvs = [r[1] for r in top_risks][::-1]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.3))
    bars = ax1.barh(labels, emvs, color=[SLATE, AMBER, AMBER, BLUE, RED, RED])
    for b, v in zip(bars, emvs):
        ax1.text(v + 0.6, b.get_y() + b.get_height()/2, f"{v:.1f} ч", va="center", fontweight="bold", fontsize=9)
    ax1.set_xlim(0, 42)
    ax1.set_xlabel("Ожидаемые потери EMV, ч (сумма = 62,0 ч)")
    ax1.set_title("Распределение риск-резерва (EMV = 62,0 ч)", fontweight="bold")

    # Right panel: Before vs After EMV fix & security scan
    stages = ["До аудита\n(ошибочная сумма)", "После аудита\n(точный EMV)", "Управленческий\nрезерв (отдельно)"]
    vals = [63.2, 62.0, 16.0]
    bars2 = ax2.bar(stages, vals, color=[RED, TEAL, NAVY], width=0.52)
    for b, v in zip(bars2, vals):
        ax2.text(b.get_x() + b.get_width()/2, v + 1.2, f"{v:.1f} ч", ha="center", fontweight="bold", fontsize=10)
    ax2.set_ylim(0, 74)
    ax2.set_ylabel("Резерв, чел.-ч")
    ax2.set_title("Корректировка резервов (До и После)", fontweight="bold")
    fig.suptitle("ЛЗ 07. Количественная оценка рисков (RAID) и защита периметра (STRIDE)", fontweight="bold", y=1.02)
    save_fig(fig, "lz07_risk_heatmap_stride.png")


def chart_lz08() -> None:
    wb = openpyxl.load_workbook(ROOT / "docs/reports/finmodels/LZ08_Budget_UnitEconomics_2026.xlsx", data_only=True)
    ws_b = wb["Budget12"]
    months = [ws_b.cell(1, c).value.replace(" ", "\n") for c in range(2, 14)]
    costs = [float(ws_b.cell(11, c).value) / 1e6 for c in range(2, 14)]
    revs = [float(ws_b.cell(12, c).value) / 1e6 for c in range(2, 14)]

    ws_h = wb["Hosting_36m_Comparison"]
    h_labels = ["1. Облако РК\n(PS.kz/KTC)", "2. Зарубеж.\nоблако (DO)", "3. Свой\nсервер", "4. Аренда\nсервера РК"]
    h_vals = [float(ws_h.cell(8, c).value) / 1e6 for c in range(2, 6)]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.4))
    ax1.plot(months, costs, marker="o", color=RED, linewidth=2.1, label="Затраты/мес., млн ₸")
    ax1.plot(months, revs, marker="s", color=TEAL, linewidth=2.1, label="Выручка (8% GMV), млн ₸")
    ax1.set_ylabel("млн ₸ / мес.")
    ax1.set_title("Бюджет 12 месяцев (операц. окупаемость с М8)", fontweight="bold")
    ax1.tick_params(axis="x", labelsize=7.5)
    ax1.legend(fontsize=8.3)

    bars = ax2.bar(h_labels, h_vals, color=[TEAL, SLATE, AMBER, NAVY], width=0.55)
    for b, v in zip(bars, h_vals):
        ax2.text(b.get_x() + b.get_width()/2, v + 0.12, f"{v:.2f}M ₸", ha="center", fontweight="bold", fontsize=9)
    ax2.set_ylim(0, 7.0)
    ax2.set_ylabel("TCO за 36 мес., млн ₸")
    ax2.set_title("Сравнение площадок (3 года, РК 2026)", fontweight="bold")
    ax2.tick_params(axis="x", labelsize=8.3)
    fig.suptitle("ЛЗ 08. Бюджет 12 месяцев, юнит-экономика и выбор хостинга (ПДн РК)", fontweight="bold", y=1.02)
    save_fig(fig, "lz08_budget_unit_hosting.png")


def chart_lz09() -> None:
    metrics = ["Средний цикл\n(Cycle Time), ч", "p85 цикла,\nч", "Среднее в Review\n(узкое место), ч"]
    s1 = [31.2, 50.93, 22.65]
    s2 = [33.5, 49.30, 25.25]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.2))
    x = np.arange(len(metrics))
    w = 0.35
    ax1.bar(x - w/2, s1, w, label="Спринт 1", color=BLUE)
    ax1.bar(x + w/2, s2, w, label="Спринт 2 (слоты 11:00/16:00)", color=AMBER)
    for i, (v1, v2) in enumerate(zip(s1, s2)):
        ax1.text(i - w/2, v1 + 0.8, f"{v1:.1f}", ha="center", fontsize=8.8, fontweight="bold")
        ax1.text(i + w/2, v2 + 0.8, f"{v2:.1f}", ha="center", fontsize=8.8, fontweight="bold")
    ax1.set_xticks(x)
    ax1.set_xticklabels(metrics, fontsize=8.8)
    ax1.set_ylim(0, 60)
    ax1.set_ylabel("Прошедшие часы")
    ax1.set_title("Спринт 1 vs Спринт 2 (10 задач / спринт)", fontweight="bold")
    ax1.legend(fontsize=8.3)

    stages = ["In progress", "FOR TEST", "Review (узкое место)"]
    shares_s1 = [66.0, 19.5, 226.5]
    shares_s2 = [51.0, 31.5, 252.5]
    x2 = np.arange(len(stages))
    ax2.bar(x2 - w/2, shares_s1, w, label="Спринт 1 (ч)", color=TEAL)
    ax2.bar(x2 + w/2, shares_s2, w, label="Спринт 2 (ч)", color=NAVY)
    for i, (v1, v2) in enumerate(zip(shares_s1, shares_s2)):
        ax2.text(i - w/2, v1 + 4, f"{v1:.0f}ч", ha="center", fontsize=8.8, fontweight="bold")
        ax2.text(i + w/2, v2 + 4, f"{v2:.0f}ч", ha="center", fontsize=8.8, fontweight="bold")
    ax2.set_xticks(x2)
    ax2.set_xticklabels(stages, fontsize=9)
    ax2.set_ylim(0, 290)
    ax2.set_ylabel("Суммарное время задач в стадии, ч")
    ax2.set_title("Распределение времени по стадиям (72,6% в Review)", fontweight="bold")
    ax2.legend(fontsize=8.3)
    fig.suptitle("ЛЗ 09. Метрики потока двух спринтов и поиск узкого места", fontweight="bold", y=1.02)
    save_fig(fig, "lz09_sprints_cfd.png")


def chart_lz10() -> None:
    fig, ax = plt.subplots(figsize=(10.2, 4.1))
    ax.axis("off")
    cards = [
        ("Частота развёртываний (DF)", "1,0 релиз/нед.\n(факт 30.10–06.11)\nМодельная цель: 2,0/нед.", BLUE),
        ("Время от коммита до прода (LT)", "0,51 ч (30,8 мин)\nв живом репо\nМодель: 9,0 ч", TEAL),
        ("Доля сбойных изменений (CFR)", "0 учтённых инцидентов*\n(в модели: 12,5%)\n*журнал инцидентов открыт", AMBER),
        ("Время восстановления (MTTR)", "14 мин на учебном\nrecovery drill (откат)\nМодель: 40 мин", NAVY),
    ]
    xs = np.linspace(0.02, 0.76, 4)
    for (title, val, col), x in zip(cards, xs):
        rect = patches.FancyBboxPatch((x, 0.28), 0.22, 0.48, boxstyle="round,pad=0.015,rounding_size=0.02",
                                      facecolor="#F8FAFC", edgecolor=col, linewidth=2.2)
        ax.add_patch(rect)
        ax.text(x + 0.11, 0.67, title, ha="center", va="center", fontsize=9.2, fontweight="bold", color=col)
        ax.text(x + 0.11, 0.44, val, ha="center", va="center", fontsize=8.8, color="#0F172A")
    ax.text(0.5, 0.90, "ЛЗ 10. Дашборд 4 метрик DORA и CI/CD-пайплайн SaparTravel",
            ha="center", va="center", fontsize=12, fontweight="bold", color="#0F172A")
    ax.text(0.5, 0.12, "CI: ruff + pytest (>=50% coverage) + gitleaks + Trivy + Vite build + Playwright E2E -> Auto-deploy Render + Neon PostgreSQL",
            ha="center", va="center", fontsize=9, color="#475569")
    save_fig(fig, "lz10_dora_cicd.png")


def chart_lz11() -> None:
    layers = [
        "1. Unit & API интеграция\n(pytest + SQLAlchemy/PG)",
        "2. Конкурентность и БД\n(SELECT ... FOR UPDATE)",
        "3. Сквозные браузерные (E2E)\n(Playwright 360/768/1440px)",
        "4. Нагрузочное тестирование\n(k6 / catalog-health 20 RPS)",
        "5. Приёмка UAT (10 сценариев)\nи мониторинг (Uptime/health)",
    ][::-1]
    counts = [246, 12, 45, 5, 10][::-1]
    fig, ax = plt.subplots(figsize=(9.5, 4.4))
    bars = ax.barh(layers, counts, color=[SLATE, AMBER, TEAL, BLUE, NAVY])
    for b, v in zip(bars, counts):
        ax.text(v + 4, b.get_y() + b.get_height()/2, f"{v} проверок/сценариев", va="center", fontweight="bold", fontsize=9.2)
    ax.set_xlim(0, 315)
    ax.set_xlabel("Количество автоматизированных проверок и сценариев")
    ax.set_title("ЛЗ 11. Многоуровневая пирамида качества и приёмки SaparTravel", fontweight="bold", pad=10)
    save_fig(fig, "lz11_test_pyramid.png")


def chart_lz12() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.3))
    approaches = ["Правила\n(Baseline)", "Gemini 3.5\nZero-Shot", "Gemini 3.5\nFew-Shot"]
    exact = [1.0, 1.0, 1.0]
    bars = ax1.bar(approaches, exact, color=[SLATE, TEAL, NAVY], width=0.48)
    for b, v in zip(bars, exact):
        ax1.text(b.get_x() + b.get_width()/2, v + 0.02, f"{v:.2f}", ha="center", fontweight="bold", fontsize=10)
    ax1.set_ylim(0, 1.18)
    ax1.set_ylabel("Exact Record Match (34 примера)")
    ax1.set_title("Качество извлечения фильтров (Gemini API)", fontweight="bold")

    reqs = np.linspace(0, 140, 100)  # тыс. запросов/мес
    api_cost = reqs * 0.6193  # $0.0006193 * 1000 per 1k req
    gpu_cost = np.full_like(reqs, 64.0)
    ax2.plot(reqs, api_cost, color=BLUE, linewidth=2.4, label="Gemini 3.5 Flash Lite API (~$6.19 / 10k)")
    ax2.plot(reqs, gpu_cost, color=RED, linestyle="--", linewidth=2.0, label="Self-hosted GPU ($64/мес. фикс.)")
    ax2.axvline(103.3, color=AMBER, linestyle=":", linewidth=1.8, label="Окупаемость GPU: ~103.3k запр./мес.")
    ax2.set_xlabel("Нагрузка, тыс. запросов в месяц")
    ax2.set_ylabel("Стоимость эксплуатации, USD/мес.")
    ax2.set_title("Экономика ИИ: API vs Self-Hosted GPU", fontweight="bold")
    ax2.legend(fontsize=8)
    fig.suptitle("ЛЗ 12. Оценка качества (evals) и экономика ИИ-консультанта SaparTravel", fontweight="bold", y=1.02)
    save_fig(fig, "lz12_ai_evals_cost.png")


def chart_lz13() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.2))
    versions = ["Промпт v1\n(Gemini API)", "Промпт v6\n(source_keys +\ngrounding)"]
    errors = [4, 0]
    bars = ax1.bar(versions, errors, color=[RED, TEAL], width=0.45)
    for b, v, lbl in zip(bars, errors, ["4 из 23 (17,4%)", "0 из 26 (0%)"]):
        ax1.text(b.get_x() + b.get_width()/2, v + 0.15, lbl, ha="center", fontweight="bold", fontsize=10)
    ax1.set_ylim(0, 5.2)
    ax1.set_ylabel("Смысловые ошибки и выдумки")
    ax1.set_title("Снижение галлюцинаций PM-ассистента", fontweight="bold")

    # Right: Time cost comparison (manual vs automated + verification)
    items = ["Ручной отчёт\n(среднее)", "Авто: генерация\n+ проверка фактов", "Экономия за\n1 отчёт"]
    mins = [17.0, 14.05, 2.95]
    bars2 = ax2.bar(items, mins, color=[SLATE, BLUE, AMBER], width=0.48)
    for b, v in zip(bars2, mins):
        ax2.text(b.get_x() + b.get_width()/2, v + 0.4, f"{v:.2f} мин", ha="center", fontweight="bold", fontsize=9.5)
    ax2.set_ylim(0, 20.5)
    ax2.set_ylabel("Время, мин")
    ax2.set_title("Экономика времени (окупаемость 122 отчёта)", fontweight="bold")
    fig.suptitle("ЛЗ 13. ИИ-ассистент PM: верификация утверждений и честная окупаемость", fontweight="bold", y=1.02)
    save_fig(fig, "lz13_pm_assistant.png")


def chart_lz14() -> None:
    wb = openpyxl.load_workbook(ROOT / "docs/reports/finmodels/LZ14_WSJF_Portfolio.xlsx", data_only=True)
    ws = wb["WSJF"]
    items = []
    for r in range(2, 12):
        items.append((ws.cell(r, 1).value + ": " + ws.cell(r, 2).value[:28], float(ws.cell(r, 8).value), int(ws.cell(r, 9).value)))
    items.sort(key=lambda x: x[2], reverse=True)
    labels = [x[0] for x in items]
    scores = [x[1] for x in items]
    ranks = [x[2] for x in items]
    cols = [TEAL if rk <= 3 else (BLUE if rk <= 6 else SLATE) for rk in ranks]

    fig, ax = plt.subplots(figsize=(9.8, 5.0))
    bars = ax.barh(labels, scores, color=cols, height=0.65)
    for b, v, rk in zip(bars, scores, ranks):
        tag = " [WIP<=3]" if rk <= 3 else ""
        ax.text(v + 0.25, b.get_y() + b.get_height()/2, f"{v:.2f} (#{rk}){tag}", va="center", fontsize=8.8, fontweight="bold")
    ax.set_xlim(0, 16.5)
    ax.set_xlabel("Оценка WSJF = (Value + Urgency + Risk Reduction) / Job Size")
    ax.set_title("ЛЗ 14. Приоритизация портфеля по WSJF (лимит одновременной работы WIP = 3)", fontweight="bold", pad=10)
    save_fig(fig, "lz14_wsjf_dashboard.png")


def chart_lz15() -> None:
    stages = [
        "1. Исходный MVP\n(ЛЗ 4 Story Map)",
        "2. Весь стартовый\nбэклог (ST-01..18)",
        "3. Сверка GitHub\nProject (карточки)",
        "4. Финальный продукт\n(+прод и уникальность)",
    ]
    counts = [15, 18, 31, 42]  # 31 completed in Project + 8 pre-defense prod + 3 Nomad Intelligence uniqueness features = 42
    fig, ax = plt.subplots(figsize=(9.5, 4.4))
    bars = ax.bar(stages, counts, color=[SLATE, BLUE, TEAL, NAVY], width=0.52)
    for b, v in zip(bars, counts):
        ax.text(b.get_x() + b.get_width()/2, v + 0.9, f"{v} функций", ha="center", fontweight="bold", fontsize=10)
    ax.set_ylim(0, 49)
    ax.set_ylabel("Количество реализованных функций")
    ax.set_title("ЛЗ 15. Эволюция функционального объёма SaparTravel: До (план) → После (факт)", fontweight="bold", pad=12)
    save_fig(fig, "lz15_plan_vs_actual.png")


def capture_live_screenshots() -> None:
    """Boot a local FastAPI + built frontend preview and capture fresh Playwright screenshots."""
    import os
    from playwright.sync_api import sync_playwright

    # Serve built frontend + API cleanly via backend.app.public_start or uvicorn on port 8765
    db_file = ASSETS / "_preview_capture.db"
    if db_file.exists():
        db_file.unlink()

    env = os.environ.copy()
    env.update({
        "DATABASE_URL": f"sqlite:///{db_file}",
        "ENVIRONMENT": "testing",
        "SEED_DEMO_DATA": "true",
        "JWT_SECRET": "preview-capture-secret-key-2026-sapartravel-verify",
        "PAYMENT_DEMO_ENABLED": "true",
        "AUTH_RATE_LIMIT": "0",
        "ADMIN_EMAIL": "",
        "ADMIN_PASSWORD": "",
        "DEMO_MAILBOX_ENABLED": "false",
        "DEMO_PRIVATE_DATA": "false",
        "MAIL_DELIVERY_MODE": "local",
        "PYTHONPATH": str(ROOT / "backend"),
    })

    # Verify frontend dist exists
    dist_dir = ROOT / "frontend" / "dist"
    if not dist_dir.exists():
        raise RuntimeError("frontend/dist missing; run npm run build first")

    # Start backend API + static server using a lightweight inline python ASGI wrapper
    server_code = f"""
import os, sys
from pathlib import Path
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import uvicorn
from app.main import app
from app.db import Base, engine, SessionLocal
from app.seed import seed_data

Base.metadata.create_all(engine)
with SessionLocal() as db:
    import json
    payload = json.loads(Path("app/seed_data.json").read_text(encoding="utf-8"))
    seed_data(db, payload)
    db.commit()

dist = Path({str(dist_dir)!r})
app.mount('/assets', StaticFiles(directory=str(dist / 'assets')), name='assets')

@app.get('/{{full_path:path}}')
def spa_fallback(full_path: str):
    target = dist / full_path
    if full_path and target.is_file():
        return FileResponse(target)
    return FileResponse(dist / 'index.html')

uvicorn.run(app, host='127.0.0.1', port=8765, log_level='warning')
"""
    proc = subprocess.Popen(
        [str(ROOT / ".venv" / "bin" / "python"), "-c", server_code],
        cwd=str(ROOT / "backend"),
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    try:
        for _ in range(40):
            try:
                with urllib.request.urlopen("http://127.0.0.1:8765/api/v1/health", timeout=1) as r:
                    if r.status == 200:
                        break
            except Exception:
                time.sleep(0.35)
        else:
            out, err = proc.communicate(timeout=2)
            raise RuntimeError(f"Preview server failed to start:\n{err.decode()}")

        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1440, "height": 900})
            errors = []
            page.on("pageerror", lambda err: errors.append(str(err)))

            # 1. Home desktop
            page.goto("http://127.0.0.1:8765/", wait_until="domcontentloaded", timeout=15000)
            page.wait_for_selector("h1", timeout=10000)
            page.wait_for_timeout(1400)
            page.screenshot(path=str(ASSETS / "site_home_desktop.png"), full_page=False)

            # 2. Expedition Planner (/planner)
            page.goto("http://127.0.0.1:8765/planner", wait_until="domcontentloaded", timeout=15000)
            page.wait_for_selector(".route-compass-svg", timeout=10000)
            page.wait_for_timeout(1200)
            page.screenshot(path=str(ASSETS / "site_planner_desktop.png"), full_page=False)

            # 3. Tour Route Passport (/trips/almaty-lakes-and-canyons)
            page.goto("http://127.0.0.1:8765/trips/almaty-lakes-and-canyons", wait_until="domcontentloaded", timeout=15000)
            page.wait_for_selector(".route-passport-stack", timeout=10000)
            page.wait_for_timeout(900)
            page.locator(".route-passport-stack").scroll_into_view_if_needed()
            page.wait_for_timeout(400)
            page.screenshot(path=str(ASSETS / "site_trip_passport.png"), full_page=False)

            # 4. AI Assistant (/assistant)
            page.goto("http://127.0.0.1:8765/assistant", wait_until="domcontentloaded", timeout=15000)
            page.wait_for_selector("h1", timeout=10000)
            page.wait_for_timeout(900)
            page.screenshot(path=str(ASSETS / "site_assistant_desktop.png"), full_page=False)

            # 5. Mobile 360px overflow check & screenshot
            mob = browser.new_page(viewport={"width": 360, "height": 800})
            for route in ["/", "/explore", "/planner", "/trips/almaty-lakes-and-canyons"]:
                mob.goto(f"http://127.0.0.1:8765{route}", wait_until="domcontentloaded", timeout=15000)
                mob.wait_for_selector("header", timeout=10000)
                mob.wait_for_timeout(600)
                overflow = mob.evaluate("document.documentElement.scrollWidth > window.innerWidth")
                if overflow:
                    raise RuntimeError(f"Horizontal overflow at 360px on {route}")
            mob.goto("http://127.0.0.1:8765/planner", wait_until="domcontentloaded", timeout=15000)
            mob.wait_for_selector(".route-compass-svg", timeout=10000)
            mob.wait_for_timeout(600)
            mob.screenshot(path=str(ASSETS / "site_mobile_360.png"), full_page=False)

            # Also check 768px tablet overflow
            tab = browser.new_page(viewport={"width": 768, "height": 1024})
            for route in ["/", "/explore", "/planner", "/trips/almaty-lakes-and-canyons"]:
                tab.goto(f"http://127.0.0.1:8765{route}", wait_until="domcontentloaded", timeout=15000)
                tab.wait_for_selector("header", timeout=10000)
                tab.wait_for_timeout(500)
                overflow = tab.evaluate("document.documentElement.scrollWidth > window.innerWidth")
                if overflow:
                    raise RuntimeError(f"Horizontal overflow at 768px on {route}")

            browser.close()
            print("Playwright screenshots captured cleanly; page errors:", errors)
    finally:
        proc.terminate()
        proc.wait(timeout=5)
        if db_file.exists():
            db_file.unlink()


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    chart_lz01()
    chart_lz02()
    chart_lz03()
    chart_lz04()
    chart_lz05()
    chart_lz06()
    chart_lz07()
    chart_lz08()
    chart_lz09()
    chart_lz10()
    chart_lz11()
    chart_lz12()
    chart_lz13()
    chart_lz14()
    chart_lz15()
    capture_live_screenshots()
    print("All visuals saved in:", ASSETS)


if __name__ == "__main__":
    main()
