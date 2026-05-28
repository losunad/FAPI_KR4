"""create products table

Revision ID: 001
Revises:
Create Date: 2026-05-29
"""
from alembic import op
import sqlalchemy as sa

revision = "001"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        "products",
        sa.Column("id", sa.Integer(), primary_key=True, nullable=False),
        sa.Column("title", sa.String(length=100), nullable=False),
        sa.Column("price", sa.Float(), nullable=False),
        sa.Column("count", sa.Integer(), nullable=False),
    )
    op.create_index("ix_products_id", "products", ["id"])
    op.bulk_insert(
        sa.table(
            "products",
            sa.column("title", sa.String),
            sa.column("price", sa.Float),
            sa.column("count", sa.Integer),
        ),
        [
            {"title": "Laptop", "price": 999.99, "count": 5},
            {"title": "Mouse", "price": 29.99, "count": 20},
        ],
    )

def downgrade():
    op.drop_index("ix_products_id", table_name="products")
    op.drop_table("products")
