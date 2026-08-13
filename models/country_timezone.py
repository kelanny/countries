"""CountryTimezone model."""

from __future__ import annotations

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class CountryTimezone(Base):
    """Association table between countries and timezones."""

    __tablename__ = "country_timezones"

    country_id: Mapped[int] = mapped_column(
        ForeignKey("countries.id"),
        primary_key=True,
    )

    timezone_id: Mapped[int] = mapped_column(
        ForeignKey("timezones.id"),
        primary_key=True,
    )

    country: Mapped["Country"] = relationship(
        back_populates="timezones",
    )

    timezone: Mapped["Timezone"] = relationship(
        back_populates="countries",
    )

    def __repr__(self) -> str:
        return (
            f"CountryTimezone("
            f"country_id={self.country_id}, "
            f"timezone_id={self.timezone_id})"
        )
