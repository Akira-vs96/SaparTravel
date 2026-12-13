"""Switch seeded demo content to Kazakh.

Kazakh is the primary language of the product, but the demo account's review,
support ticket, saved search, participant name and notes were seeded in Russian
and showed up in Kazakh screens. Only rows that still hold the exact seeded text
are changed, so anything written by real users is left alone. Downgrade restores
the original seeded text.
"""
from alembic import op
from sqlalchemy import text

revision = "0009"
down_revision = "0008"
branch_labels = None
depends_on = None

# (table, column, old seeded value, new value)
CHANGES = [
    ("booking_participants", "name", "Демо участник", "Демо қатысушы"),
    ("bookings", "notes", "Синтетическая история демонстрационного аккаунта",
     "Демонстрациялық аккаунттың синтетикалық тарихы"),
    ("booking_status_history", "reason", "Демонстрация отмены с полным возвратом",
     "Толық қайтарыммен бас тартудың демонстрациясы"),
    ("reviews", "title", "Демонстрационный отзыв о поездке", "Сапар туралы демонстрациялық пікір"),
    ("reviews", "text",
     "Синтетический отзыв: удобная программа и внимательный организатор. Используется только для демонстрации сервиса.",
     "Синтетикалық пікір: бағдарлама ыңғайлы, туроператор мұқият болды. Тек сервисті көрсету үшін қолданылады."),
    ("saved_searches", "name", "Природа до 300 000 ₸", "Табиғат, 300 000 ₸ дейін"),
    ("support_tickets", "subject", "Документы после поездки", "Сапардан кейінгі құжаттар"),
    ("support_messages", "body", "Где скачать подтверждение поездки?",
     "Сапар растауын қайдан жүктеп алуға болады?"),
    ("support_messages", "body",
     "Подтверждение доступно на странице бронирования. Спасибо за путешествие!",
     "Растау брондау бетінде қолжетімді. Бізбен саяхаттағаныңызға рахмет!"),
]


def _apply(forward: bool) -> None:
    bind = op.get_bind()
    for table, column, old, new in CHANGES:
        source, target = (old, new) if forward else (new, old)
        bind.execute(
            text(f"UPDATE {table} SET {column} = :target WHERE {column} = :source"),
            {"source": source, "target": target},
        )


def upgrade() -> None:
    _apply(True)


def downgrade() -> None:
    _apply(False)
