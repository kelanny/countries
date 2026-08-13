"""State model."""

from __future__ import annotations

from sqlalchemy import Float, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class State(Base):
    """Represents a first-level administrative division."""

    __tablename__ = "states"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    country_id: Mapped[int] = mapped_column(
        ForeignKey("countries.id"),
        nullable=False,
        index=True,
    )

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
        index=True,
    )

    state_type: Mapped[str | None] = mapped_column(
             String(50),
            )

    population: Mapped[int] = mapped_column(
            Integer,
            default=0,
            )

    state_code: Mapped[str | None] = mapped_column(
        String(20),
    )

    latitude: Mapped[float | None] = mapped_column(
        Float,
    )

    longitude: Mapped[float | None] = mapped_column(
        Float,
    )

    land_area_sq_km: Mapped[float | None] = mapped_column(
            Float,
            )

    wikidata_id: Mapped[str | None] = mapped_column(
            "wikiDataID",
            String(30),
            )

    country: Mapped["Country"] = relationship(
        back_populates="states",
    )

    cities: Mapped[list["City"]] = relationship(
        back_populates="state",
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return (
            f"State("
            f"id={self.id}, "
            f"name='{self.name}')"
        )
