"""add description to products

Revision ID: 002
Revises: 001
Create Date: 2026-05-29
"""
from alembic import op
import sqlalchemy as sa

revision = "002"
down_revision = "001"
branch_labels = None
depends_on = None

def upgrade():
    op.add_column(
        "products",
        sa.Column("description", sa.String(length=500), nullable=False, server_default="Описание товара"),
    )
    op.alter_column("products", "description", server_default=None)

def downgrade():
    op.drop_column("products", "description")
