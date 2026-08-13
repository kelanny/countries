"""Language model."""

from __future__ import annotations

from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class Language(Base):
    """Represents a language."""

    __tablename__ = "languages"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    iso639_1: Mapped[str | None] = mapped_column(
        String(2),
        unique=True,
    )

    iso639_2: Mapped[str | None] = mapped_column(
        String(3),
        unique=True,
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        index=True,
    )

    native_name: Mapped[str | None] = mapped_column(
        String(100),
    )

    countries: Mapped[list["CountryLanguage"]] = relationship(
        back_populates="language",
    )

    def __repr__(self) -> str:
        return f"Language(name='{self.name}')"
