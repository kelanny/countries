"""Load economic statistics from CSV into the database."""

from pathlib import Path

import pandas as pd
from sqlalchemy import select
from sqlalchemy.orm import Session

from database.db import get_session
from models.country import Country
from models.economic_statistic import EconomicStatistic


# ---------------------------------------------------------
# Configuration
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

CSV_FILE = (
    BASE_DIR
    / "data"
    / "country_economic_data.csv"
)


# ---------------------------------------------------------
# Load CSV
# ---------------------------------------------------------

def load_dataframe() -> pd.DataFrame:
    """Load and clean the economic statistics CSV."""

    df = pd.read_csv(CSV_FILE)

    # Rename CSV column to match database column
    df = df.rename(
        columns={
            "country_code": "country_iso3",
        }
    )

    # Normalize ISO3 codes
    df["country_iso3"] = (
        df["country_iso3"]
        .astype("string")
        .str.strip()
        .str.upper()
    )

    # Convert year
    df["year"] = pd.to_numeric(
        df["year"],
        errors="coerce",
    )

    # Convert numeric columns
    numeric_columns = [
        "gdp_usd",
        "gdp_per_capita_usd",
        "gdp_ppp_usd",
        "gdp_per_capita_ppp_usd",
        "gdp_growth_percent",
        "gni_usd",
        "gni_per_capita_usd",
        "gni_per_capita_ppp_usd",
    ]

    for column in numeric_columns:

        if column in df.columns:
            df[column] = pd.to_numeric(
                df[column],
                errors="coerce",
            )

    # Remove rows without ISO3 or year
    df = df.dropna(
        subset=[
            "country_iso3",
            "year",
        ]
    )

    # Convert year to integer
    df["year"] = df["year"].astype(int)

    return df


# ---------------------------------------------------------
# Country lookup
# ---------------------------------------------------------

def load_country_lookup(
    session: Session,
) -> dict[str, Country]:
    """Load all countries into an ISO3 lookup dictionary."""

    countries = session.scalars(
        select(Country)
    ).all()

    return {
        country.iso3.upper(): country
        for country in countries
        if country.iso3
    }


# ---------------------------------------------------------
# Insert / update
# ---------------------------------------------------------

def import_economic_statistics(
    session: Session,
    df: pd.DataFrame,
) -> None:
    """Insert or update economic statistics."""

    countries = load_country_lookup(session)

    created = 0
    updated = 0
    skipped = 0

    for row in df.itertuples(index=False):

        iso3 = row.country_iso3

        # ---------------------------------------------
        # Find country
        # ---------------------------------------------

        country = countries.get(iso3)

        if country is None:

            print(
                f"SKIP: Country not found: {iso3}"
            )

            skipped += 1
            continue

        # ---------------------------------------------
        # Find existing statistic
        # ---------------------------------------------

        statistic = session.scalar(
            select(EconomicStatistic).where(
                EconomicStatistic.country_iso3 == iso3,
                EconomicStatistic.year == row.year,
            )
        )

        # ---------------------------------------------
        # Build values
        # ---------------------------------------------

        values = {
            "gdp_usd": row.gdp_usd,
            "gdp_per_capita_usd": row.gdp_per_capita_usd,
            "gdp_ppp_usd": row.gdp_ppp_usd,
            "gdp_per_capita_ppp_usd": (
                row.gdp_per_capita_ppp_usd
            ),
            "gdp_growth_percent": (
                row.gdp_growth_percent
            ),
            "gni_usd": row.gni_usd,
            "gni_per_capita_usd": (
                row.gni_per_capita_usd
            ),
            "gni_per_capita_ppp_usd": (
                row.gni_per_capita_ppp_usd
            ),
        }

        # Convert pandas NaN -> None
        values = {
            key: (
                None
                if pd.isna(value)
                else float(value)
            )
            for key, value in values.items()
        }

        # ---------------------------------------------
        # Update existing record
        # ---------------------------------------------

        if statistic:

            for key, value in values.items():
                setattr(
                    statistic,
                    key,
                    value,
                )

            updated += 1

        # ---------------------------------------------
        # Create new record
        # ---------------------------------------------

        else:

            statistic = EconomicStatistic(
                country_iso3=iso3,
                year=int(row.year),
                **values,
            )

            session.add(statistic)

            created += 1

    session.commit()

    print()
    print("=" * 50)
    print("IMPORT COMPLETE")
    print("=" * 50)
    print(f"Created : {created:,}")
    print(f"Updated : {updated:,}")
    print(f"Skipped : {skipped:,}")
    print("=" * 50)


# ---------------------------------------------------------
# Main
# ---------------------------------------------------------

def main():

    print(
        f"Loading: {CSV_FILE}"
    )

    df = load_dataframe()

    print(
        f"CSV records: {len(df):,}"
    )

    with get_session() as session:

        import_economic_statistics(
            session,
            df,
        )


if __name__ == "__main__":
    main()
