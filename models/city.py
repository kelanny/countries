"""City model."""

from __future__ import annotations

from sqlalchemy import BigInteger, Float, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class City(Base):
    """Represents a city."""

    __tablename__ = "cities"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    country_id: Mapped[int] = mapped_column(
        ForeignKey("countries.id"),
        nullable=False,
        index=True,
    )

    state_id: Mapped[int | None] = mapped_column(
        ForeignKey("states.id"),
    )

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
        index=True,
    )

    latitude: Mapped[float | None] = mapped_column(
        Float,
    )

    longitude: Mapped[float | None] = mapped_column(
        Float,
    )

    population: Mapped[int | None] = mapped_column(
        BigInteger,
    )

    country: Mapped["Country"] = relationship(
        back_populates="cities",
    )

    state: Mapped["State | None"] = relationship(
        back_populates="cities",
    )

    def __repr__(self) -> str:
        return (
            f"City("
            f"id={self.id}, "
            f"name='{self.name}')"
        )
