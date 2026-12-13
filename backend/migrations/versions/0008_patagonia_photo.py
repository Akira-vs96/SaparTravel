"""Restore the Patagonia tour photo.

Commit d4e59fd moved the Argentina destination to the Fitz Roy photo but left the
Patagonia experience on the Kazakhstan lake photo shared with the Almaty tour.
Only rows that still hold the old seeded URL are changed, so edits made by
vendors or admins are preserved.
"""
from alembic import op
from sqlalchemy import text

revision = "0008"
down_revision = "0007"
branch_labels = None
depends_on = None

SLUG = "patagonia-walks-and-wide-skies"
OLD = "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?auto=format&fit=crop&w=1400&q=85"
NEW = "https://images.unsplash.com/photo-1519681393784-d120267933ba?auto=format&fit=crop&w=1400&q=85"


def _swap(source: str, target: str) -> None:
    bind = op.get_bind()
    bind.execute(
        text("UPDATE experiences SET image_url = :target WHERE slug = :slug AND image_url = :source"),
        {"slug": SLUG, "source": source, "target": target},
    )
    bind.execute(
        text(
            "UPDATE experience_images SET url = :target WHERE url = :source "
            "AND experience_id IN (SELECT id FROM experiences WHERE slug = :slug)"
        ),
        {"slug": SLUG, "source": source, "target": target},
    )


def upgrade() -> None:
    _swap(OLD, NEW)


def downgrade() -> None:
    _swap(NEW, OLD)
