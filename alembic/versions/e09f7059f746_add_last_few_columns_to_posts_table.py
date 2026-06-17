"""add last few columns to posts table

Revision ID: e09f7059f746
Revises: 81b3eb947240
Create Date: 2026-06-17 10:31:36.784156

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e09f7059f746'
down_revision: Union[str, Sequence[str], None] = '81b3eb947240'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() :
    op.add_column(
        'posts',
        sa.Column(
            'created_at',
            sa.TIMESTAMP(timezone=True),
            nullable=False,
            server_default=sa.text('NOW()')
        ),
    )
    pass


def downgrade() :
    op.drop_column('posts','created_at')
    pass
