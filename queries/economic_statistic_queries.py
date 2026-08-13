"""Database queries for economic statistics."""

from __future__ import annotations

from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session

from models.region import Region
from models.subregion import SubRegion
from models.country import Country
from models.economic_statistic import EconomicStatistic


# ============================================================
# GET BY ID
# ============================================================

def get_economic_statistic(
    session: Session,
    statistic_id: int,
) -> EconomicStatistic | None:
    """Get an economic statistic by primary key."""

    return session.get(
        EconomicStatistic,
        statistic_id,
    )


# ============================================================
# GET BY COUNTRY ISO3 + YEAR
# ============================================================

def get_by_iso3(
    session: Session,
    iso3: str,
    year: int | None = None,
) -> EconomicStatistic | list[EconomicStatistic] | None:
    """Get economic statistics by country ISO3.

    If year is supplied, return one statistic.
    Otherwise return all statistics for the country.
    """

    iso3 = iso3.strip().upper()

    stmt = (
        select(EconomicStatistic)
        .where(
            EconomicStatistic.country_iso3 == iso3
        )
        .order_by(
            EconomicStatistic.year.desc()
        )
    )

    if year is not None:
        stmt = stmt.where(
            EconomicStatistic.year == year
        )

        return session.scalar(stmt)

    return list(session.scalars(stmt).all())


# ============================================================
# GET BY COUNTRY ISO2
# ============================================================

def get_by_iso2(
    session: Session,
    iso2: str,
    year: int | None = None,
) -> EconomicStatistic | list[EconomicStatistic] | None:
    """Get economic statistics by country ISO2."""

    iso2 = iso2.strip().upper()

    stmt = (
        select(EconomicStatistic)
        .join(
            Country,
            Country.iso3 == EconomicStatistic.country_iso3,
        )
        .where(
            Country.iso2 == iso2
        )
        .order_by(
            EconomicStatistic.year.desc()
        )
    )

    if year is not None:
        stmt = stmt.where(
            EconomicStatistic.year == year
        )

        return session.scalar(stmt)

    return list(session.scalars(stmt).all())


# ============================================================
# GET BY COUNTRY NAME
# ============================================================

def get_by_country_name(
    session: Session,
    name: str,
    year: int | None = None,
) -> EconomicStatistic | list[EconomicStatistic] | None:
    """Get economic statistics by country name."""

    name = name.strip()

    stmt = (
        select(EconomicStatistic)
        .join(
            Country,
            Country.iso3 == EconomicStatistic.country_iso3,
        )
        .where(
            Country.name == name
        )
        .order_by(
            EconomicStatistic.year.desc()
        )
    )

    if year is not None:
        stmt = stmt.where(
            EconomicStatistic.year == year
        )

        return session.scalar(stmt)

    return list(session.scalars(stmt).all())


# ============================================================
# GET BY YEAR
# ============================================================

def get_by_year(
    session: Session,
    year: int,
) -> list[EconomicStatistic]:
    """Get all economic statistics for a year."""

    stmt = (
        select(EconomicStatistic)
        .where(
            EconomicStatistic.year == year
        )
        .order_by(
            EconomicStatistic.gdp_usd.desc()
        )
    )

    return list(session.scalars(stmt).all())


# ============================================================
# GET LATEST FOR COUNTRY
# ============================================================

def get_latest_by_iso3(
    session: Session,
    iso3: str,
) -> EconomicStatistic | None:
    """Get the latest economic statistic for a country."""

    iso3 = iso3.strip().upper()

    stmt = (
        select(EconomicStatistic)
        .where(
            EconomicStatistic.country_iso3 == iso3
        )
        .order_by(
            EconomicStatistic.year.desc()
        )
        .limit(1)
    )

    return session.scalar(stmt)


# ============================================================
# GET BY MULTIPLE ISO3 CODES
# ============================================================

def get_by_iso3_codes(
    session: Session,
    iso3_codes: list[str],
) -> list[EconomicStatistic]:
    """Get economic statistics for multiple countries."""

    codes = [
        code.strip().upper()
        for code in iso3_codes
        if code.strip()
    ]

    if not codes:
        return []

    stmt = (
        select(EconomicStatistic)
        .where(
            EconomicStatistic.country_iso3.in_(codes)
        )
        .order_by(
            EconomicStatistic.year.asc(),
            EconomicStatistic.country_iso3.asc(),
        )
    )

    return list(
        session.scalars(stmt).all()
    )


# ============================================================
# LIST
# ============================================================

def list_economic_statistics(
    session: Session,
    limit: int | None = None,
) -> list[EconomicStatistic]:
    """Return economic statistics."""

    stmt = (
        select(EconomicStatistic)
        .order_by(
            EconomicStatistic.country_iso3,
            EconomicStatistic.year.desc(),
        )
    )

    if limit is not None:
        stmt = stmt.limit(limit)

    return list(session.scalars(stmt).all())


# ============================================================
# CREATE
# ============================================================

def create_economic_statistic(
    session: Session,
    *,
    country_iso3: str,
    year: int,
    gdp_usd: float | None = None,
    gdp_per_capita_usd: float | None = None,
    gdp_ppp_usd: float | None = None,
    gdp_per_capita_ppp_usd: float | None = None,
    gdp_growth_percent: float | None = None,
    gni_usd: float | None = None,
    gni_per_capita_usd: float | None = None,
    gni_per_capita_ppp_usd: float | None = None,
) -> EconomicStatistic:
    """Create an economic statistic."""

    country_iso3 = country_iso3.strip().upper()

    # Make sure the country exists.
    country = session.scalar(
        select(Country).where(
            Country.iso3 == country_iso3
        )
    )

    if country is None:
        raise ValueError(
            f"Country with ISO3 "
            f"'{country_iso3}' does not exist."
        )

    # Prevent duplicate country/year records.
    existing = session.scalar(
        select(EconomicStatistic).where(
            EconomicStatistic.country_iso3 == country_iso3,
            EconomicStatistic.year == year,
        )
    )

    if existing is not None:
        raise ValueError(
            f"Economic statistic for "
            f"{country_iso3} in {year} already exists."
        )

    statistic = EconomicStatistic(
        country_iso3=country_iso3,
        year=year,
        gdp_usd=gdp_usd,
        gdp_per_capita_usd=gdp_per_capita_usd,
        gdp_ppp_usd=gdp_ppp_usd,
        gdp_per_capita_ppp_usd=gdp_per_capita_ppp_usd,
        gdp_growth_percent=gdp_growth_percent,
        gni_usd=gni_usd,
        gni_per_capita_usd=gni_per_capita_usd,
        gni_per_capita_ppp_usd=gni_per_capita_ppp_usd,
    )

    session.add(statistic)
    session.commit()
    session.refresh(statistic)

    return statistic


# ============================================================
# UPDATE
# ============================================================

def update_economic_statistic(
    session: Session,
    statistic_id: int,
    **values: Any,
) -> EconomicStatistic | None:
    """Update an economic statistic."""

    statistic = get_economic_statistic(
        session,
        statistic_id,
    )

    if statistic is None:
        return None

    allowed_fields = {
        "year",
        "gdp_usd",
        "gdp_per_capita_usd",
        "gdp_ppp_usd",
        "gdp_per_capita_ppp_usd",
        "gdp_growth_percent",
        "gni_usd",
        "gni_per_capita_usd",
        "gni_per_capita_ppp_usd",
    }

    for field, value in values.items():

        if field not in allowed_fields:
            continue

        if value is not None:
            setattr(
                statistic,
                field,
                value,
            )

    session.commit()
    session.refresh(statistic)

    return statistic


# ============================================================
# DELETE
# ============================================================

def delete_economic_statistic(
    session: Session,
    statistic_id: int,
) -> bool:
    """Delete an economic statistic."""

    statistic = get_economic_statistic(
        session,
        statistic_id,
    )

    if statistic is None:
        return False

    session.delete(statistic)
    session.commit()

    return True


# ============================================================
# ECONOMIC RANKING
# ============================================================

def get_economic_ranking(
    session: Session,
    *,
    year: int,
    metric: str,
    region: str | None = None,
    subregion: str | None = None,
    limit: int | None = None,
    descending: bool = True,
):
    """
    Get countries ranked by an economic metric.

    Parameters
    ----------
    year:
        Year to rank.

    metric:
        EconomicStatistic field to rank by.

    region:
        Optional region name.

    subregion:
        Optional subregion name.

    limit:
        Optional number of countries to return.

    descending:
        Rank highest-to-lowest when True.
    """

    allowed_metrics = {
        "gdp_usd",
        "gdp_per_capita_usd",
        "gdp_ppp_usd",
        "gdp_per_capita_ppp_usd",
        "gdp_growth_percent",
        "gni_usd",
        "gni_per_capita_usd",
        "gni_per_capita_ppp_usd",
    }

    if metric not in allowed_metrics:
        raise ValueError(
            f"Invalid economic metric: '{metric}'. "
            f"Allowed metrics: "
            f"{', '.join(sorted(allowed_metrics))}"
        )

    metric_column = getattr(
        EconomicStatistic,
        metric,
    )

    stmt = (
        select(
            EconomicStatistic,
            Country.name.label("country_name"),
            Country.iso3.label("iso3"),
        )
        .join(
            Country,
            Country.iso3 == EconomicStatistic.country_iso3,
        )
        .where(
            EconomicStatistic.year == year,
            metric_column.is_not(None),
        )
    )

    # --------------------------------------------------------
    # REGION FILTER
    # --------------------------------------------------------

    if region is not None:
        stmt = (
            stmt
            .join(
                Country.subregion
            )
            .join(
                SubRegion.region
            )
            .where(
                Region.name == region.strip()
            )
        )

    # --------------------------------------------------------
    # SUBREGION FILTER
    # --------------------------------------------------------

    elif subregion is not None:
        stmt = (
            stmt
            .join(
                Country.subregion
            )
            .where(
                SubRegion.name == subregion.strip()
            )
        )

    # --------------------------------------------------------
    # ORDER
    # --------------------------------------------------------

    if descending:
        stmt = stmt.order_by(
            metric_column.desc()
        )
    else:
        stmt = stmt.order_by(
            metric_column.asc()
        )

    # --------------------------------------------------------
    # LIMIT
    # --------------------------------------------------------

    if limit is not None:
        stmt = stmt.limit(limit)

    return session.execute(stmt).all()
