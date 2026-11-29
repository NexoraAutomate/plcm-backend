"""Add picture_url to Entity List (hierarchy) catalog rows."""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "s0t1u2v3w4"
down_revision: Union[str, None] = "r9d0e1f2a3"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    bind = op.get_bind()
    inspector = sa.inspect(bind)
    existing = {column["name"] for column in inspector.get_columns("hierarchy")}
    if "picture_url" not in existing:
        op.add_column("hierarchy", sa.Column("picture_url", sa.String(), nullable=True))


def downgrade() -> None:
    bind = op.get_bind()
    inspector = sa.inspect(bind)
    existing = {column["name"] for column in inspector.get_columns("hierarchy")}
    if "picture_url" in existing:
        op.drop_column("hierarchy", "picture_url")
