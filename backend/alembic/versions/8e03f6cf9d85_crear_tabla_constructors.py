"""Crear tabla constructors

Revision ID: 8e03f6cf9d85
Revises: 40bd89ccac68
Create Date: 2026-03-07 12:58:14.514636

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "8e03f6cf9d85"
down_revision: Union[str, Sequence[str], None] = "40bd89ccac68"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "Constructors",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("name", sa.Text, nullable=False),
        sa.Column("nationality", sa.Text, nullable=False),
        sa.Column("url", sa.Text, nullable=False),
        sa.Column("constructor_ref", sa.Text, nullable=False),
    )


def downgrade() -> None:
    """Downgrade schema."""
    pass
