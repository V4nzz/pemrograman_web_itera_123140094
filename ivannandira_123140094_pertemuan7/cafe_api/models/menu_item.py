"""Model ORM MenuItem yang berelasi Many-to-One ke Category."""

from sqlalchemy import Boolean, Column, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from .base import BaseModel


class MenuItem(BaseModel):
    """Representasi tabel menu_items yang terhubung dengan tabel categories."""

    __tablename__ = 'menu_items'

    name = Column(String(120), nullable=False, index=True)
    sku = Column(String(50), unique=True, nullable=False)
    description = Column(Text, nullable=True)
    price = Column(Float, nullable=False)
    stock = Column(Integer, default=0, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    category_id = Column(
        Integer,
        ForeignKey('categories.id', ondelete='RESTRICT'),
        nullable=False,
        index=True,
    )

    # Relasi Many-to-One: setiap MenuItem tergabung dalam satu Category
    category = relationship(
        'Category',
        back_populates='items',
        lazy='joined',
    )

    def __repr__(self) -> str:
        """Representasi teks debugging untuk instance MenuItem."""
        return f"<MenuItem(id={self.id}, sku='{self.sku}', name='{self.name}')>"

