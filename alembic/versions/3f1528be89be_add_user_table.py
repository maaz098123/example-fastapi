"""add user table

Revision ID: 3f1528be89be
Revises: f83eff49a2e7
Create Date: 2026-01-17 08:49:54.364580

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '3f1528be89be'
down_revision: Union[str, Sequence[str], None] = 'f83eff49a2e7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table('users',
                   sa.Column('id',sa.Integer(),nullable=True),
                   sa.Column('email',sa.String(),nullable=False),
                   sa.Column('password',sa.String(), nullable=False),
                   sa.Column('created_at',sa.TIMESTAMP(timezone=True),server_default=sa.text('now()'),nullable=False),
                   sa.PrimaryKeyConstraint('id'),
                   sa.UniqueConstraint('email')
                   )
    pass


def downgrade() -> None:
    op.drop_table('users')
    pass
