"""add is_completed to tasks

Revision ID: 002
Revises: 001
Create Date: 2026-03-14

Adds a boolean is_completed column to the tasks table so task
completion state can be persisted in the database.
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '002'
down_revision: Union[str, None] = '001'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        'tasks',
        sa.Column(
            'is_completed',
            sa.Boolean(),
            nullable=False,
            server_default=sa.false(),   # default FALSE for existing rows
        )
    )


def downgrade() -> None:
    op.drop_column('tasks', 'is_completed')
