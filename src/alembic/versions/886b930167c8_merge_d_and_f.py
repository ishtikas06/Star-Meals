"""merge D and F

Revision ID: 886b930167c8
Revises: 4ee3838b2b9d, fc3364b3cd49
Create Date: 2025-11-14 07:00:31.687657

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '886b930167c8'
down_revision: Union[str, Sequence[str], None] = ('4ee3838b2b9d', 'fc3364b3cd49')
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
