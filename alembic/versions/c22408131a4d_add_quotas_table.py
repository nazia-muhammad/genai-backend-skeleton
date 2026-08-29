"""add quotas table

Revision ID: c22408131a4d
Revises: 9e0cb22fd42f
Create Date: 2026-01-26 23:39:59.584792

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c22408131a4d'
down_revision: Union[str, Sequence[str], None] = '9e0cb22fd42f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    op.create_table(
        "quotas",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("day", sa.Date(), nullable=False),
        sa.Column("used", sa.Integer(), nullable=False),
        sa.Column("limit", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"]),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("user_id", "day", name="uq_user_day_quota"),
    )

    op.create_index("ix_quotas_day", "quotas", ["day"], unique=False)
    op.create_index("ix_quotas_id", "quotas", ["id"], unique=False)
    op.create_index("ix_quotas_user_id", "quotas", ["user_id"], unique=False)


def downgrade() -> None:
    """Downgrade schema."""

    op.drop_index("ix_quotas_user_id", table_name="quotas")
    op.drop_index("ix_quotas_id", table_name="quotas")
    op.drop_index("ix_quotas_day", table_name="quotas")
    op.drop_table("quotas")
