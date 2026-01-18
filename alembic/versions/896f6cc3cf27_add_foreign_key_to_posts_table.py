"""add foreign-key to posts table

Revision ID: 896f6cc3cf27
Revises: 3f1528be89be
Create Date: 2026-01-17 11:01:15.548856

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '896f6cc3cf27'
down_revision: Union[str, Sequence[str], None] = '3f1528be89be'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts',sa.Column('owner_id', sa.Integer(), nullable=False))
    op.create_foreign_key('post_users_fk', source_table="posts",referent_table="users",local_cols=[
        'owner_id'], remote_cols=['id'],ondelete='CASCADE')
    pass


def downgrade() -> None:
    op.drop_constraint('post_users_fk',table_name='posts')
    op.drop_column('posts','owner_id')
    pass
