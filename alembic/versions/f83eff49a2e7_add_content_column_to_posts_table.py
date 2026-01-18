"""add content column to posts table

Revision ID: f83eff49a2e7
Revises: 0087bdb32231
Create Date: 2026-01-17 08:43:33.876659

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f83eff49a2e7'
down_revision: Union[str, Sequence[str], None] = '0087bdb32231'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("posts", sa.Column('content',sa.String(),nullable=False))
    pass


def downgrade() -> None:
    op.drop_column('posts','content')
    pass
