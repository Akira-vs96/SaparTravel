"""Tests for native Unicode PDF travel voucher generation (ru / kk / en)."""
from app.services.ticket_pdf import render_ticket_pdf


def test_render_ticket_pdf_supports_ru_kk_en_and_tenge():
    sample = {
        "reference": "SAP-2026-DEMO",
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
            "title": "Озёра и каньоны Алматинского края · Қолсай",
            "destination": "Қазақстан / Казахстан",
        },
        "participants": [
            {"name": "Айгерим Нурланова"},
            {"name": "Нұрасыл Әбілқасым"},
        ],
        "items": [
            {"name": "Тур: Озёра и каньоны Алматы", "quantity": 2, "total_amount": "498000.00", "currency": "KZT"},
            {"name": "Индивидуальный трансфер", "quantity": 1, "total_amount": "35000.00", "currency": "KZT"},
        ],
    }
    for lang in ("ru", "kk", "en"):
        pdf_bytes = render_ticket_pdf(sample, lang=lang)
        assert pdf_bytes.startswith(b"%PDF-")
        assert len(pdf_bytes) > 5000
