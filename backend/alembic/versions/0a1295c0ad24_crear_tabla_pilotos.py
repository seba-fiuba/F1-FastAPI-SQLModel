"""Crear tabla pilotos

Revision ID: 0a1295c0ad24
Revises:
Create Date: 2026-03-05 17:47:00.890797

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "0a1295c0ad24"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "Drivers",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("name", sa.Text, nullable=False),
        sa.Column("last_name", sa.Text, nullable=False),
        sa.Column("code", sa.Text, nullable=False),
        sa.Column("number", sa.Integer, nullable=True),
        sa.Column("nationality", sa.Text, nullable=False),
        sa.Column("driver_ref", sa.Text, nullable=False),
    )


def downgrade() -> None:
    """Downgrade schema."""
    pass
