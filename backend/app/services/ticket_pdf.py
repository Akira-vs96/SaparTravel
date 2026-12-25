"""Luxury Celestial Tian Shan PDF E-Ticket / Travel Voucher generator (ru / kk / en)."""
from hashlib import sha256
from pathlib import Path

from fpdf import FPDF
from fpdf.enums import XPos, YPos

FONTS_DIR = Path(__file__).resolve().parents[1] / "assets" / "fonts"

LABELS = {
    "ru": {
        "eyebrow": "ЭЛЕКТРОННЫЙ БИЛЕТ · TRAVEL VOUCHER",
        "status_confirmed": "ПОДТВЕРЖДЕНО И ОПЛАЧЕНО",
        "status_completed": "ПОЕЗДКА ЗАВЕРШЕНА",
        "reference": "КОД БРОНИРОВАНИЯ",
        "destination": "НАПРАВЛЕНИЕ",
        "dates": "ДАТЫ ПОЕЗДКИ",
        "travelers": "ПУТЕШЕСТВЕННИКОВ",
        "contact": "КОНТАКТНОЕ ЛИЦО",
        "participants": "УЧАСТНИКИ ПОЕЗДКИ",
        "breakdown": "ДЕТАЛИЗАЦИЯ ОПЛАТЫ (KZT)",
        "item": "Позиция",
        "qty": "Кол-во",
        "amount": "Сумма",
        "discount": "Скидка по промокоду",
        "total": "ИТОГО ОПЛАЧЕНО",
        "verify": "КОД ВЕРИФИКАЦИИ",
        "verify_hint": "Предъявите ваучер гиду при посадке",
        "notice": "Демонстрационный ваучер SaparTravel (тестовая оплата). Реальные средства не списываются.",
        "footer": "SaparTravel · Celestial Tian Shan · sapartravel.onrender.com",
    },
    "kk": {
        "eyebrow": "ЭЛЕКТРОНДЫҚ БИЛЕТ · TRAVEL VOUCHER",
        "status_confirmed": "РАСТАЛҒАН ЖӘНЕ ТӨЛЕНГЕН",
        "status_completed": "САПАР АЯҚТАЛДЫ",
        "reference": "БРОНДАУ КОДЫ",
        "destination": "БАҒЫТ",
        "dates": "САПАР КҮНДЕРІ",
        "travelers": "САЯХАТШЫЛАР",
        "contact": "БАЙЛАНЫС ТҰЛҒАСЫ",
        "participants": "ҚАТЫСУШЫЛАР ТІЗІМІ",
        "breakdown": "ТӨЛЕМ ДЕТАЛИЗАЦИЯСЫ (KZT)",
        "item": "Қызмет",
        "qty": "Саны",
        "amount": "Сомасы",
        "discount": "Промокод жеңілдігі",
        "total": "БАРЛЫҒЫ ТӨЛЕНДІ",
        "verify": "ТЕКСЕРУ КОДЫ",
        "verify_hint": "Отырғызу кезінде гидке көрсетіңіз",
        "notice": "SaparTravel демонстрациялық ваучері (сынақ төлемі). Нақты қаражат алынбайды.",
        "footer": "SaparTravel · Celestial Tian Shan · sapartravel.onrender.com",
    },
    "en": {
        "eyebrow": "ELECTRONIC BOARDING PASS · TRAVEL VOUCHER",
        "status_confirmed": "CONFIRMED & PAID",
        "status_completed": "TRIP COMPLETED",
        "reference": "BOOKING REFERENCE",
        "destination": "DESTINATION",
        "dates": "TRAVEL DATES",
        "travelers": "TRAVELERS",
        "contact": "LEAD CONTACT",
        "participants": "PASSENGER MANIFEST",
        "breakdown": "PAYMENT BREAKDOWN (KZT)",
        "item": "Description",
        "qty": "Qty",
        "amount": "Amount",
        "discount": "Promo discount",
        "total": "TOTAL PAID",
        "verify": "VERIFICATION MATRIX",
        "verify_hint": "Present this voucher to your guide at check-in",
        "notice": "SaparTravel demonstration voucher (test payment). No real funds are charged.",
        "footer": "SaparTravel · Celestial Tian Shan · sapartravel.onrender.com",
    },
}


def _fmt_money(value, currency="KZT") -> str:
    amount = float(value or 0)
    formatted = f"{amount:,.0f}".replace(",", " ") if amount.is_integer() else f"{amount:,.2f}".replace(",", " ")
    return f"{formatted} ₸" if currency == "KZT" else f"{formatted} {currency}"


def _draw_qr_matrix(pdf: FPDF, seed_text: str, x: float, y: float, size: float = 28.0) -> None:
    """Draw a deterministic crisp 11x11 QR-inspired verification matrix from booking reference."""
    digest = sha256(seed_text.encode("utf-8")).digest()
    cells = 11
    cell = size / cells
    # Background white box with crisp sky border
    pdf.set_fill_color(255, 255, 255)
    pdf.set_draw_color(226, 232, 240)
    pdf.rect(x - 2, y - 2, size + 4, size + 4, style="DF")

    pdf.set_fill_color(15, 41, 66)  # Midnight Navy
    for row in range(cells):
        for col in range(cells):
            # Finder squares in 3 corners
            in_tl = row < 3 and col < 3
            in_tr = row < 3 and col >= cells - 3
            in_bl = row >= cells - 3 and col < 3
            if in_tl or in_tr or in_bl:
                border = (row in (0, 2, cells - 3, cells - 1) or col in (0, 2, cells - 3, cells - 1))
                center = (row in (1, cells - 2) and col in (1, cells - 2))
                if border or center:
                    pdf.rect(x + col * cell, y + row * cell, cell * 0.92, cell * 0.92, style="F")
                continue
            bit_idx = (row * cells + col) % (len(digest) * 8)
            if (digest[bit_idx // 8] >> (bit_idx % 8)) & 1:
                pdf.rect(x + col * cell, y + row * cell, cell * 0.92, cell * 0.92, style="F")


def render_ticket_pdf(booking_data: dict, lang: str = "ru") -> bytes:
    """Render a polished A4 PDF travel voucher for a confirmed/completed booking."""
    loc = LABELS.get(lang, LABELS["ru"])
    exp = booking_data["experience"]
    ref = str(booking_data["reference"])
    currency = str(booking_data.get("currency") or "KZT")

    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=True, margin=16)
    pdf.add_page()

    pdf.add_font("DejaVu", "", str(FONTS_DIR / "DejaVuSans.ttf"))
    pdf.add_font("DejaVu", "B", str(FONTS_DIR / "DejaVuSans-Bold.ttf"))

    # 1. Midnight Navy Top Banner
    pdf.set_fill_color(15, 41, 66)
    pdf.rect(0, 0, 210, 48, style="F")
    # Glacier Sky + Champagne Gold accent stripe
    pdf.set_fill_color(2, 132, 199)
    pdf.rect(0, 48, 155, 2.2, style="F")
    pdf.set_fill_color(194, 130, 42)
    pdf.rect(155, 48, 55, 2.2, style="F")

    # Brand & Eyebrow
    pdf.set_xy(16, 11)
    pdf.set_text_color(125, 211, 252)
    pdf.set_font("DejaVu", "B", 8.5)
    pdf.cell(120, 5, loc["eyebrow"], new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.set_x(16)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("DejaVu", "B", 22)
    pdf.cell(120, 12, "sapartravel.", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # Status pill
    status_text = loc["status_completed"] if booking_data.get("status") == "completed" else loc["status_confirmed"]
    pdf.set_xy(16, 34)
    pdf.set_fill_color(2, 132, 199)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("DejaVu", "B", 8)
    pdf.cell(62, 6.5, f"  {status_text}", fill=True)

    # Reference block on right of header
    pdf.set_xy(130, 12)
    pdf.set_text_color(186, 230, 253)
    pdf.set_font("DejaVu", "B", 8)
    pdf.cell(64, 5, loc["reference"], align="R", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_x(130)
    pdf.set_text_color(253, 230, 138)
    pdf.set_font("DejaVu", "B", 16)
    pdf.cell(64, 10, ref, align="R", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # 2. Tour Title & Boarding Summary Card
    pdf.set_xy(16, 58)
    pdf.set_fill_color(248, 250, 252)
    pdf.set_draw_color(226, 232, 240)
    pdf.rect(16, 58, 178, 54, style="DF")

    pdf.set_xy(22, 63)
    pdf.set_text_color(2, 132, 199)
    pdf.set_font("DejaVu", "B", 8.5)
    pdf.cell(125, 5, f"{loc['destination']}: {str(exp.get('destination') or '').upper()}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.set_x(22)
    pdf.set_text_color(15, 23, 42)
    pdf.set_font("DejaVu", "B", 14)
    pdf.multi_cell(122, 7, str(exp.get("title") or ""))

    # Key facts grid inside card
    y_facts = 86
    pdf.set_xy(22, y_facts)
    pdf.set_text_color(71, 85, 105)
    pdf.set_font("DejaVu", "B", 7.5)
    pdf.cell(62, 4.5, loc["dates"])
    pdf.cell(60, 4.5, loc["travelers"], new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.set_x(22)
    pdf.set_text_color(15, 23, 42)
    pdf.set_font("DejaVu", "B", 10)
    dates_str = f"{booking_data.get('start_date', '')}  →  {booking_data.get('end_date', '')}"
    pdf.cell(62, 6, dates_str)
    pdf.cell(60, 6, str(booking_data.get("travelers_count", 1)), new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.set_xy(22, y_facts + 12)
    pdf.set_text_color(71, 85, 105)
    pdf.set_font("DejaVu", "B", 7.5)
    pdf.cell(122, 4.5, loc["contact"], new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_x(22)
    pdf.set_text_color(15, 23, 42)
    pdf.set_font("DejaVu", "", 9.5)
    contact = f"{booking_data.get('contact_name', '')} · {booking_data.get('contact_email', '')}"
    pdf.cell(122, 5.5, contact)

    # QR Matrix on right side of summary card
    _draw_qr_matrix(pdf, f"SAPARTRAVEL:{ref}:{booking_data.get('start_date', '')}", 158, 65, size=28)
    pdf.set_xy(150, 96)
    pdf.set_text_color(71, 85, 105)
    pdf.set_font("DejaVu", "B", 6.5)
    pdf.cell(42, 4, loc["verify"], align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_x(150)
    pdf.set_font("DejaVu", "", 6.5)
    pdf.multi_cell(42, 3.5, loc["verify_hint"], align="C")

    # Perforated tear-line visual
    pdf.set_draw_color(203, 213, 225)
    for dash_x in range(16, 192, 5):
        pdf.line(dash_x, 118, dash_x + 2.8, 118)

    # 3. Passenger Manifest
    y_cursor = 124
    pdf.set_xy(16, y_cursor)
    pdf.set_text_color(15, 41, 66)
    pdf.set_font("DejaVu", "B", 10)
    pdf.cell(178, 6, loc["participants"], new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    participants = booking_data.get("participants") or []
    pdf.set_font("DejaVu", "", 9.5)
    pdf.set_text_color(15, 23, 42)
    for idx, person in enumerate(participants, start=1):
        pdf.set_x(20)
        pdf.cell(170, 5.5, f"{idx}.  {person.get('name', '')}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # 4. Payment Breakdown Table
    pdf.ln(5)
    pdf.set_x(16)
    pdf.set_text_color(15, 41, 66)
    pdf.set_font("DejaVu", "B", 10)
    pdf.cell(178, 6, loc["breakdown"], new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(1.5)

    # Table Header
    pdf.set_x(16)
    pdf.set_fill_color(15, 41, 66)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("DejaVu", "B", 8.5)
    pdf.cell(112, 7.5, f"  {loc['item']}", fill=True)
    pdf.cell(22, 7.5, loc["qty"], align="C", fill=True)
    pdf.cell(44, 7.5, f"{loc['amount']}  ", align="R", fill=True, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # Table Rows
    pdf.set_font("DejaVu", "", 9.5)
    for row_idx, entry in enumerate(booking_data.get("items") or []):
        pdf.set_x(16)
        if row_idx % 2 == 0:
            pdf.set_fill_color(255, 255, 255)
        else:
            pdf.set_fill_color(248, 250, 252)
        pdf.set_text_color(15, 23, 42)
        item_name = str(entry.get("name") or "")[:60]
        pdf.cell(112, 7.5, f"  {item_name}", fill=True, border="B")
        pdf.cell(22, 7.5, str(entry.get("quantity", 1)), align="C", fill=True, border="B")
        pdf.cell(44, 7.5, f"{_fmt_money(entry.get('total_amount'), entry.get('currency', currency))}  ",
                 align="R", fill=True, border="B", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    discount = float(booking_data.get("discount_amount") or 0)
    if discount > 0:
        pdf.set_x(16)
        pdf.set_text_color(2, 132, 199)
        pdf.set_font("DejaVu", "B", 9)
        pdf.cell(134, 7, f"  {loc['discount']}", border="B")
        pdf.cell(44, 7, f"-{_fmt_money(discount, currency)}  ", align="R", border="B", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # Total Bar
    pdf.ln(3)
    pdf.set_x(16)
    pdf.set_fill_color(241, 245, 249)
    pdf.set_draw_color(15, 41, 66)
    pdf.set_text_color(15, 41, 66)
    pdf.set_font("DejaVu", "B", 11.5)
    pdf.cell(118, 10, f"  {loc['total']}", fill=True, border="TB")
    pdf.cell(60, 10, f"{_fmt_money(booking_data.get('total_amount'), currency)}  ", align="R", fill=True, border="TB", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # 5. Notice Box & Footer
    pdf.ln(8)
    pdf.set_x(16)
    pdf.set_fill_color(239, 246, 255)
    pdf.set_draw_color(186, 230, 253)
    pdf.set_text_color(3, 105, 161)
    pdf.set_font("DejaVu", "", 8.5)
    pdf.multi_cell(178, 6, f"  {loc['notice']}", fill=True, border=1)

    pdf.set_y(-18)
    pdf.set_x(16)
    pdf.set_text_color(100, 116, 139)
    pdf.set_font("DejaVu", "", 8)
    pdf.cell(110, 5, loc["footer"])
    pdf.cell(68, 5, f"REF: {ref}", align="R")

    return bytes(pdf.output())
