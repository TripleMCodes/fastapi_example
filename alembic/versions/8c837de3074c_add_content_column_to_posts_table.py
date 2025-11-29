"""add content column to posts table

Revision ID: 8c837de3074c
Revises: 2678213d8e8e
Create Date: 2025-11-28 11:55:06.366959

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8c837de3074c'
down_revision: Union[str, Sequence[str], None] = '2678213d8e8e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('content', sa.TEXT, nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts', 'content')
    pass
