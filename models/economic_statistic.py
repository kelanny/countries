"""Economic statistics model."""

from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import Float, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


if TYPE_CHECKING:
    from .country import Country


class EconomicStatistic(Base):
    """Economic statistics for a country for a specific year."""

    __tablename__ = "economic_statistics"

    __table_args__ = (
        UniqueConstraint(
            "country_iso3",
            "year",
            name="uq_economic_statistic_country_year",
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    country_iso3: Mapped[str] = mapped_column(
        String(3),
        ForeignKey(
            "countries.iso3",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    year: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        index=True,
    )

    # GDP
    gdp_usd: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    gdp_per_capita_usd: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    gdp_ppp_usd: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    gdp_per_capita_ppp_usd: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    gdp_growth_percent: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    # GNI
    gni_usd: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    gni_per_capita_usd: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    gni_per_capita_ppp_usd: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    # Relationship
    country: Mapped["Country"] = relationship(
        "Country",
        back_populates="economic_statistics",
    )

    def __repr__(self) -> str:
        return (
            f"<EconomicStatistic("
            f"id={self.id}, "
            f"country_iso3={self.country_iso3!r}, "
            f"year={self.year}"
            f")>"
        )
