"""enforce note ownership nullability

Revision ID: 4fa916352bbb
Revises: 9098926a203c
Create Date: 2026-08-29 00:37:07.190255

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4fa916352bbb'
down_revision: Union[str, Sequence[str], None] = '9098926a203c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Enforce required note ownership."""

    with op.batch_alter_table("notes", schema=None) as batch_op:
        batch_op.alter_column(
            "user_id",
            existing_type=sa.Integer(),
            nullable=False,
        )
        batch_op.alter_column(
            "org_id",
            existing_type=sa.String(),
            nullable=False,
        )


def downgrade() -> None:
    """Allow note ownership fields to be nullable again."""

    with op.batch_alter_table("notes", schema=None) as batch_op:
        batch_op.alter_column(
            "org_id",
            existing_type=sa.String(),
            nullable=True,
        )
        batch_op.alter_column(
            "user_id",
            existing_type=sa.Integer(),
            nullable=True,
        )
