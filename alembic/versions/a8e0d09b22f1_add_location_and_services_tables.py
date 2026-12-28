"""add location and services tables

Revision ID: a8e0d09b22f1
Revises: 5a12b8a13e0b
Create Date: 2026-12-27 13:38:16.757282

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a8e0d09b22f1'
down_revision: Union[str, Sequence[str], None] = '5a12b8a13e0b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
