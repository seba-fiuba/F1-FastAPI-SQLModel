"""Crear tabla circuitos

Revision ID: 40bd89ccac68
Revises: 0a1295c0ad24
Create Date: 2026-03-05 22:22:37.153304

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "40bd89ccac68"
down_revision: Union[str, Sequence[str], None] = "0a1295c0ad24"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "Circuits",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("circuit_ref", sa.Text, nullable=False),
        sa.Column("url", sa.Text, nullable=False),
        sa.Column("name", sa.Text, nullable=False),
        sa.Column("locality", sa.Text, nullable=False),
        sa.Column("country", sa.Text, nullable=False),
    )


def downgrade() -> None:
    """Downgrade schema."""
    pass
