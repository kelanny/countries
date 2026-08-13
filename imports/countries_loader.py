"""Country loader."""

from __future__ import annotations
import math
import json

import pandas as pd
from sqlalchemy import select

from database.db import get_session
from models import (
    Country,
    Currency,
    Region,
    SubRegion,
)

def _lookup(session, model, field, value):
    """Return the first matching ORM object."""
    if value is None or pd.isna(value):
                return None

    stmt = select(model).where(field == value)

    return session.scalar(stmt)


def _clean(value):
    """Convert pandas NaN to None."""
    if isinstance(value, float) and math.isnan(value):
        return None
    return value


def load_countries(csv_file: str) -> None:
    """Load countries from a CSV file."""

    df = pd.read_csv(csv_file)

    # Replace object-column NaN values with None.
    df = df.where(pd.notna(df), None)

    session = get_session()

    try:
        for row in df.itertuples(index=False):

            iso2 = _clean(row.iso2)

            if _lookup(session, Country, Country.iso2, iso2):
                continue

            subregion = _lookup(
                session,
                SubRegion,
                SubRegion.name,
                _clean(row.subregion),
            )

            currency = _lookup(
                session,
                Currency,
                Currency.code,
                _clean(row.currency),
            )

            country = Country(
                id=_clean(row.id),
                name=_clean(row.name),
                iso2=iso2,
                iso3=_clean(row.iso3),
                numeric_code=_clean(row.numeric_code),
                phonecode=_clean(row.phonecode),
                capital=_clean(row.capital),
                tld=_clean(row.tld),
                native_name=_clean(row.native),
                nationality=_clean(row.nationality),
                population=_clean(row.population),
                gdp=_clean(row.gdp),
                area_sq_km=_clean(row.area_sq_km),
                latitude=_clean(row.latitude),
                longitude=_clean(row.longitude),
                emoji=_clean(row.emoji),
                emoji_u=_clean(row.emojiU),
                wikidata_id=_clean(row.wikiDataId),
                subregion_id=subregion.id if subregion else None,
                currency_id=currency.id if currency else None,
            )

            session.add(country)

        session.commit()

    except Exception:
        session.rollback()
        raise

    finally:
        session.close()
