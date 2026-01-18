"""create posts table

Revision ID: 0087bdb32231
Revises: 
Create Date: 2026-01-17 08:28:27.383765

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0087bdb32231'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
    'posts',
    sa.Column('id', sa.Integer(), nullable=False, primary_key=True),  # ✅ FIXED
    sa.Column('title', sa.String(), nullable=False),
    sa.Column('content', sa.String(), nullable=False),
    sa.Column('owner_id', sa.Integer(), sa.ForeignKey('users.id', ondelete='CASCADE'), nullable=False),
)
pass 


def downgrade() -> None:
    op.drop_table('posts')
    pass

