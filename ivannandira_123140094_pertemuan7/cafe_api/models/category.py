"""Model ORM Category yang memiliki relasi One-to-Many dengan MenuItem."""

from sqlalchemy import Boolean, Column, String, Text
from sqlalchemy.orm import relationship

from .base import BaseModel


class Category(BaseModel):
    """Representasi tabel categories untuk pengelompokan item menu kafe."""

    __tablename__ = 'categories'

    name = Column(String(100), unique=True, nullable=False, index=True)
    slug = Column(String(100), unique=True, nullable=False, index=True)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)

    # Relasi One-to-Many: satu Category memiliki banyak MenuItem
    items = relationship(
        'MenuItem',
        back_populates='category',
        lazy='selectin',
    )

    def __repr__(self) -> str:
        """Representasi teks debugging untuk instance Category."""
        return f"<Category(id={self.id}, slug='{self.slug}', name='{self.name}')>"

