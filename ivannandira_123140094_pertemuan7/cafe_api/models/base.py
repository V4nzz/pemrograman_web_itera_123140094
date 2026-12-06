"""Base model abstrak yang menyediakan kolom id, created_at, dan updated_at."""

from datetime import datetime, timezone

from sqlalchemy import Column, DateTime, Integer

from .meta import Base


def utc_now() -> datetime:
    """Mengembalikan timestamp UTC terkini."""
    return datetime.now(timezone.utc)


class BaseModel(Base):
    """Abstract base model yang diwarisi oleh seluruh entitas ORM."""

    __abstract__ = True

    id = Column(Integer, primary_key=True, autoincrement=True)
    created_at = Column(DateTime(timezone=True), default=utc_now, nullable=False)
    updated_at = Column(
        DateTime(timezone=True),
        default=utc_now,
        onupdate=utc_now,
        nullable=False,
    )

