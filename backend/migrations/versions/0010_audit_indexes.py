"""Add audit query performance indexes.

Covers public catalog listing, chronological booking/payment/refund sorting,
support ticket triage filtering, and audit log action filtering.
"""
from alembic import op

revision = "0010"
down_revision = "0009"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_index("ix_experiences_published_monitoring", "experiences", ["is_published", "is_monitoring"])
    op.create_index("ix_bookings_created_at", "bookings", ["created_at"])
    op.create_index("ix_payment_attempts_created_at", "payment_attempts", ["created_at"])
    op.create_index("ix_refunds_created_at", "refunds", ["created_at"])
    op.create_index("ix_support_tickets_status_updated", "support_tickets", ["status", "updated_at"])
    op.create_index("ix_audit_logs_action_created", "audit_logs", ["action", "created_at"])


def downgrade() -> None:
    op.drop_index("ix_audit_logs_action_created", table_name="audit_logs")
    op.drop_index("ix_support_tickets_status_updated", table_name="support_tickets")
    op.drop_index("ix_refunds_created_at", table_name="refunds")
    op.drop_index("ix_payment_attempts_created_at", table_name="payment_attempts")
    op.drop_index("ix_bookings_created_at", table_name="bookings")
    op.drop_index("ix_experiences_published_monitoring", table_name="experiences")
