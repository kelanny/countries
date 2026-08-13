"""State loader."""

from __future__ import annotations

import math

import pandas as pd
from sqlalchemy import select

from database.db import get_session
from models import Country, State


def _clean(value):
    """Convert pandas NaN values to None."""
    if pd.isna(value):
        return None
    return value


def _int(value) -> int:
    """Return an integer value."""
    if pd.isna(value):
        return 0
    return int(value)


def _float(value):
    """Return a float or None."""
    if pd.isna(value):
        return None
    return float(value)


def load_states(csv_file: str) -> None:
    """Load states from a CSV file."""

    df = pd.read_csv(csv_file)

    session = get_session()

    countries = {
        country.iso2: country.id
        for country in session.scalars(select(Country))
    }

    existing = {
        (state.country_id, state.name)
        for state in session.scalars(select(State))
    }

    states = []

    for row in df.itertuples(index=False):
        
        country_id = countries.get(_clean(row.country_code))

        if country_id is None:
            print(f"Skipping {row.name}: country '{row.country_code}' not found.")
            continue

        key = (country_id, row.name)

        if key in existing:
            continue

        states.append(
            State(
                country_id=country_id,
                name=row.name,
                population=_int(row.population),
                latitude=_float(row.latitude),
                longitude=_float(row.longitude),
                wikidata_id=_clean(row.wikiDataId),
            )
        )

        existing.add(key)

    session.add_all(states)
    session.commit()
    session.close()

    print(f"Loaded {len(states)} states.")
