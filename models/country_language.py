"""CountryLanguage model."""

from __future__ import annotations

from sqlalchemy import Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class CountryLanguage(Base):
    """Association table between countries and languages."""

    __tablename__ = "country_languages"

    country_id: Mapped[int] = mapped_column(
        ForeignKey("countries.id"),
        primary_key=True,
    )

    language_id: Mapped[int] = mapped_column(
        ForeignKey("languages.id"),
        primary_key=True,
    )

    official: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    country: Mapped["Country"] = relationship(
        back_populates="languages",
    )

    language: Mapped["Language"] = relationship(
        back_populates="countries",
    )

    def __repr__(self) -> str:
        return (
            f"CountryLanguage("
            f"country_id={self.country_id}, "
            f"language_id={self.language_id}, "
            f"official={self.official})"
        )
