"""SubRegion model."""

from __future__ import annotations

from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class SubRegion(Base):
    """Represents a geographical subregion."""

    __tablename__ = "subregions"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        index=True,
    )

    wikidata_id: Mapped[str] = mapped_column(
            String(30),
            unique=True,
            )

    region_id: Mapped[int] = mapped_column(
        ForeignKey("regions.id"),
        nullable=False,
    )

    region: Mapped["Region"] = relationship(
        back_populates="subregions",
    )

    countries: Mapped[list["Country"]] = relationship(
        back_populates="subregion",
    )

    def __repr__(self) -> str:
        return f"SubRegion(id={self.id}, name='{self.name}')"
