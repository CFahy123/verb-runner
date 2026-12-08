
"""Add conditional to tense enum.

Revision ID: c694d29fcec2
Revises: 9dcde875c6bb
"""

from typing import Sequence, Union

from alembic import op


revision: str = "c694d29fcec2"
down_revision: Union[str, Sequence[str], None] = "9dcde875c6bb"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute(
        "ALTER TYPE lingustictenseenum "
        "ADD VALUE IF NOT EXISTS 'conditional'"
    )


def downgrade() -> None:
    # PostgreSQL does not support directly removing enum values.
    pass
