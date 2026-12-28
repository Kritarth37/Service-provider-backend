"""add location and services table

Revision ID: 5a12b8a13e0b
Revises: 685c2194a90b
Create Date: 2026-12-27 13:37:34.421251

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5a12b8a13e0b'
down_revision: Union[str, Sequence[str], None] = '685c2194a90b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
