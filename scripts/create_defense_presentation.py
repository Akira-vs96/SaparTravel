"""Generate the executive 12-slide Nomad Horizon final defense presentation (PPTX + PDF)."""
from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
OUT_PPTX = ROOT / "docs/labs/lab-15/defense.pptx"
PHOTOS = ROOT / "frontend/public/photos"
FIGURES = ROOT / "docs/figures"

# Nomad Horizon Palette
C_DARK_BG = RGBColor(0x07, 0x19, 0x23)      # Deep Kolsai Obsidian
C_DARK_CARD = RGBColor(0x0E, 0x26, 0x34)    # Elevated Dark Slate
C_DARK_BORDER = RGBColor(0x1D, 0x4E, 0x5E)  # Subtle Teal Border
C_SAND_BG = RGBColor(0xF7, 0xF3, 0xEB)      # Warm Silk Sand
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
C_TEAL = RGBColor(0x0D, 0x4A, 0x57)         # Deep Kolsai Teal
C_TURQ = RGBColor(0x14, 0xB8, 0xA6)         # Bright Turquoise
C_TURQ_LIGHT = RGBColor(0x5E, 0xEA, 0xD4)   # Light Aqua
C_GOLD = RGBColor(0xD9, 0x8A, 0x2B)         # Steppe Amber Gold
C_GOLD_LIGHT = RGBColor(0xFD, 0xE6, 0x8A)   # Soft Gold
C_TERRA = RGBColor(0xC8, 0x5A, 0x32)        # Terracotta Accent
C_INK = RGBColor(0x10, 0x24, 0x2C)          # Primary Dark Ink
C_MUTED = RGBColor(0x5B, 0x6D, 0x73)        # Muted Slate
C_LIGHT_TEXT = RGBColor(0xE8, 0xF4, 0xF6)   # Light text on dark
C_LINE = RGBColor(0xE4, 0xDD, 0xD0)         # Warm sand border

FONT_MAIN = "DejaVu Sans"
FONT_SERIF = "DejaVu Serif"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def set_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, x, y, w, h, fill_color, border_color=None, border_pt=1.0, rounded=False):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shape = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(border_pt)
    else:
        shape.line.fill.background()
    if rounded and shape.adjustments:
        shape.adjustments[0] = 0.08
    return shape


def add_text(slide, x, y, w, h, text, size=14, color=C_INK, bold=False, italic=False,
             align=PP_ALIGN.LEFT, font_name=FONT_MAIN, line_spacing=1.18):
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
        run = p.add_run()
        run.text = line
        run.font.name = font_name
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.italic = italic
        run.font.color.rgb = color
    return box


def add_pill(slide, x, y, w, h, text, bg_color, fg_color, size=10.5):
    pill = add_rect(slide, x, y, w, h, bg_color, rounded=True)
    if pill.adjustments:
        pill.adjustments[0] = 0.5
    tf = pill.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.08)
    tf.margin_right = Inches(0.08)
    tf.margin_top = Inches(0)
    tf.margin_bottom = Inches(0)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.name = FONT_MAIN
    r.font.size = Pt(size)
    r.font.bold = True
    r.font.color.rgb = fg_color
    return pill


def add_header(slide, eyebrow, title, slide_num, timing, dark=False):
    # Top accent stripe
    add_rect(slide, 0, 0, 13.333, 0.08, C_TURQ if dark else C_TEAL)
    add_rect(slide, 10.6, 0, 2.733, 0.08, C_GOLD)
    # Eyebrow & Title (single crisp line)
    add_text(slide, 0.65, 0.26, 9.4, 0.28, eyebrow.upper(), size=10,
             color=C_TURQ_LIGHT if dark else C_TEAL, bold=True)
    add_text(slide, 0.65, 0.56, 9.65, 0.50, title, size=20.5,
             color=C_WHITE if dark else C_INK, bold=True)
    # Timing badge + Slide number (single line)
    add_pill(slide, 10.42, 0.42, 1.32, 0.34, timing,
             C_DARK_CARD if dark else C_TEAL, C_GOLD_LIGHT if dark else C_WHITE, size=10)
    add_text(slide, 11.82, 0.44, 0.88, 0.32, f"{slide_num:02d}/12", size=11,
             color=C_TURQ_LIGHT if dark else C_MUTED, bold=True, align=PP_ALIGN.RIGHT)
    # Footer line
    add_rect(slide, 0.65, 7.05, 12.03, 0.015, C_DARK_BORDER if dark else C_LINE)
    add_text(slide, 0.65, 7.10, 6.5, 0.28,
             "SaparTravel · Nomad Horizon 3D + Google Gemini API · Управление ИТ-проектами (2026)",
             size=9.5, color=C_MUTED if not dark else RGBColor(0x88, 0xA8, 0xB3))
    add_text(slide, 8.8, 7.10, 3.88, 0.28, "sapartravel.onrender.com", size=9.5,
             color=C_TURQ_LIGHT if dark else C_TEAL, bold=True, align=PP_ALIGN.RIGHT)


def add_kpi_card(slide, x, y, w, h, label, value, sub, accent=C_TEAL, dark=False):
    add_rect(slide, x, y, w, h, C_DARK_CARD if dark else C_WHITE,
             border_color=C_DARK_BORDER if dark else C_LINE, border_pt=1.0, rounded=True)
    add_rect(slide, x + 0.16, y + 0.16, 0.08, h - 0.32, accent)
    add_text(slide, x + 0.36, y + 0.12, w - 0.48, 0.24, label.upper(), size=9,
             color=C_TURQ_LIGHT if dark else C_MUTED, bold=True)
    add_text(slide, x + 0.36, y + 0.38, w - 0.48, 0.46, value, size=20,
             color=C_WHITE if dark else C_INK, bold=True)
    add_text(slide, x + 0.36, y + 0.84, w - 0.48, h - 0.90, sub, size=9.5,
             color=C_LIGHT_TEXT if dark else C_MUTED, line_spacing=1.15)


def add_notes(slide, text):
    notes = slide.notes_slide
    notes.notes_text_frame.text = text


def add_styled_table(slide, x, y, w, h, headers, rows, col_widths=None, dark=False):
    table_shape = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(x), Inches(y), Inches(w), Inches(h))
    table = table_shape.table
    if col_widths:
        for i, cw in enumerate(col_widths):
            table.columns[i].width = Inches(cw)
    # Header row
    for c_idx, head in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = C_TEAL if not dark else C_DARK_BORDER
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        r = p.add_run()
        r.text = head
        r.font.name = FONT_MAIN
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.color.rgb = C_WHITE
    # Data rows
    for r_idx, row in enumerate(rows):
        bg = (C_WHITE if r_idx % 2 == 0 else RGBColor(0xF2, 0xEC, 0xE1)) if not dark else (
            C_DARK_CARD if r_idx % 2 == 0 else RGBColor(0x0B, 0x20, 0x2C)
        )
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            r = p.add_run()
            r.text = str(val)
            r.font.name = FONT_MAIN
            r.font.size = Pt(10.5)
            r.font.bold = (c_idx == 0)
            r.font.color.rgb = (C_INK if not dark else C_LIGHT_TEXT)
    return table_shape


# ==============================================================================
# SLIDE 1: COVER — NOMAD HORIZON CINEMATIC
# ==============================================================================
s1 = prs.slides.add_slide(BLANK)
set_bg(s1, C_DARK_BG)
# Right side full-height editorial Kolsai Lake photo
kolsai = PHOTOS / "photo-1464822759023-fed622ff2c3b.jpg"
if kolsai.exists():
    s1.shapes.add_picture(str(kolsai), Inches(7.35), Inches(0), height=Inches(7.5))
# Subtle left overlay panel so text pops cleanly
add_rect(s1, 0, 0, 7.65, 7.5, C_DARK_BG)
add_rect(s1, 7.65, 0, 0.08, 7.5, C_GOLD)
add_rect(s1, 0, 0, 13.333, 0.1, C_TURQ)

add_pill(s1, 0.75, 0.72, 3.6, 0.36, "ИТОГОВАЯ ЗАЩИТА · 15 НЕДЕЛЬ", C_DARK_CARD, C_TURQ_LIGHT, size=10.5)
add_text(s1, 0.75, 1.45, 6.6, 1.0, "SaparTravel", size=50, color=C_WHITE, bold=True)
add_text(s1, 0.75, 2.38, 6.5, 0.7, "Nomad Horizon · 3D + Gemini AI", size=24, color=C_GOLD_LIGHT, italic=True, font_name=FONT_SERIF)
add_text(s1, 0.75, 3.25, 6.4, 1.15,
         "Информационная система поиска, бронирования и тестовой оплаты туров с интерактивным 3D-глобусом, мультиязычностью (ru / kk / en) и ИИ-консультантом на Google Gemini API.",
         size=14.5, color=C_LIGHT_TEXT, line_spacing=1.32)

# Stack pills
stack = ["React 19 + Three.js", "FastAPI + SQLAlchemy", "PostgreSQL 17 / Neon", "Google Gemini API", "Render + GitHub Actions"]
for i, label in enumerate(stack):
    col = i % 2
    row = i // 2
    add_pill(s1, 0.75 + col * 3.1, 4.65 + row * 0.48, 2.95, 0.36, label, C_DARK_CARD, C_LIGHT_TEXT, size=10.5)

add_rect(s1, 0.75, 6.32, 6.3, 0.02, C_DARK_BORDER)
add_text(s1, 0.75, 6.46, 6.4, 0.7,
         "Живой стенд:  https://sapartravel.onrender.com\nРепозиторий:  github.com/Akira-vs96/SaparTravel  ·  Ноябрь 2026",
         size=11.5, color=C_TURQ_LIGHT, bold=True)
add_notes(s1, "Приветствие комиссии (30 сек). Представляем сквозной проект SaparTravel — современную платформу поиска и бронирования туров с 3D-визуализацией Nomad Horizon и ИИ-подбором на Google Gemini API. Проект развёрнут в открытом доступе на Render + Neon и сопровождается полным портфолио из 15 PM-артефактов.")


# ==============================================================================
# SLIDE 2: ПРОБЛЕМА И БИЗНЕС-КОНТЕКСТ (1 МИН · ЛЗ 1–3)
# ==============================================================================
s2 = prs.slides.add_slide(BLANK)
set_bg(s2, C_SAND_BG)
add_header(s2, "ЛЗ 1–3 · Инициация и бизнес-кейс", "Проблема в цифрах и выбор модели поставки", 2, "1 мин")

add_kpi_card(s2, 0.65, 1.45, 2.85, 1.55, "Ручная нагрузка", "22 ч/нед",
             "Потери на ручной подбор, проверку мест и переписку", accent=C_TERRA)
add_kpi_card(s2, 3.70, 1.45, 2.85, 1.55, "Каталог туров", "24 страны",
             "Реалистичные цены в KZT от 249 000 до 1 290 000 ₸", accent=C_TEAL)
add_kpi_card(s2, 6.75, 1.45, 2.85, 1.55, "Модель поставки", "Гибрид",
             "ADR-001: фиксированные вехи + недельные итерации", accent=C_GOLD)
add_kpi_card(s2, 9.80, 1.45, 2.88, 1.55, "Горизонт TCO", "3 года",
             "Согласован до расчёта; учтены миграция и поддержка", accent=C_TURQ)

# Left box: Scope In / Out
add_rect(s2, 0.65, 3.25, 5.9, 3.5, C_WHITE, C_LINE, rounded=True)
add_text(s2, 0.9, 3.42, 5.4, 0.36, "Границы проекта (Устав · ЛЗ 3)", size=15, color=C_TEAL, bold=True)
add_text(s2, 0.9, 3.86, 5.4, 1.3,
         "ВХОДИТ В СКОУП:\n• Каталог 24 направлений, фильтры, сравнение и избранное\n• Серверный расчёт цены в KZT, конкурентный резерв мест\n• Тестовая оплата, отмена, расчёт возврата, роли (турист/поставщик/админ)\n• ИИ-консультант на Google Gemini API и мультиязычность ru / kk / en",
         size=11.5, color=C_INK, line_spacing=1.25)
add_rect(s2, 0.9, 5.36, 5.4, 0.015, C_LINE)
add_text(s2, 0.9, 5.50, 5.4, 1.1,
         "НЕ ВХОДИТ (зафиксировано в Уставе и SoW):\n• Реальный банковский эквайринг и списание реальных денег\n• Интеграция с авиакомпаниями GDS и визовыми центрами\n• Круглосуточный колл-центр после завершения семестра",
         size=11.5, color=C_MUTED, line_spacing=1.25)

# Right box: Delivery Model ADR-001
add_rect(s2, 6.80, 3.25, 5.88, 3.5, C_WHITE, C_LINE, rounded=True)
add_text(s2, 7.05, 3.42, 5.4, 0.36, "Почему гибридная модель (ADR-001 · ЛЗ 2)", size=15, color=C_TEAL, bold=True)
add_styled_table(s2, 7.05, 3.92, 5.38, 2.55,
                 ["Критерий", "Выбор для SaparTravel"],
                 [
                     ["Срок и вехи", "Фиксированные (РК1, РК2, Защита)"],
                     ["Объём функций", "Гибкий — управляется бэклогом MVP"],
                     ["Ритм поставки", "Короткие ветки ≤ 3 дня + CI/CD"],
                     ["Отвергнуто", "Чистый Waterfall (поздний риск) и чистый Scrum без вех"],
                 ],
                 col_widths=[1.85, 3.53])
add_notes(s2, "Минута 1: Озвучиваем проблему в цифрах — ручной подбор и сверка мест съедают до 22 ч/нед. Сразу показываем чёткие границы (что входит и что не входит — реального эквайринга нет) и обоснование гибридной модели из ADR-001.")


# ==============================================================================
# SLIDE 3: АРХИТЕКТУРА И ПРОДУКТ NOMAD HORIZON 3D
# ==============================================================================
s3 = prs.slides.add_slide(BLANK)
set_bg(s3, C_SAND_BG)
add_header(s3, "Архитектура и UI/UX · Nomad Horizon", "Модульный монолит + 3D-интерфейс + Google Gemini API", 3, "1 мин")

# Architecture layers visual blocks
layers = [
    ("FRONTEND · NOMAD HORIZON", C_TEAL,
     "• React 19 + Router 7 + Vite 8\n• Three.js: 3D-глобус с дугами из Алматы + 3D-рельеф Тянь-Шаня\n• Светлая / Тёмная тема (Light/Dark)\n• Отображение цен: ₸ KZT / $ USD / € EUR\n• Плавающая панель сравнения (до 3 туров)\n• 3 языка: Русский, Қазақша, English"),
    ("BACKEND · FASTAPI + WORKER", C_GOLD,
     "• FastAPI + SQLAlchemy 2 + Alembic (7 миграций)\n• Серверный расчёт цены в KZT (клиент не задаёт итог)\n• Конкурентное бронирование с блокировкой мест\n• Тестовый платёжный адаптер и политика возвратов\n• Фоновый Worker: авто-снятие истёкших резервов\n• Ролевой доступ: traveler / vendor / admin"),
    ("ДАННЫЕ, ИИ И ОБЛАКО", C_TERRA,
     "• PostgreSQL 17 на Neon Free (транзакции и снимки)\n• Google Gemini API (gemini-3.5-flash-lite) — без Ollama\n• Ключ Gemini только на сервере, не попадает в бандл\n• Единый Docker-образ на Render Free (Франкфурт)\n• Автодеплой через GitHub Actions после зелёного CI\n• 24 обновлённых фото направлений локально в /photos"),
]
for idx, (heading, color, body) in enumerate(layers):
    x = 0.65 + idx * 4.10
    add_rect(s3, x, 1.48, 3.85, 4.15, C_WHITE, C_LINE, rounded=True)
    add_rect(s3, x, 1.48, 3.85, 0.52, color, rounded=False)
    add_text(s3, x + 0.16, 1.56, 3.55, 0.36, heading, size=11.5, color=C_WHITE, bold=True)
    add_text(s3, x + 0.18, 2.15, 3.5, 3.35, body, size=11.5, color=C_INK, line_spacing=1.32)

# Bottom architecture strip
add_rect(s3, 0.65, 5.88, 12.03, 0.95, C_DARK_BG, rounded=True)
add_text(s3, 0.92, 6.02, 11.5, 0.68,
         "КЛЮЧЕВОЙ ПРИНЦИП НАДЁЖНОСТИ:  ИИ-консультант Gemini отвечает только за понимание языка и подбор фильтров. Все цены в KZT, остатки мест, скидки по промокоду SAPAR10 и возвраты рассчитываются строго детерминированно на сервере FastAPI + PostgreSQL.",
         size=12, color=C_LIGHT_TEXT, bold=False, line_spacing=1.25)
add_notes(s3, "Показываем архитектуру: модульный монолит выбран осознанно (без лишней сложности микросервисов для команды из 4 человек). Подчёркиваем, что 3D-сцены имеют fallback, а ИИ не трогает деньги и остатки мест — всё проверяет PostgreSQL.")


# ==============================================================================
# SLIDE 4: ЖИВАЯ ДЕМОНСТРАЦИЯ (4 МИН · ЛЗ 15)
# ==============================================================================
s4 = prs.slides.add_slide(BLANK)
set_bg(s4, C_DARK_BG)
add_header(s4, "ЛЗ 15 · Сквозной сценарий пользователя", "Живая демонстрация: 4 минуты сквозного пути", 4, "4 мин", dark=True)

# 4 destination photo cards on top
demo_photos = [
    ("photo-1464822759023-fed622ff2c3b.jpg", "Казахстан · Кольсай", "от 249 000 ₸ · 4 дн."),
    ("photo-1565008576549-57569a49371d.jpg", "Грузия · Кахетия", "от 395 000 ₸ · 4 дн."),
    ("photo-1528360983277-13d401cdc186.jpg", "Япония · Киото", "от 980 000 ₸ · 5 дн."),
    ("photo-1570939274717-7eda259b50ed.jpg", "Турция · Каппадокия", "от 525 000 ₸ · 4 дн."),
]
for idx, (fname, title_txt, sub_txt) in enumerate(demo_photos):
    x = 0.65 + idx * 3.07
    add_rect(s4, x, 1.42, 2.86, 2.38, C_DARK_CARD, C_DARK_BORDER, rounded=True)
    img_path = PHOTOS / fname
    if img_path.exists():
        s4.shapes.add_picture(str(img_path), Inches(x + 0.08), Inches(1.50), width=Inches(2.70), height=Inches(1.52))
    add_text(s4, x + 0.14, 3.08, 2.6, 0.30, title_txt, size=12, color=C_WHITE, bold=True)
    add_text(s4, x + 0.14, 3.38, 2.6, 0.30, sub_txt, size=10.5, color=C_GOLD_LIGHT, bold=True)

# 5-step live demo walkthrough
steps = [
    ("01 · 3D-Глобус и UI", "Вращаем 3D-глобус Алматы, переключаем Light/Dark, язык (RU/ҚАЗ/EN) и валюту (KZT/USD/EUR)."),
    ("02 · ИИ Gemini /assistant", "Вводим: «Нас двое, хотим горы по Казахстану до 500 000 ₸» → видим фильтры и карточки."),
    ("03 · Сравнение туров", "Добавляем 2 тура в плавающую панель сравнения → сравниваем цены, даты и длительность."),
    ("04 · Бронь и оплата", "Выбираем выезд, услуги, промокод SAPAR10 → тестовая карта → подтверждение и история."),
    ("05 · Запасной план", "При сбое сети: локальный docker compose (localhost:5173) или резервное видео (demo.md)."),
]
for idx, (st_title, st_body) in enumerate(steps):
    x = 0.65 + idx * 2.45
    add_rect(s4, x, 4.08, 2.28, 2.68, C_DARK_CARD, C_DARK_BORDER, rounded=True)
    add_rect(s4, x, 4.08, 2.28, 0.08, C_TURQ if idx % 2 == 0 else C_GOLD)
    add_text(s4, x + 0.14, 4.28, 2.0, 0.45, st_title, size=11.5, color=C_TURQ_LIGHT if idx % 2 == 0 else C_GOLD_LIGHT, bold=True)
    add_text(s4, x + 0.14, 4.80, 2.0, 1.82, st_body, size=10.5, color=C_LIGHT_TEXT, line_spacing=1.28)
add_notes(s4, "Минуты 2–5 (4 минуты): Переключаемся в браузер на https://sapartravel.onrender.com и проходим ровно эти 4 живых шага: 3D-глобус + тема/валюта, ИИ-консультант Gemini, сравнение, бронирование и тестовая оплата. Если интернет подведёт — заранее готов локальный стенд и запись видео.")


# ==============================================================================
# SLIDE 5: ЭКОНОМИКА, TCO И ЮНИТ-ЭКОНОМИКА (2 МИН · ЛЗ 3, 8)
# ==============================================================================
s5 = prs.slides.add_slide(BLANK)
set_bg(s5, C_SAND_BG)
add_header(s5, "ЛЗ 3, ЛЗ 8 · Финансовая модель и FinOps", "Экономика проекта: TCO, чувствительность и хостинг", 5, "2 мин")

add_kpi_card(s5, 0.65, 1.42, 2.85, 1.48, "Разработка и запуск", "9,32 млн ₸",
             "Разработка + миграция + обучение + вывод старого", accent=C_TEAL)
add_kpi_card(s5, 3.70, 1.42, 2.85, 1.48, "OPEX поддержки", "269 тыс. ₸/мес",
             "Поддержка 224 тыс. + продвижение 45 тыс. ₸", accent=C_GOLD)
add_kpi_card(s5, 6.75, 1.42, 2.85, 1.48, "Учебный прод-стенд", "0 ₸/мес",
             "Render Free + Neon Free + Gemini Free Tier", accent=C_TURQ)
add_kpi_card(s5, 9.80, 1.42, 2.88, 1.48, "Курс расчёта (НБ РК)", "447,94 ₸/$",
             "Зафиксирован 23.10.2026 (архив XML в ЛЗ 8)", accent=C_TERRA)

# Hosting comparison table (3 options)
add_text(s5, 0.65, 3.10, 6.4, 0.34, "Сравнение 3 вариантов размещения на 3 года (ЛЗ 8)", size=14, color=C_TEAL, bold=True)
add_styled_table(s5, 0.65, 3.48, 6.65, 2.25,
                 ["Вариант размещения", "Стоимость / 3 года", "Ключевой фактор выбора"],
                 [
                     ["Render Free + Neon Free (демо)", "0 ₸ (бесплатный тариф)", "Оптимально для учебного MVP и защиты"],
                     ["Облако DigitalOcean (калькулятор)", "≈ 1,18 млн ₸ ($2 628)", "Предсказуемый биллинг, но вне РК"],
                     ["Сервер заказчика / локальный РК", "≈ 0,85 млн ₸ (OPEX)", "Выполняет локализацию ПДн РК (adilet.zan.kz)"],
                 ],
                 col_widths=[2.35, 1.85, 2.45])

# Sensitivity analysis box
add_rect(s5, 7.55, 3.12, 5.13, 3.68, C_WHITE, C_LINE, rounded=True)
add_text(s5, 7.80, 3.28, 4.65, 0.36, "Анализ чувствительности и FinOps", size=14, color=C_TEAL, bold=True)
add_text(s5, 7.80, 3.74, 4.65, 2.9,
         "• Базовый сценарий: экономия 22 ч/нед + рост конверсии заявок окупает вложения в горизонте 3 лет.\n\n"
         "• Стресс-тест (+30% затрат / −50% эффекта): проект выходит за пределы 3-летней окупаемости — зафиксировано честно в ЛЗ 3.\n\n"
         "• Cost of Delay: каждый месяц задержки запуска стоит организации недополученную экономию и потерю сезонных заявок — используется в переговорах ЛЗ 14.\n\n"
         "• Все формулы сохранены в finmodel.ods и XLSX ЛЗ 8; итоги проверены скриптом.",
         size=11, color=C_INK, line_spacing=1.26)

add_text(s5, 0.65, 5.95, 6.65, 0.85,
         "Управленческий вывод: для коммерческого запуска в РК решающий критерий — не минимальная цена облака, а соблюдение Закона РК о локализации персональных данных.",
         size=11.5, color=C_TERRA, bold=True)
add_notes(s5, "Минуты 6–7 (2 минуты): Разбираем деньги. Все исходные цифры подтверждены источниками (НБ РК, калькулятор DigitalOcean). Показываем, что учли миграцию, обучение и 3-летнюю поддержку, а не только разработку. Отдельно акцентируем анализ чувствительности и требование локализации ПДн в РК.")


# ==============================================================================
# SLIDE 6: ПЛАНИРОВАНИЕ, WBS, CAPACITY И НФТ (ЛЗ 4–5)
# ==============================================================================
s6 = prs.slides.add_slide(BLANK)
set_bg(s6, C_SAND_BG)
add_header(s6, "ЛЗ 4–5 · Требования, декомпозиция и ресурсы", "WBS, реальная capacity, 18 НФТ и 3 инкремента", 6, "1 мин")

# Capacity funnel card
add_rect(s6, 0.65, 1.45, 5.75, 2.55, C_WHITE, C_LINE, rounded=True)
add_text(s6, 0.90, 1.62, 5.2, 0.34, "Честный расчёт Capacity команды (4 чел. × 12 нед.)", size=13.5, color=C_TEAL, bold=True)
add_styled_table(s6, 0.90, 2.04, 5.25, 1.75,
                 ["Статья расчёта", "Часы", "Комментарий"],
                 [
                     ["Номинал (4 × 12 × 6 ч)", "288 ч", "Учебная нагрузка"],
                     ["Минус сессия и РК", "−48 ч", "Календарные реалии"],
                     ["Минус резерв (15%)", "−36 ч", "Буфер неопределённости"],
                     ["Реальная Capacity", "204 ч", "После EMV — 162 ч"],
                 ],
                 col_widths=[2.25, 0.85, 2.15])

# NFR summary card
add_rect(s6, 6.65, 1.45, 6.03, 2.55, C_WHITE, C_LINE, rounded=True)
add_text(s6, 6.90, 1.62, 5.5, 0.34, "18 измеримых НФТ (ЛЗ 4) — проверено автотестами", size=13.5, color=C_TEAL, bold=True)
add_text(s6, 6.90, 2.04, 5.55, 1.85,
         "• Производительность: p95 каталога < 1 000 мс при нагрузке (k6)\n"
         "• Целостность мест: 0 овербукингов при параллельной броне (PostgreSQL lock)\n"
         "• Безопасность: Argon2 хэши, JWT, rate-limit, Trivy + gitleaks в CI\n"
         "• Доступность и локализация: ru / kk / en, адаптивность 360/768/1440px\n"
         "• Восстановление: скрипты backup/restore БД и проверка RPO/RTO",
         size=11, color=C_INK, line_spacing=1.30)

# 3 Increments roadmap
increments = [
    ("ИНКРЕМЕНТ 1 · НЕД. 1–5", C_TEAL, "Ядро каталога и роли",
     "Устав, Story Map, 24 направления, поиск/фильтры, роли (турист/поставщик/админ), ru/kk/en."),
    ("ИНКРЕМЕНТ 2 · НЕД. 6–10", C_GOLD, "Коммерция, CI/CD и облако",
     "Серверный расчёт KZT, резерв мест, тестовая оплата, возвраты, CI/CD + Render + Neon."),
    ("ИНКРЕМЕНТ 3 · НЕД. 11–15", C_TERRA, "3D UI, Gemini AI и защита",
     "Nomad Horizon 3D (глобус + горы), Gemini /assistant, 24 фото, реальные цены, UAT и портфолио."),
]
for idx, (tag, color, ttl, desc) in enumerate(increments):
    x = 0.65 + idx * 4.10
    add_rect(s6, x, 4.25, 3.85, 2.52, C_WHITE, C_LINE, rounded=True)
    add_pill(s6, x + 0.18, 4.44, 2.45, 0.30, tag, color, C_WHITE, size=9.5)
    add_text(s6, x + 0.18, 4.86, 3.5, 0.38, ttl, size=14, color=C_INK, bold=True)
    add_text(s6, x + 0.18, 5.30, 3.5, 1.32, desc, size=11, color=C_MUTED, line_spacing=1.28)
add_notes(s6, "Коротко показываем дисциплину планирования: мы не брали 350 часов при capacity 204 часа, заложили миграцию/обучение в WBS и сразу проверили 18 измеримых НФТ.")


# ==============================================================================
# SLIDE 7: ВЕРОЯТНОСТНЫЙ ПРОГНОЗ СРОКОВ (МОНТЕ-КАРЛО · ЛЗ 6)
# ==============================================================================
s7 = prs.slides.add_slide(BLANK)
set_bg(s7, C_SAND_BG)
add_header(s7, "ЛЗ 6 · Вероятностная оценка сроков", "Симуляция Монте-Карло: 10 000 прогонов (P50 / P85)", 7, "1 мин")

# Embed real Monte Carlo figures
hist_img = FIGURES / "lab-6-monte-carlo-hist.png"
cdf_img = FIGURES / "lab-6-monte-carlo-cdf.png"
add_rect(s7, 0.65, 1.45, 5.85, 3.95, C_WHITE, C_LINE, rounded=True)
if hist_img.exists():
    s7.shapes.add_picture(str(hist_img), Inches(0.82), Inches(1.58), width=Inches(5.5), height=Inches(3.68))
add_rect(s7, 6.80, 1.45, 5.88, 3.95, C_WHITE, C_LINE, rounded=True)
if cdf_img.exists():
    s7.shapes.add_picture(str(cdf_img), Inches(6.97), Inches(1.58), width=Inches(5.52), height=Inches(3.68))

# Bottom insight cards
add_kpi_card(s7, 0.65, 5.58, 3.85, 1.28, "Воспроизводимость", "10 000 прогонов",
             "Зерно rng(42), реальный throughput, нули сохранены", accent=C_TEAL)
add_kpi_card(s7, 4.74, 5.58, 3.85, 1.28, "Расхождение со Story Points", "Оптимизм",
             "Детерминизм игнорирует недели сессии и болезни", accent=C_TERRA)
add_kpi_card(s7, 8.83, 5.58, 3.85, 1.28, "Решение для заказчика", "P50 / P85",
             "Коммуникация диапазоном + срез MVP + дата пересмотра", accent=C_GOLD)
add_notes(s7, "Показываем реальные графики симуляции Монте-Карло из notebooks/lab-6-monte-carlo.ipynb. Главное — мы не выбрасывали нулевые недели (сессия, болезни), поэтому P85 даёт честный буфер для разговора со спонсором.")


# ==============================================================================
# SLIDE 8: ПРОГНОЗ ПРОТИВ ФАКТА (1 МИН · ЛЗ 15)
# ==============================================================================
s8 = prs.slides.add_slide(BLANK)
set_bg(s8, C_SAND_BG)
add_header(s8, "ЛЗ 15 · Честная оценка результатов", "План против Факта: отклонения и управленческие причины", 8, "1 мин")

add_styled_table(s8, 0.65, 1.48, 12.03, 4.35,
                 ["Параметр", "План", "Факт на 30.11.2026", "Отклонение и причина"],
                 [
                     ["Сроки и релизы", "3 инкремента за 15 нед.", "Выполнены все 3 + публичный прод", "В графике; часть UI-улучшений перенесена в финальный спринт"],
                     ["Объём (Скоуп)", "Базовый каталог + брони", "Расширен: 3D-глобус, 3D-горы, Light/Dark, валюты, 24 фото", "Осознанное расширение UI/UX без срыва базового ядра"],
                     ["Ценообразование", "Стартовые демо-цены", "Обновлены до реалистичных KZT (миграция 0007)", "Исправлено после ревью — заниженные цены искажали сценарии"],
                     ["ИИ-движок (ЛЗ 12–13)", "Локальная Ollama / Qwen", "Полный переход на Google Gemini API", "Локальная 0.5B модель уступила правилам; Gemini дал exact match 1.000"],
                     ["CI/CD и качество", "Покрытие ≥ 50%, базовый CI", "242 теста pytest, Playwright 45 экранов, 0 уязвимостей", "Превышен план; 2 падения CI (Playwright и Alembic) пойманы и закрыты"],
                     ["Человеческие события", "Живые интервью и внешний UAT", "Подготовлены учебные симуляции (SIM) + лист сдачи", "Честно отделены в аудите (requires-human), без фиктивных подписей"],
                 ],
                 col_widths=[2.1, 2.35, 3.25, 4.33])

add_rect(s8, 0.65, 6.02, 12.03, 0.82, C_DARK_BG, rounded=True)
add_text(s8, 0.90, 6.16, 11.5, 0.55,
         "Принцип ЛЗ 15: отклонения не скрываются — осознанное изменение скоупа и отказ от неэффективной локальной модели в пользу Gemini API подтверждены записями ADR.",
         size=12, color=C_GOLD_LIGHT, bold=True)
add_notes(s8, "В этой таблице мы честно показываем не только успехи, но и реальные отклонения: переход с локальной модели на Gemini API, корректировку заниженных цен миграцией 0007 и честное разделение автоматизированных проверок и событий, требующих живого участия.")


# ==============================================================================
# SLIDE 9: МЕТРИКИ ПОТОКА И DORA (2 МИН · ЛЗ 9–10)
# ==============================================================================
s9 = prs.slides.add_slide(BLANK)
set_bg(s9, C_SAND_BG)
add_header(s9, "ЛЗ 9–10 · Поток и инженерная эффективность", "Метрики потока (2 спринта) и дашборд DORA по GitHub API", 9, "2 мин")

add_kpi_card(s9, 0.65, 1.45, 2.85, 1.50, "Задачи в трекере", "83 issues",
             "Снимок GitHub API от 30.11.2026", accent=C_TEAL)
add_kpi_card(s9, 3.70, 1.45, 2.85, 1.50, "Прогоны CI", "100+ runs",
             "Pytest + Alembic + Playwright + Ruff + Audit", accent=C_TURQ)
add_kpi_card(s9, 6.75, 1.45, 2.85, 1.50, "Развёртывания", "15+ deploys",
             "Автодеплой Render + Neon после зелёного CI", accent=C_GOLD)
add_kpi_card(s9, 9.80, 1.45, 2.88, 1.50, "Автотесты и ИБ", "242 pass",
             "0 high-уязвимостей npm audit, gitleaks clean", accent=C_TERRA)

# Left: Flow metrics (Lab 9)
add_rect(s9, 0.65, 3.22, 5.85, 3.55, C_WHITE, C_LINE, rounded=True)
add_text(s9, 0.90, 3.40, 5.3, 0.36, "Поток за 2 спринта (ЛЗ 9 · WIP-лимиты и CFD)", size=14, color=C_TEAL, bold=True)
add_text(s9, 0.90, 3.85, 5.35, 2.75,
         "• Политики доски: добавлены столбцы Ready и Blocked, заданы DoR / DoD и лимит WIP (≤ 2 задачи/чел., ≤ 3 в Review).\n\n"
         "• Узкое место по CFD: накопление задач в столбце Review.\n\n"
         "• Ровно одно действие ретроспективы: закрывать ожидающее ревью до взятия новой задачи.\n\n"
         "• Честный результат моделирования: хвост p85 времени цикла сократился, но среднее временно выросло — подтверждает, что нужно смотреть обе метрики и закон Литтла.",
         size=11.5, color=C_INK, line_spacing=1.26)

# Right: DORA & Release management (Lab 10)
add_rect(s9, 6.80, 3.22, 5.88, 3.55, C_WHITE, C_LINE, rounded=True)
add_text(s9, 7.05, 3.40, 5.35, 0.36, "DORA, релизный план и контроль отката (ЛЗ 10)", size=14, color=C_TEAL, bold=True)
add_styled_table(s9, 7.05, 3.88, 5.38, 2.65,
                 ["Метрика DORA", "Реальный показатель / практика"],
                 [
                     ["Deployment Frequency", "Автодеплой каждого проверенного коммита в main"],
                     ["Lead Time for Changes", "Короткие ветки, прогон CI ~3–4 мин, деплой ~2 мин"],
                     ["Change Failure Rate", "Playwright 45 экранов + Alembic блокируют битые релизы"],
                     ["MTTR и откат", "Чек-лист отката с единоличным правом решения (< 15 мин)"],
                 ],
                 col_widths=[2.05, 3.33])
add_notes(s9, "Минуты 10–11 (2 минуты): Показываем живые инженерные метрики из GitHub API. Обращаем внимание комиссии на реальный пример работы CI: сегодня автотесты Playwright и Alembic поймали 2 ошибки до того, как они попали на Render — это живое доказательство работы quality gates.")


# ==============================================================================
# SLIDE 10: РИСКИ, БЕЗОПАСНОСТЬ И ЭКСПЛУАТАЦИЯ (1 МИН · ЛЗ 7, 11)
# ==============================================================================
s10 = prs.slides.add_slide(BLANK)
set_bg(s10, C_SAND_BG)
add_header(s10, "ЛЗ 7, ЛЗ 11 · RAID, STRIDE, SRE и соответствие РК", "Топ-риски, кибербезопасность и готовность к эксплуатации", 10, "1 мин")

add_styled_table(s10, 0.65, 1.45, 7.35, 3.85,
                 ["Топ-риск (RAID)", "Триггер", "Мера в бэклоге"],
                 [
                     ["Овербукинг при пике", "2 брони на 1 место", "Транзакционная блокировка БД + тест concurrency"],
                     ["Утечка ключей/токенов", "Срабатывание gitleaks", "gitleaks в CI + ротация + ключ Gemini только в backend"],
                     ["Несовместимость БД", "Падение alembic check", "Проверка миграций PostgreSQL 17 на каждом push"],
                     ["Недоступность Gemini API", "HTTP 429 / 5xx", "Retry с backoff + fallback на обычный каталог"],
                     ["Персональные данные РК", "Сбор лишних полей", "Минимизация ПДн, политика /privacy, аудит доступа"],
                 ],
                 col_widths=[2.15, 1.90, 3.30])

# Right column: Security + SRE cards
add_rect(s10, 8.25, 1.45, 4.43, 2.50, C_WHITE, C_LINE, rounded=True)
add_text(s10, 8.48, 1.62, 4.0, 0.34, "Безопасность и EMV (ЛЗ 7)", size=13.5, color=C_TERRA, bold=True)
add_text(s10, 8.48, 2.02, 4.0, 1.80,
         "• 20 рисков из pre-mortem, персональные владельцы\n"
         "• EMV риск-резерв = 62 ч (отделён от управленческого)\n"
         "• Модель угроз STRIDE (OWASP Threat Dragon)\n"
         "• Сканеры Trivy + gitleaks + npm audit (0 high)",
         size=11, color=C_INK, line_spacing=1.32)

add_rect(s10, 8.25, 4.15, 4.43, 2.62, C_WHITE, C_LINE, rounded=True)
add_text(s10, 8.48, 4.32, 4.0, 0.34, "Качество, SLO и Postmortem (ЛЗ 11)", size=13.5, color=C_TEAL, bold=True)
add_text(s10, 8.48, 4.72, 4.0, 1.95,
         "• SLO привязаны к сценарию туриста (99% успешных заявок ≤ 2 с); SLA мягче SLO\n"
         "• Error budget ~3 ч/мес + правило заморозки фич\n"
         "• 10 сценариев UAT на языке заказчика\n"
         "• Безвинный Postmortem + Runbook восстановления",
         size=11, color=C_INK, line_spacing=1.28)

add_rect(s10, 0.65, 5.52, 7.35, 1.25, C_DARK_BG, rounded=True)
add_text(s10, 0.88, 5.68, 6.9, 0.95,
         "Соответствие законодательству РК и ИИ-governance:\nПользователь явно уведомлён, что на /assistant работает Google Gemini API; персональные и платёжные данные в LLM не отправляются; каталог работает независимо от ИИ.",
         size=11.5, color=C_LIGHT_TEXT, line_spacing=1.28)
add_notes(s10, "Минута 12: Подчёркиваем зрелый подход к рискам: не абстрактное 'мониторить', а наблюдаемые триггеры, EMV 62 часа, STRIDE, Trivy/gitleaks в CI и безвинный postmortem.")


# ==============================================================================
# SLIDE 11: ИИ-ФУНКЦИИ НА GOOGLE GEMINI API (1 МИН · ЛЗ 12–13)
# ==============================================================================
s11 = prs.slides.add_slide(BLANK)
set_bg(s11, C_DARK_BG)
add_header(s11, "ЛЗ 12–13 · ИИ в продукте и в работе PM (без Ollama)", "Google Gemini API: evals, токены и верификация", 11, "1 мин", dark=True)

# Left card: Lab 12 Travel Assistant
add_rect(s11, 0.65, 1.38, 5.88, 5.42, C_DARK_CARD, C_DARK_BORDER, rounded=True)
add_pill(s11, 0.90, 1.56, 3.85, 0.34, "ЛЗ 12 · ИИ-ПОДБОР ТУРОВ (/assistant)", C_TEAL, C_WHITE, size=9.5)
add_text(s11, 0.90, 2.02, 5.4, 0.36, "Gemini 3.5 Flash Lite + серверные правила", size=14, color=C_GOLD_LIGHT, bold=True)
add_text(s11, 0.90, 2.46, 5.4, 4.18,
         "• Задача: перевод живого запроса туриста в строгие фильтры (бюджет, даты, категория, страна, число людей).\n\n"
         "• Eval-набор: 34 запроса (12 сложных многоходовых), temperature=0, seed=42, сырые ответы сохранены.\n\n"
         "• Качество (синтетический dry run):\n"
         "   — Zero-shot + правила: Exact Match 1.000 (Macro F1 1.000)\n"
         "   — Few-shot + правила: Exact Match 0.971 (Macro F1 0.995)\n\n"
         "• Экономика токенов: ~1 184 in + 106 out → $6.19 / 10 000 запросов ($61.93 / 100k). Точка равенства с self-hosted GPU ($64/мес) — ~103 000 запросов/мес.\n\n"
         "• Решение (ADR-006): ограниченный пилот на Gemini API, без Ollama.",
         size=10.5, color=C_LIGHT_TEXT, line_spacing=1.18)

# Right card: Lab 13 PM Assistant
add_rect(s11, 6.80, 1.38, 5.88, 5.42, C_DARK_CARD, C_DARK_BORDER, rounded=True)
add_pill(s11, 7.05, 1.56, 4.05, 0.34, "ЛЗ 13 · ИИ-АССИСТЕНТ PM (GitHub Actions)", C_TERRA, C_WHITE, size=9.5)
add_text(s11, 7.05, 2.02, 5.4, 0.36, "Автоматический черновик недельного статуса", size=14, color=C_TURQ_LIGHT, bold=True)
add_text(s11, 7.05, 2.46, 5.4, 4.18,
         "• Архитектурное правило: ВСЕ цифры (issues, CI, deployments) считает Python-скрипт; Gemini только формулирует текст по словарю фактов.\n\n"
         "• Запуск по расписанию: GitHub Actions cron (каждую пятницу), черновик никогда не отправляется автоматически.\n\n"
         "• Итерации промпта и журнал ошибок:\n"
         "   — Версия 1: 4/23 (17,4%) смысловых ошибок (CI vs deployments)\n"
         "   — Версия 6: 0/26 смысловых ошибок после привязки к source_keys\n\n"
         "• Честный вывод по окупаемости: чистая экономия времени за один семестр не доказана (учтено время разработки и верификации) — главная польза в регулярности отчётов.",
         size=10.5, color=C_LIGHT_TEXT, line_spacing=1.18)
add_notes(s11, "Минута 13: Объясняем, почему полностью отказались от локальной Ollama/Qwen и перешли на Google Gemini API. Показываем реальные замеры токенов, точку перелома self-host (~103 тыс. запросов/мес) и честный журнал ошибок ЛЗ 13 (снижение с 17,4% до 0/26).")


# ==============================================================================
# SLIDE 12: ИЗВЛЕЧЁННЫЕ УРОКИ И ПОРТФОЛИО 15 АРТЕФАКТОВ (2 МИН · ЛЗ 14–15)
# ==============================================================================
s12 = prs.slides.add_slide(BLANK)
set_bg(s12, C_SAND_BG)
add_header(s12, "ЛЗ 14–15 · Итоги, портфолио и передача", "Извлечённые уроки и полный комплект 15 артефактов", 12, "2 мин")

# Left: Lessons learned table
add_text(s12, 0.65, 1.38, 6.8, 0.34, "Ключевые извлечённые уроки (изменение поведения)", size=14, color=C_TEAL, bold=True)
add_styled_table(s12, 0.65, 1.76, 7.15, 3.65,
                 ["Что произошло", "Что поняли", "Что делаем иначе"],
                 [
                     ["ИИ-модель путала CI и deployments", "Одной проверки чисел мало — важна семантика", "Привязка каждого факта к source_keys + ручная сверка"],
                     ["Playwright упал после редизайна UI", "Визуальные изменения ломают селекторы", "E2E по 45 экранам и 3 локалям в каждом CI"],
                     ["Alembic упал на down_revision", "Нужно проверять цепочку миграций локально", "Запуск alembic heads перед каждым коммитом"],
                     ["Заниженные демо-цены в каталоге", "Нереалистичные данные портят демо и поиск", "Ценовая миграция 0007 + проверка фильтров"],
                 ],
                 col_widths=[2.15, 2.30, 2.70])

# Right: 15-artifact portfolio summary
add_rect(s12, 8.05, 1.42, 4.63, 4.0, C_DARK_BG, rounded=True)
add_text(s12, 8.30, 1.62, 4.15, 0.36, "ИТОГОВОЕ ПОРТФОЛИО: 15/15 ЛЗ", size=14, color=C_GOLD_LIGHT, bold=True)
add_text(s12, 8.30, 2.08, 4.15, 3.15,
         "✓  ЛЗ 1–3: Рынок, ADR-001, Бизнес-кейс, TCO/ROI, Устав\n"
         "✓  ЛЗ 4–5: Story Map, 18 НФТ, WBS, RACI, Capacity\n"
         "✓  ЛЗ 6–7: Монте-Карло, RAID, STRIDE, Trivy/gitleaks\n"
         "✓  ЛЗ 8–9: SoW, SLA/SLO, Бюджет, 2 спринта + CFD\n"
         "✓  ЛЗ 10–11: CI/CD, DORA, UAT, Postmortem, Runbook\n"
         "✓  ЛЗ 12–13: Gemini API Evals + PM-ассистент\n"
         "✓  ЛЗ 14–15: WSJF (WIP=3), Дашборд, Защита и CV\n\n"
         "Покрытие методички: 275 / 275 шагов (practice --check)",
         size=10.8, color=C_LIGHT_TEXT, line_spacing=1.32)

# Bottom callout bar
add_rect(s12, 0.65, 5.65, 12.03, 1.15, C_TEAL, rounded=True)
add_text(s12, 0.95, 5.82, 8.3, 0.82,
         "Спасибо за внимание! Готовы к вопросам комиссии.\nСтенд: https://sapartravel.onrender.com  ·  GitHub: Akira-vs96/SaparTravel",
         size=12.5, color=C_WHITE, bold=True, line_spacing=1.38)
add_pill(s12, 9.55, 6.00, 2.85, 0.44, "275/275 · 15 ЛЗ · LIVE", C_GOLD, C_DARK_BG, size=11.5)
add_notes(s12, "Минуты 14–15 (2 минуты): Подводим итог 4 конкретными уроками, которые реально изменили наш процесс, показываем готовность всех 15 артефактов портфолио и открываем сессию вопросов.")

OUT_PPTX.parent.mkdir(parents=True, exist_ok=True)
prs.save(str(OUT_PPTX))
print(f"Saved presentation: {OUT_PPTX} ({OUT_PPTX.stat().st_size // 1024} KB, {len(prs.slides)} slides)")
