"""Country model."""

from __future__ import annotations

from sqlalchemy import BigInteger, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class Country(Base):
    """Represents a sovereign country."""

    __tablename__ = "countries"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
        index=True,
    )

    iso2: Mapped[str] = mapped_column(
        String(2),
        unique=True,
        nullable=False,
        index=True,
    )

    iso3: Mapped[str] = mapped_column(
        String(3),
        unique=True,
        nullable=False,
        index=True,
    )

    numeric_code: Mapped[int | None] = mapped_column(
        Integer,
        unique=True,
    )

    phonecode: Mapped[str | None] = mapped_column(
        String(10),
    )

    capital: Mapped[str | None] = mapped_column(
        String(150),
    )

    tld: Mapped[str | None] = mapped_column(
        String(20),
    )

    native_name: Mapped[str | None] = mapped_column(
        String(150),
    )

    nationality: Mapped[str | None] = mapped_column(
        String(150),
    )

    population: Mapped[int | None] = mapped_column(
        BigInteger,
    )

    gdp: Mapped[float | None] = mapped_column(
        Float,
    )

    area_sq_km: Mapped[float | None] = mapped_column(
        Float,
    )

    postal_code_format: Mapped[str | None] = mapped_column(
        String(100),
    )

    postal_code_regex: Mapped[str | None] = mapped_column(
        Text,
    )

    latitude: Mapped[float | None] = mapped_column(
        Float,
    )

    longitude: Mapped[float | None] = mapped_column(
        Float,
    )

    emoji: Mapped[str | None] = mapped_column(
        String(10),
    )

    emoji_u: Mapped[str | None] = mapped_column(
        "emojiU",
        String(50),
    )

    wikidata_id: Mapped[str | None] = mapped_column(
        "wikiDataId",
        String(50),
        index=True,
    )

    subregion_id: Mapped[int | None] = mapped_column(
        ForeignKey("subregions.id"),
    )

    currency_id: Mapped[int | None] = mapped_column(
        ForeignKey("currencies.id"),
    )

    subregion: Mapped["SubRegion | None"] = relationship(
        back_populates="countries",
    )

    currency: Mapped["Currency | None"] = relationship(
        back_populates="countries",
    )

    states: Mapped[list["State"]] = relationship(
        back_populates="country",
        cascade="all, delete-orphan",
    )

    cities: Mapped[list["City"]] = relationship(
        back_populates="country",
        cascade="all, delete-orphan",
    )

    languages: Mapped[list["CountryLanguage"]] = relationship(
        back_populates="country",
        cascade="all, delete-orphan",
    )

    timezones: Mapped[list["CountryTimezone"]] = relationship(
        back_populates="country",
        cascade="all, delete-orphan",
    )

    economic_statistics: Mapped[list["EconomicStatistic"]] = relationship(
    "EconomicStatistic",
    back_populates="country",
    cascade="all, delete-orphan",
)

    def __repr__(self) -> str:
        return (
            f"Country("
            f"id={self.id}, "
            f"name='{self.name}', "
            f"iso2='{self.iso2}', "
            f"iso3='{self.iso3}')"
        )
