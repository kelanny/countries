"""Region model."""

from __future__ import annotations

from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class Region(Base):
    """Represents a geographical region."""

    __tablename__ = "regions"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
        index=True,
    )

    wikidata_id: Mapped[str] = mapped_column(
            String(30),
            unique=True,
    )

    subregions: Mapped[list["SubRegion"]] = relationship(
        back_populates="region",
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return f"Region(id={self.id}, name='{self.name}')"
