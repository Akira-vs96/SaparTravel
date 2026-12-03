"""Generate the personal 10-slide Owner / Fullstack / Backend defense deck with live screenshots."""
from pathlib import Path
import subprocess
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend"))

from app.services.ticket_pdf import render_ticket_pdf  # noqa: E402

OUT_PPTX = ROOT / "docs/labs/lab-15/owner-fullstack-backend-defense.pptx"
ASSETS_TMP = Path("/tmp/owner_deck_assets")
ASSETS_TMP.mkdir(parents=True, exist_ok=True)

# Real live screenshots captured from https://sapartravel.onrender.com
BRAIN = Path("/home/akira/.gemini/antigravity/brain")
SHOT_HOME_LIGHT = BRAIN / "103f732e-6d00-4134-bfdc-b0f036f659e4/browser_sandbox/screenshots/step_63_shot_1.png"
SHOT_HOME_DARK = BRAIN / "103f732e-6d00-4134-bfdc-b0f036f659e4/browser_sandbox/screenshots/step_9_shot_1.png"
SHOT_ASSISTANT = BRAIN / "103f732e-6d00-4134-bfdc-b0f036f659e4/browser_sandbox/screenshots/step_65_shot_1.png"
SHOT_LOGIN = BRAIN / "103f732e-6d00-4134-bfdc-b0f036f659e4/browser_sandbox/screenshots/step_67_shot_1.png"
SHOT_BOOKING = BRAIN / "6c7035a9-169e-4dfb-90b1-b8e22be9cf77/browser_evidence/d5a95fc4-5d9b-49d3-8494-9be53ece8820/final_step_28.png"
SHOT_MANAGE = BRAIN / "6c7035a9-169e-4dfb-90b1-b8e22be9cf77/browser_evidence/d5a95fc4-5d9b-49d3-8494-9be53ece8820/final_step_77.png"

# Render crisp live PDF ticket preview
sample_booking = {
    "reference": "SAP-2026-LIVE",
    "status": "confirmed",
    "start_date": "2026-12-11",
    "end_date": "2026-12-14",
    "travelers_count": 2,
    "contact_name": "Айгерим Нурланова",
    "contact_email": "aigerim@example.com",
    "currency": "KZT",
    "discount_amount": "49800.00",
    "total_amount": "483200.00",
    "experience": {
        "title": "Озёра и каньоны Алматинского края · Кольсай",
        "destination": "Казахстан",
    },
    "participants": [{"name": "Айгерим Нурланова"}, {"name": "Нұрасыл Әбілқасым"}],
    "items": [
        {"name": "Тур: Озёра и каньоны Алматы", "quantity": 2, "total_amount": "498000.00", "currency": "KZT"},
        {"name": "Индивидуальный трансфер", "quantity": 1, "total_amount": "35000.00", "currency": "KZT"},
    ],
}
ticket_pdf_path = ASSETS_TMP / "ticket.pdf"
ticket_pdf_path.write_bytes(render_ticket_pdf(sample_booking, lang="ru"))
subprocess.run(["pdftoppm", "-png", "-r", "120", str(ticket_pdf_path), str(ASSETS_TMP / "ticket")], check=True)
SHOT_TICKET = ASSETS_TMP / "ticket-1.png"

# Celestial Tian Shan Palette
C_DARK_BG = RGBColor(0x07, 0x15, 0x26)      # Deep Night Sky
C_DARK_CARD = RGBColor(0x0D, 0x1E, 0x33)    # Elevated Dark Navy
C_DARK_BORDER = RGBColor(0x1E, 0x3A, 0x5F)  # Steel Sky Border
C_BG_LIGHT = RGBColor(0xF8, 0xFA, 0xFC)     # Alabaster
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
C_NAVY = RGBColor(0x0F, 0x29, 0x42)         # Deep Midnight Navy
C_SKY = RGBColor(0x02, 0x84, 0xC7)          # Glacier Sky Blue
C_SKY_LIGHT = RGBColor(0x7D, 0xD3, 0xFC)    # Light Glacier Sky
C_GOLD = RGBColor(0xC2, 0x82, 0x2A)         # Champagne Gold
C_GOLD_LIGHT = RGBColor(0xFD, 0xE0, 0x47)   # Bright Gold
C_INK = RGBColor(0x0F, 0x17, 0x2A)          # Slate 900
C_MUTED = RGBColor(0x47, 0x55, 0x69)        # Slate 600
C_LIGHT_TEXT = RGBColor(0xE2, 0xE8, 0xF0)   # Slate 200
C_LINE = RGBColor(0xE2, 0xE8, 0xF0)         # Slate 200 border

FONT_MAIN = "DejaVu Sans"
FONT_SERIF = "DejaVu Serif"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def set_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, x, y, w, h, fill_color, border_color=None, border_pt=1.0, rounded=False):
    st = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shape = slide.shapes.add_shape(st, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(border_pt)
    else:
        shape.line.fill.background()
    if rounded and shape.adjustments:
        shape.adjustments[0] = 0.06
    return shape


def add_text(slide, x, y, w, h, text, size=13, color=C_INK, bold=False, italic=False,
             align=PP_ALIGN.LEFT, font_name=FONT_MAIN, line_spacing=1.2):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    for idx, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line_spacing
        r = p.add_run()
        r.text = line
        r.font.name = font_name
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = color
    return box


def add_pill(slide, x, y, w, h, text, bg_color, fg_color, size=10):
    pill = add_rect(slide, x, y, w, h, bg_color, rounded=True)
    if pill.adjustments:
        pill.adjustments[0] = 0.5
    tf = pill.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.06)
    tf.margin_right = Inches(0.06)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.name = FONT_MAIN
    r.font.size = Pt(size)
    r.font.bold = True
    r.font.color.rgb = fg_color
    return pill


def add_header(slide, eyebrow, title, num, badge, dark=False):
    add_rect(slide, 0, 0, 10.6, 0.08, C_SKY if dark else C_NAVY)
    add_rect(slide, 10.6, 0, 2.733, 0.08, C_GOLD)
    add_text(slide, 0.65, 0.24, 9.2, 0.28, eyebrow.upper(), size=9.8,
             color=C_SKY_LIGHT if dark else C_SKY, bold=True)
    add_text(slide, 0.65, 0.52, 9.5, 0.48, title, size=20,
             color=C_WHITE if dark else C_INK, bold=True)
    add_pill(slide, 10.15, 0.40, 1.65, 0.34, badge,
             C_DARK_CARD if dark else C_NAVY, C_GOLD_LIGHT if dark else C_WHITE, size=9.5)
    add_text(slide, 11.88, 0.42, 0.82, 0.32, f"{num:02d}/10", size=11,
             color=C_SKY_LIGHT if dark else C_MUTED, bold=True, align=PP_ALIGN.RIGHT)
    add_rect(slide, 0.65, 7.06, 12.03, 0.015, C_DARK_BORDER if dark else C_LINE)
    add_text(slide, 0.65, 7.11, 7.2, 0.28,
             "SaparTravel · Персональная защита: Owner / Fullstack / Backend Developer",
             size=9.2, color=C_MUTED if not dark else RGBColor(0x94, 0xA3, 0xB8))
    add_text(slide, 8.8, 7.11, 3.88, 0.28, "sapartravel.onrender.com", size=9.2,
             color=C_SKY_LIGHT if dark else C_SKY, bold=True, align=PP_ALIGN.RIGHT)


def add_table(slide, x, y, w, h, headers, rows, widths, dark=False):
    shape = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(x), Inches(y), Inches(w), Inches(h))
    tbl = shape.table
    for i, cw in enumerate(widths):
        tbl.columns[i].width = Inches(cw)
    for c_i, head in enumerate(headers):
        cell = tbl.cell(0, c_i)
        cell.fill.solid()
        cell.fill.fore_color.rgb = C_NAVY if not dark else C_DARK_BORDER
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        r = cell.text_frame.paragraphs[0].add_run()
        r.text = head
        r.font.name = FONT_MAIN
        r.font.size = Pt(10.5)
        r.font.bold = True
        r.font.color.rgb = C_WHITE
    for r_i, row in enumerate(rows):
        bg = (C_WHITE if r_i % 2 == 0 else RGBColor(0xF1, 0xF5, 0xF9)) if not dark else (
            C_DARK_CARD if r_i % 2 == 0 else RGBColor(0x0A, 0x19, 0x2B)
        )
        for c_i, val in enumerate(row):
            cell = tbl.cell(r_i + 1, c_i)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            r = cell.text_frame.paragraphs[0].add_run()
            r.text = str(val)
            r.font.name = FONT_MAIN
            r.font.size = Pt(10)
            r.font.bold = (c_i == 0)
            r.font.color.rgb = C_INK if not dark else C_LIGHT_TEXT
    return shape


def add_framed_shot(slide, path: Path, x, y, w, h, caption="", dark=False):
    add_rect(slide, x, y, w, h, C_DARK_CARD if dark else C_WHITE,
             border_color=C_DARK_BORDER if dark else C_LINE, border_pt=1.2, rounded=True)
    if path.exists():
        img_h = h - (0.34 if caption else 0.14)
        slide.shapes.add_picture(str(path), Inches(x + 0.08), Inches(y + 0.08), width=Inches(w - 0.16), height=Inches(img_h))
    if caption:
        add_text(slide, x + 0.10, y + h - 0.28, w - 0.20, 0.24, caption, size=9,
                 color=C_SKY_LIGHT if dark else C_MUTED, bold=True, align=PP_ALIGN.CENTER)


def add_notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


# ==============================================================================
# SLIDE 1: COVER
# ==============================================================================
s1 = prs.slides.add_slide(BLANK)
set_bg(s1, C_DARK_BG)
add_rect(s1, 0, 0, 10.6, 0.10, C_SKY)
add_rect(s1, 10.6, 0, 2.733, 0.10, C_GOLD)

add_pill(s1, 0.65, 0.68, 4.35, 0.36, "ПЕРСОНАЛЬНАЯ ЗАЩИТА РОЛИ · 2026", C_DARK_CARD, C_SKY_LIGHT, size=10)
add_text(s1, 0.65, 1.32, 6.2, 0.85, "SaparTravel", size=46, color=C_WHITE, bold=True)
add_text(s1, 0.65, 2.15, 6.2, 0.65, "Owner · Fullstack · Backend", size=24, color=C_GOLD_LIGHT, italic=True, font_name=FONT_SERIF)
add_text(s1, 0.65, 2.95, 5.9, 1.25,
         "Полная архитектура, разработка ядра FastAPI + PostgreSQL 17, 3D-интерфейс Celestial Tian Shan, Google Sign-In, реальный Gmail SMTP, Google Gemini API и CI/CD на Render + Neon.",
         size=13.5, color=C_LIGHT_TEXT, line_spacing=1.32)

badges = ["FastAPI + SQLAlchemy 2", "PostgreSQL 17 / Neon", "React 19 + Three.js 3D", "Google OAuth2 + SMTP", "Google Gemini API", "246+ тестов · CI/CD"]
for i, b in enumerate(badges):
    add_pill(s1, 0.65 + (i % 2) * 2.95, 4.45 + (i // 2) * 0.46, 2.80, 0.35, b, C_DARK_CARD, C_LIGHT_TEXT, size=10)

add_framed_shot(s1, SHOT_HOME_LIGHT, 6.85, 0.85, 5.85, 5.35, "Живой продакшен: https://sapartravel.onrender.com (3D-глобус)", dark=True)

add_rect(s1, 0.65, 6.32, 12.03, 0.015, C_DARK_BORDER)
add_text(s1, 0.65, 6.46, 12.0, 0.55,
         "Прод: https://sapartravel.onrender.com   ·   GitHub: Akira-vs96/SaparTravel   ·   Портфолио: 15/15 ЛЗ (275/275 шагов)",
         size=11, color=C_SKY_LIGHT, bold=True)
add_notes(s1, "Представление личной роли: Owner + Fullstack + Backend Developer. Справа — живой скриншот нашего продакшена на Render.")


# ==============================================================================
# SLIDE 2: 3 РОЛИ — КАРТА ОТВЕТСТВЕННОСТИ
# ==============================================================================
s2 = prs.slides.add_slide(BLANK)
set_bg(s2, C_BG_LIGHT)
add_header(s2, "Зона ответственности", "Три роли в одном проекте: Owner × Backend × Fullstack", 2, "Роль")

cols = [
    ("01 · OWNER (ВЛАДЕЛЕЦ)", C_GOLD,
     "• Владелец репозитория GitHub и облака Render + Neon\n"
     "• Границы MVP («входит / не входит») в Уставе и SoW\n"
     "• Архитектурные решения ADR-001 … ADR-006\n"
     "• Доска GitHub Projects (Ready / Blocked / WIP)\n"
     "• Финансы TCO/ROI, ценовая политика 24 туров в KZT\n"
     "• Контроль релизов, отката и честности аудита"),
    ("02 · BACKEND DEVELOPER", C_NAVY,
     "• Модульный монолит FastAPI + SQLAlchemy 2\n"
     "• 7 Alembic-миграций PostgreSQL 17 + идемпотентный seed\n"
     "• Серверный расчёт цен KZT + FOR UPDATE от овербукинга\n"
     "• JWT + blacklist logout, Argon2, RBAC, Rate Limiting\n"
     "• Реальный Google Sign-In OAuth2 + Gmail SMTP Outbox\n"
     "• Google Gemini API + нативная генерация PDF-билетов"),
    ("03 · FULLSTACK & DEVOPS", C_SKY,
     "• React 19 + Router 7 + Vite 8 + Context API\n"
     "• Дизайн-система Celestial Tian Shan (Light / Dark)\n"
     "• 3D-глобус Алматы и 3D-горы Тянь-Шаня (Three.js)\n"
     "• 3 языка (ru/kk/en), валюты KZT/USD/EUR, сравнение\n"
     "• Multi-stage Docker + GitHub Actions CI/CD\n"
     "• 246+ pytest, Playwright (45 экранов), 0 high CVE"),
]
for idx, (hdr, col, body) in enumerate(cols):
    x = 0.65 + idx * 4.10
    add_rect(s2, x, 1.38, 3.85, 5.40, C_WHITE, C_LINE, rounded=True)
    add_rect(s2, x, 1.38, 3.85, 0.52, col)
    add_text(s2, x + 0.16, 1.48, 3.55, 0.34, hdr, size=11.5, color=C_WHITE, bold=True)
    add_text(s2, x + 0.18, 2.08, 3.50, 4.55, body, size=11.3, color=C_INK, line_spacing=1.35)
add_notes(s2, "Чётко разделяем 3 роли, чтобы комиссия видела системность: продуктовые решения (Owner), серверное ядро и безопасность (Backend), интерфейс/3D/CI-CD (Fullstack).")


# ==============================================================================
# SLIDE 3: OWNER — ПРОДУКТ, ADR, ЭКОНОМИКА И УПРАВЛЕНИЕ
# ==============================================================================
s3 = prs.slides.add_slide(BLANK)
set_bg(s3, C_BG_LIGHT)
add_header(s3, "Роль Owner · ЛЗ 1–8, ЛЗ 14", "Управление скоупом, решениями ADR и экономикой", 3, "Owner")

add_table(s3, 0.65, 1.38, 7.25, 4.15,
          ["Управленческий артефакт", "Ключевое решение Owner", "Где показать"],
          [
              ["ADR-001 · Модель поставки", "Гибрид: фиксированные вехи + недельные итерации", "docs/adr/ADR-001.md"],
              ["ADR-006 · ИИ-стратегия", "Отказ от локальной Ollama → Google Gemini API", "docs/adr/ADR-006.md"],
              ["Устав и SoW (ЛЗ 3, 8)", "Чёткий «не входит»: нет реального эквайринга", "docs/labs/lab-03, lab-08"],
              ["Экономика TCO / FinOps", "Запуск 9,32 млн ₸; учебный прод 0 ₸ (Render+Neon)", "docs/finmodel.ods"],
              ["Монте-Карло (ЛЗ 6)", "10 000 прогонов с нулевыми неделями (P50 / P85)", "notebooks/lab-6-*.ipynb"],
              ["RAID / EMV / WSJF", "EMV резерв 62 ч; портфельный лимит WIP = 3", "docs/labs/lab-07, lab-14"],
          ],
          [2.15, 3.25, 1.85])

add_rect(s3, 8.15, 1.38, 4.53, 4.15, C_DARK_BG, rounded=True)
add_text(s3, 8.40, 1.58, 4.05, 0.36, "ПОЧЕМУ ЭТИ РЕШЕНИЯ СИЛЬНЫЕ", size=12, color=C_GOLD_LIGHT, bold=True)
add_text(s3, 8.40, 2.04, 4.05, 3.30,
         "1. Честные границы: реальные карты не списываются, демо-платёж изолирован адаптером.\n\n"
         "2. Реалистичный рынок РК: цены 24 туров подняты миграцией 0007 (от 249 000 до 1 290 000 ₸).\n\n"
         "3. Локализация ПДн: в ЛЗ 8 доказано, что для коммерческого прода в РК нужен сервер в РК.\n\n"
         "4. Прозрачность: 275/275 шагов методички + честное разделение автопроверок и живых событий.",
         size=10.8, color=C_LIGHT_TEXT, line_spacing=1.26)

add_rect(s3, 0.65, 5.75, 12.03, 1.05, C_NAVY, rounded=True)
add_text(s3, 0.90, 5.92, 11.5, 0.72,
         "Главный тезис Owner на защите: мы управляем проектом не по ощущениям, а по артефактам и цифрам — от вероятностного прогноза P85 до EMV-резерва и DORA-метрик из GitHub API.",
         size=12, color=C_WHITE, bold=True, line_spacing=1.3)
add_notes(s3, "Показываем управленческую зрелость Owner: все ключевые решения оформлены через ADR, расчёты воспроизводятся скриптами, а аудит ничего не приукрашивает.")


# ==============================================================================
# SLIDE 4: BACKEND — АРХИТЕКТУРА И БАЗА ДАННЫХ
# ==============================================================================
s4 = prs.slides.add_slide(BLANK)
set_bg(s4, C_BG_LIGHT)
add_header(s4, "Роль Backend Developer · Ядро системы", "Модульный монолит FastAPI + PostgreSQL 17 + Alembic", 4, "Backend")

add_table(s4, 0.65, 1.38, 12.03, 3.65,
          ["Слой / Модуль", "Файлы в backend/app/", "Ответственность и инженерные гарантии"],
          [
              ["HTTP API & Schemas", "api/routes.py, commerce_routes.py, identity.py, engagement.py, travel_assistant.py", "REST-контракт, Pydantic-валидация, OpenAPI /docs, строгие HTTP-коды (401/403/409/422/429)"],
              ["Бизнес-логика", "services/commerce_service.py, catalog_service.py, mail_service.py, ticket_pdf.py", "Серверный расчёт KZT, политика возвратов, промокоды SAPAR10, генерация PDF-билетов"],
              ["Домен и БД", "domain/models.py, domain/engagement.py, db.py", "SQLAlchemy 2 ORM, снепшоты броней (цены не меняются задним числом), переводы ru/kk/en"],
              ["Миграции и Seed", "migrations/versions/0001..0007, seed.py", "7 последовательных Alembic-миграций + pg_advisory_xact_lock в seed.py (0 дублей)"],
              ["Фоновый Worker", "worker.py", "Снимает истёкшие резервы (15 мин) и отправляет очередь писем outbound_emails по SMTP"],
          ],
          [2.15, 3.85, 6.03])

cards_b = [
    ("ACID + FOR UPDATE", "Пессимистическая блокировка выезда в PostgreSQL → 0 овербукингов (test_concurrency.py)", C_NAVY),
    ("СЕРВЕРНЫЕ ДЕНЬГИ", "Клиент не передаёт цену: сервер сам считает выезд × людей + услуги − скидку в KZT", C_SKY),
    ("МИГРАЦИЯ 0007", "Обновление цен 24 туров прямо на живой БД Neon без потери существующих броней", C_GOLD),
]
for idx, (t_c, b_c, acc) in enumerate(cards_b):
    x = 0.65 + idx * 4.10
    add_rect(s4, x, 5.25, 3.85, 1.55, C_WHITE, C_LINE, rounded=True)
    add_rect(s4, x + 0.14, 5.40, 0.08, 1.25, acc)
    add_text(s4, x + 0.34, 5.38, 3.35, 0.32, t_c, size=11.5, color=acc, bold=True)
    add_text(s4, x + 0.34, 5.72, 3.35, 0.98, b_c, size=10.5, color=C_MUTED, line_spacing=1.22)
add_notes(s4, "Объясняем архитектуру бэкенда: почему модульный монолит (одна ACID-граница), как защитили места от двойной покупки через SELECT FOR UPDATE и почему клиент не может подделать цену.")


# ==============================================================================
# SLIDE 5: НАДЁЖНОСТЬ БРОНИРОВАНИЯ + ЖИВОЙ PDF-БИЛЕТ
# ==============================================================================
s5 = prs.slides.add_slide(BLANK)
set_bg(s5, C_DARK_BG)
add_header(s5, "Backend · Коммерция и электронные документы", "Сквозное бронирование и PDF-билет (fpdf2 + QR)", 5, "Backend", dark=True)

add_rect(s5, 0.65, 1.38, 5.25, 5.42, C_DARK_CARD, C_DARK_BORDER, rounded=True)
add_text(s5, 0.90, 1.58, 4.75, 0.36, "Цепочка оплаты и PDF-ваучера", size=14, color=C_GOLD_LIGHT, bold=True)
add_text(s5, 0.90, 2.04, 4.75, 4.55,
         "1. Резерв мест (15 мин): POST /bookings блокирует выезд в PostgreSQL, фиксирует снепшот тура и считает итог в KZT.\n\n"
         "2. Тестовая оплата + 3DS: демо-адаптер (•••• 4242) переводит бронь в confirmed; повторный клик идемпотентен.\n\n"
         "3. Нативный PDF (GET /bookings/{id}/ticket.pdf):\n"
         "   • Библиотека fpdf2 + встроенные TTF-шрифты DejaVu (100% поддержка RU, ҚАЗ ұ/ә/қ, ₸ и EN).\n"
         "   • Детерминированная векторная QR-матрица из sha256(reference).\n"
         "   • Перфорация посадочного талона, список участников, таблица оплаты и промокод.\n\n"
         "4. Плюс обновлённый HTML-ваучер и календарь (.ics) — проверено на живом Render (35 999 байт, HTTP 200).",
         size=10.8, color=C_LIGHT_TEXT, line_spacing=1.24)

add_framed_shot(s5, SHOT_TICKET, 6.12, 1.38, 3.20, 5.42, "Живой PDF-билет (ticket.pdf)", dark=True)
add_framed_shot(s5, SHOT_BOOKING, 9.52, 1.38, 3.16, 5.42, "Страница подтверждённой брони", dark=True)
add_notes(s5, "Демонстрируем реальный результат работы бэкенда: слева — логика транзакций и генерации PDF, в центре — настоящий рендер нашего PDF-билета с QR-матрицей и символом тенге, справа — живая страница подтверждённой брони на Render.")


# ==============================================================================
# SLIDE 6: БЕЗОПАСНОСТЬ, GOOGLE SIGN-IN И РЕАЛЬНЫЙ GMAIL SMTP
# ==============================================================================
s6 = prs.slides.add_slide(BLANK)
set_bg(s6, C_BG_LIGHT)
add_header(s6, "Backend Security · Идентификация и доступ", "Google OAuth2, Gmail SMTP и защита аккаунтов", 6, "Security")

add_rect(s6, 0.65, 1.38, 6.20, 5.42, C_WHITE, C_LINE, rounded=True)
add_text(s6, 0.90, 1.56, 5.70, 0.36, "Реализованные механизмы безопасности (identity.py)", size=14, color=C_NAVY, bold=True)
add_text(s6, 0.90, 2.00, 5.70, 4.65,
         "• Google Sign-In (In production — открыт для всех):\n"
         "  Фронтенд получает ID Token от Google Identity Services → бэкенд проверяет его через oauth2.googleapis.com/tokeninfo (aud == GOOGLE_CLIENT_ID и email_verified == true) → выдаёт наш JWT.\n\n"
         "• Реальное восстановление пароля (Gmail SMTP):\n"
         "  В БД хранится только SHA-256 хэш одноразового токена (TTL 30 мин). Письмо пишется в таблицу outbound_emails (Outbox) и уходит через smtp.gmail.com:587 (STARTTLS).\n\n"
         "• Защита паролей и сессий:\n"
         "  Argon2 + DUMMY_HASH (защита от timing-атак), серверный logout через RevokedAccessToken (blacklist jti), Rate Limiting, RBAC (traveler / vendor / admin).\n\n"
         "• Секреты (GEMINI_API_KEY, SMTP_PASSWORD, JWT_SECRET) строго в Render Environment — не попадают в git (проверяет gitleaks).",
         size=10.8, color=C_INK, line_spacing=1.24)

add_framed_shot(s6, SHOT_LOGIN, 7.10, 1.38, 5.58, 4.15, "Живой /login: палитра Celestial Tian Shan + Google Sign-In")

add_rect(s6, 7.10, 5.72, 5.58, 1.08, C_DARK_BG, rounded=True)
add_text(s6, 7.32, 5.84, 5.15, 0.85,
         "Живой статус /api/v1/auth/providers (HTTP 200):\n"
         "google_enabled: true   ·   email_recovery_mode: \"smtp\"",
         size=11, color=C_SKY_LIGHT, bold=True, line_spacing=1.35)
add_notes(s6, "Подробно разбираем безопасность: Google OAuth2 в статусе In production, реальный Gmail SMTP через Outbox-паттерн, Argon2, защита от timing-атак и серверный отзыв JWT.")


# ==============================================================================
# SLIDE 7: ИИ НА GOOGLE GEMINI API (БЕЗ OLLAMA)
# ==============================================================================
s7 = prs.slides.add_slide(BLANK)
set_bg(s7, C_DARK_BG)
add_header(s7, "Backend AI · ЛЗ 12–13", "Google Gemini API: подбор туров без галлюцинаций", 7, "Gemini AI", dark=True)

add_framed_shot(s7, SHOT_ASSISTANT, 0.65, 1.38, 6.25, 4.25, "Живой /assistant: 3D-рельеф гор + выдача тура Казахстана (249 000 ₸)", dark=True)

add_rect(s7, 7.15, 1.38, 5.53, 5.42, C_DARK_CARD, C_DARK_BORDER, rounded=True)
add_text(s7, 7.40, 1.56, 5.05, 0.36, "Инженерная архитектура ИИ (ADR-006)", size=14, color=C_GOLD_LIGHT, bold=True)
add_text(s7, 7.40, 2.02, 5.05, 4.60,
         "• Почему без Ollama: локальная 0.5B модель проиграла правилам, а GPU-сервер ($64/мес) окупается только с ~103 000 запросов/мес.\n\n"
         "• Паттерн «LLM → Фильтры → PostgreSQL»:\n"
         "  Gemini 3.5 Flash Lite возвращает строгий JSON (бюджет, страна, категория, дни, люди), а реальные карточки, цены и остатки мест возвращает FastAPI.\n\n"
         "• Evals ЛЗ 12 (34 примера, temp=0, seed=42):\n"
         "  Zero-shot + правила: Exact Match 1.000, стоимость ~$6.19 за 10 000 запросов.\n\n"
         "• PM-ассистент ЛЗ 13: Python считает цифры из GitHub API, Gemini пишет черновик с source_keys → смысловые ошибки снижены с 17,4% до 0/26.\n\n"
         "• Отказоустойчивость: экспоненциальный retry на HTTP 429; при сбое Gemini сайт работает автономно.",
         size=10.6, color=C_LIGHT_TEXT, line_spacing=1.22)

add_rect(s7, 0.65, 5.82, 6.25, 0.98, C_DARK_CARD, C_DARK_BORDER, rounded=True)
add_text(s7, 0.88, 5.96, 5.80, 0.72,
         "Ключ GEMINI_API_KEY хранится только в бэкенде. Пользователь явно уведомлён о работе Gemini и видит все распознанные фильтры.",
         size=10.8, color=C_SKY_LIGHT, bold=True, line_spacing=1.28)
add_notes(s7, "Показываем инженерный подход к ИИ: почему отказались от Ollama, как исключили галлюцинации цен через строгий JSON + поиск в PostgreSQL и как замерили качество в ЛЗ 12–13.")


# ==============================================================================
# SLIDE 8: FULLSTACK — CELESTIAL TIAN SHAN UI/UX + THREE.JS 3D
# ==============================================================================
s8 = prs.slides.add_slide(BLANK)
set_bg(s8, C_BG_LIGHT)
add_header(s8, "Роль Fullstack Developer · React 19 + Three.js", "Celestial Tian Shan UI/UX, 3D WebGL и адаптивность", 8, "Fullstack")

add_framed_shot(s8, SHOT_HOME_LIGHT, 0.65, 1.38, 5.85, 3.65, "Светлая тема · 3D-глобус Алматы · 24 обновлённых фото")
add_framed_shot(s8, SHOT_HOME_DARK, 6.83, 1.38, 5.85, 3.65, "Тёмная тема ([data-theme='dark']) · Контраст WCAG")

fs_cards = [
    ("THREE.JS 3D + FALLBACK", "TravelGlobe3D.jsx (дуги из Алматы) и MountainTerrain3D.jsx; dispose() памяти GPU + fallback без WebGL", C_NAVY),
    ("ЯЗЫКИ И ВАЛЮТЫ", "ru / kk / en + переключатель KZT / USD / EUR в шапке (36px капсулы) с сохранением в localStorage", C_SKY),
    ("UX-ФИЧИ И E2E", "Плавающая панель сравнения (до 3 туров), быстрые фильтры, кнопка «Поделиться», 0 переполнений 360/768/1440px", C_GOLD),
]
for idx, (ft, fb, fc) in enumerate(fs_cards):
    x = 0.65 + idx * 4.10
    add_rect(s8, x, 5.25, 3.85, 1.55, C_WHITE, C_LINE, rounded=True)
    add_rect(s8, x + 0.14, 5.40, 0.08, 1.25, fc)
    add_text(s8, x + 0.34, 5.38, 3.35, 0.30, ft, size=11, color=fc, bold=True)
    add_text(s8, x + 0.34, 5.70, 3.35, 1.00, fb, size=10.2, color=C_MUTED, line_spacing=1.22)
add_notes(s8, "Показываем Fullstack-уровень: две живые темы (Light и Dark), 3D WebGL на Three.js с аккуратным освобождением памяти и строгую адаптивность под 360px, 768px и 1440px.")


# ==============================================================================
# SLIDE 9: DEVOPS, CI/CD, QA И АДМИН-ПАНЕЛЬ
# ==============================================================================
s9 = prs.slides.add_slide(BLANK)
set_bg(s9, C_BG_LIGHT)
add_header(s9, "Fullstack & DevOps · ЛЗ 10–11", "CI/CD-конвейер, 246+ тестов, Render + Neon и /manage", 9, "DevOps")

add_table(s9, 0.65, 1.38, 6.20, 3.65,
          ["Этап CI/CD (.github/workflows/)", "Что проверяет автоматически"],
          [
              ["1. PostgreSQL 17 + Alembic", "alembic upgrade head, alembic check, повторный seed"],
              ["2. Backend pytest", "246+ тестов (брони, concurrency, Google Auth, PDF, SMTP)"],
              ["3. Frontend Build + Security", "npm ci, vite build (1.1s), npm audit = 0 high CVE"],
              ["4. Playwright E2E", "45 экранов (360/768/1440 × ru/kk/en), бронь, оплата, PDF"],
              ["5. Code & Secrets Scan", "ruff check (0 ошибок), gitleaks (0 утёкших ключей)"],
              ["6. Auto-Deploy (CD)", "Multi-stage Docker → Render Free + Neon PostgreSQL"],
          ],
          [2.45, 3.75])

add_framed_shot(s9, SHOT_MANAGE, 7.10, 1.38, 5.58, 3.65, "Живая админ-панель /manage: роли, туры, брони, аналитика")

add_rect(s9, 0.65, 5.28, 12.03, 1.50, C_DARK_BG, rounded=True)
add_text(s9, 0.90, 5.44, 11.55, 1.20,
         "ЖИВЫЕ ПРИМЕРЫ РАБОТЫ QUALITY GATES В ПРОЕКТЕ:\n"
         "• CI поймал 2 свежие high-уязвимости в react-router-dom@7.18.4 → мгновенно обновили до 7.18.7 (0 CVE).\n"
         "• Playwright поймал переполнение шапки на 360px/768px и коллизию селектора до попадания в прод.\n"
         "• Живой тест поймал коллизию импорта urllib.request.Request в Google OAuth → закрыто коммитом 1797df6 + юнит-тестом.",
         size=11, color=C_LIGHT_TEXT, line_spacing=1.28)
add_notes(s9, "Рассказываем про DevOps и QA на реальных примерах: CI реально ловил баги и CVE до продакшена. Справа — живой скрин админ-панели /manage с управлением ролями.")


# ==============================================================================
# SLIDE 10: ШПАРГАЛКА ОТВЕТОВ И КАРТА ДОКУМЕНТОВ
# ==============================================================================
s10 = prs.slides.add_slide(BLANK)
set_bg(s10, C_DARK_BG)
add_header(s10, "Финал защиты · Ответы комиссии", "Топ-5 вопросов к Owner / Fullstack / Backend", 10, "Q&A", dark=True)

add_table(s10, 0.65, 1.38, 12.03, 4.15,
          ["Вопрос комиссии", "Чёткий ответ в 1 предложение", "Файл / URL для показа"],
          [
              ["Почему монолит, а не микросервисы?", "Одна ACID-граница в PostgreSQL для резерва мест и денег без оверхеда саг", "docs/architecture.md"],
              ["Как защитились от овербукинга?", "Пессимистическая блокировка SELECT ... FOR UPDATE + тест конкурентности", "test_concurrency.py"],
              ["Почему Gemini API, а не Ollama?", "Локальная 0.5B уступила правилам; GPU ($64/мес) окупается только с 103k запр./мес", "docs/adr/ADR-006.md"],
              ["Как работают Google-вход и сброс пароля?", "Google ID Token проверяется на сервере по aud; сброс — SHA-256 + Gmail SMTP Outbox", "backend/app/api/identity.py"],
              ["Где все 15 ЛЗ и доказательства?", "275/275 шагов в единой карте, шпаргалке и живом дашборде курса", "FULL_LABS_REPORT_MAP.md"],
          ],
          [3.10, 6.20, 2.73], dark=True)

add_rect(s10, 0.65, 5.75, 12.03, 1.05, C_SKY, rounded=True)
add_text(s10, 0.92, 5.90, 8.2, 0.76,
         "Готов к вопросам комиссии и живой демонстрации кода / продакшена!\nhttps://sapartravel.onrender.com   ·   github.com/Akira-vs96/SaparTravel",
         size=12.5, color=C_WHITE, bold=True, line_spacing=1.35)
add_pill(s10, 9.35, 6.06, 3.05, 0.44, "OWNER · FULLSTACK · BACKEND", C_GOLD_LIGHT, C_DARK_BG, size=10.5)
add_notes(s10, "Финальный слайд-шпаргалка: держим перед глазами ответы на 5 самых частых технических вопросов и ссылки на живой сайт и документы.")

OUT_PPTX.parent.mkdir(parents=True, exist_ok=True)
prs.save(str(OUT_PPTX))
print(f"Saved: {OUT_PPTX} ({OUT_PPTX.stat().st_size // 1024} KB, {len(prs.slides)} slides)")
