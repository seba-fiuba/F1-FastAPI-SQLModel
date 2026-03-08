"""Agrego tabla carreras

Revision ID: 8c0a512751b1
Revises: 8e03f6cf9d85
Create Date: 2026-03-07 17:50:09.122087

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "8c0a512751b1"
down_revision: Union[str, Sequence[str], None] = "8e03f6cf9d85"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "Races",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("season", sa.Integer, nullable=False),
        sa.Column("round", sa.Integer, nullable=False),
        sa.Column("name", sa.Text, nullable=False),
        sa.Column(
            "circuit_id", sa.Integer, sa.ForeignKey("circuits.id"), nullable=False
        ),
    )


def downgrade() -> None:
    """Downgrade schema."""
    pass
