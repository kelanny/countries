"""Currency model."""

from __future__ import annotations

from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class Currency(Base):
    """Represents a currency."""

    __tablename__ = "currencies"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    code: Mapped[str] = mapped_column(
        String(3),
        unique=True,
        nullable=False,
        index=True,
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    symbol: Mapped[str | None] = mapped_column(
        String(20),
    )

    countries: Mapped[list["Country"]] = relationship(
        back_populates="currency",
    )

    def __repr__(self) -> str:
        return f"Currency(code='{self.code}')"
