"""create posts table

Revision ID: 2678213d8e8e
Revises: 
Create Date: 2025-11-28 11:41:18.424292

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2678213d8e8e'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table("posts", sa.Column("id", sa.Integer(), nullable=False, primary_key=True),
                    sa.Column('title', sa.String(1000), nullable=False))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('posts')
