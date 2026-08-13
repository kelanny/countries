"""Country query functions."""

from __future__ import annotations

from sqlalchemy import func, select
from sqlalchemy.orm import (
        joinedload, 
        selectinload,
        Session,
        )

from database.db import get_session
from models.country import Country
from models.region import Region
from models.subregion import SubRegion


def create_country(
    session: Session,
    **kwargs,
) -> Country:
    """Create a country."""
    country = Country(**kwargs)

    session.add(country)
    session.commit()
    session.refresh(country)

    return country


def list_countries() -> list[Country]:
    """Return all countries ordered by name."""
    with get_session() as session:
        stmt = select(Country).order_by(Country.name)
        return session.scalars(stmt).all()


def count_countries() -> int:
    """Return the total number of countries."""
    with get_session() as session:
        stmt = select(func.count(Country.id))
        return session.scalar(stmt) or 0


def get_country(name: str) -> Country | None:
    """Return a country by its name."""
    with get_session() as session:
        stmt = (
            select(Country)
            .where(func.lower(Country.name) == name.lower())
            .options(
                joinedload(Country.states),
                joinedload(Country.subregion)
                .joinedload(SubRegion.region)
    )
        )
        return session.scalar(stmt)


def get_country_by_iso2(
    session: Session,
    iso2: str,
) -> Country | None:
    """Get a country by ISO2 code."""
    with get_session() as session:
        stmt = (
            select(Country)
            .where(func.upper(Country.iso2) == code.upper())
            .options(
                joinedload(Country.states),
                joinedload(Country.subregion)
                .joinedload(SubRegion.region)
                )

        )
        return session.scalar(stmt)


def get_country_by_iso3(
    session: Session,
    iso3: str,
    ) -> Country | None:
    """Get a country by ISO3 code."""
    with get_session() as session:
        stmt = (
            select(Country)
            .where(func.upper(Country.iso3) == code.upper())
            .options(
                joinedload(Country.states),
                joinedload(Country.subregion)
                .joinedload(SubRegion.region)
                )
        )
        return session.scalar(stmt)


def search_countries(text: str) -> list[Country]:
    """Search countries by name."""
    with get_session() as session:
        stmt = (
            select(Country)
            .where(Country.name.ilike(f"%{text}%"))
            .options(
                selectinload(Country.states),
                joinedload(Country.subregion)
                .joinedload(SubRegion.region)
                )
            .order_by(Country.name)
        )
        return session.scalars(stmt).all()



def update_country(
    session: Session,
    country: Country,
    **kwargs,
) -> Country:
    """Update a country."""
    for field, value in kwargs.items():
        setattr(country, field, value)

    session.commit()
    session.refresh(country)

    return country


def delete_country(
    session: Session,
    country: Country,
) -> None:
    """Delete a country."""
    session.delete(country)
    session.commit()
