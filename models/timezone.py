"""Timezone model."""

from __future__ import annotations

from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class Timezone(Base):
    """Represents a timezone."""

    __tablename__ = "timezones"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
    )

    utc_offset: Mapped[str] = mapped_column(
        String(10),
        nullable=False,
    )

    utc_dst_offset: Mapped[str | None] = mapped_column(
        String(10),
    )

    abbreviation: Mapped[str | None] = mapped_column(
        String(10),
    )

    countries: Mapped[list["CountryTimezone"]] = relationship(
        back_populates="timezone",
    )

    def __repr__(self) -> str:
        return f"Timezone(name='{self.name}')"
