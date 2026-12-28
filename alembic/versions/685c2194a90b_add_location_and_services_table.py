"""add location and services table

Revision ID: 685c2194a90b
Revises: cc65868baa04
Create Date: 2026-12-27 13:36:24.294088

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '685c2194a90b'
down_revision: Union[str, Sequence[str], None] = 'cc65868baa04'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
