#!/usr/bin/env python3

"""
Fetch country economic data from the World Bank API.

Output:
    data/country_economic_data.csv
"""

from pathlib import Path

import pandas as pd
import requests


BASE_URL = "https://api.worldbank.org/v2"

OUTPUT_DIR = Path("data")
OUTPUT_FILE = OUTPUT_DIR / "country_economic_data.csv"


INDICATORS = {
    "NY.GDP.MKTP.CD": "gdp_usd",
    "NY.GDP.PCAP.CD": "gdp_per_capita_usd",
    "NY.GDP.MKTP.PP.CD": "gdp_ppp_usd",
    "NY.GDP.PCAP.PP.CD": "gdp_per_capita_ppp_usd",
    "NY.GDP.MKTP.KD.ZG": "gdp_growth_percent",
    "NY.GNP.MKTP.CD": "gni_usd",
    "NY.GNP.PCAP.CD": "gni_per_capita_usd",
    "NY.GNP.PCAP.PP.CD": "gni_per_capita_ppp_usd",
}


def fetch_indicator(code, name):
    """Fetch one World Bank indicator."""

    url = f"{BASE_URL}/country/all/indicator/{code}"

    params = {
        "format": "json",
        "per_page": 30000,
    }

    print(f"Fetching {name} ({code})...")

    response = requests.get(
        url,
        params=params,
        timeout=300,
    )

    response.raise_for_status()

    data = response.json()

    if not isinstance(data, list) or len(data) < 2:
        raise RuntimeError(
            f"Unexpected response for indicator {code}"
        )

    records = data[1]

    rows = []

    for record in records:

        country_code = record.get("countryiso3code")

        # Some World Bank records do not have an ISO3 code.
        if not country_code:
            continue

        rows.append(
            {
                "country_code": country_code,
                "country": record["country"]["value"],
                "year": int(record["date"]),
                name: record["value"],
            }
        )

    df = pd.DataFrame(rows)

    df[name] = pd.to_numeric(
        df[name],
        errors="coerce",
    )

    return df


def fetch_data():
    """Fetch all indicators and merge them."""

    dataframes = []

    for code, name in INDICATORS.items():

        df = fetch_indicator(
            code,
            name,
        )

        dataframes.append(df)

        print(
            f"  {len(df):,} records received"
        )

    print()
    print("Merging indicators...")

    result = dataframes[0]

    for df in dataframes[1:]:

        result = result.merge(
            df,
            on=[
                "country_code",
                "country",
                "year",
            ],
            how="outer",
        )

    return result


def clean_data(df):
    """Clean and sort the final dataset."""

    # Remove rows without country codes
    df = df.dropna(
        subset=["country_code"]
    )

    # Convert year to integer
    df["year"] = df["year"].astype(int)

    # Sort
    df = df.sort_values(
        [
            "country_code",
            "year",
        ]
    )

    return df


def main():

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    df = fetch_data()

    df = clean_data(df)

    df.to_csv(
        OUTPUT_FILE,
        index=False,
    )

    print()
    print("=" * 50)
    print("DOWNLOAD COMPLETE")
    print("=" * 50)

    print(
        f"Countries : {df['country_code'].nunique():,}"
    )

    print(
        f"Years     : {df['year'].min()} - "
        f"{df['year'].max()}"
    )

    print(
        f"Rows      : {len(df):,}"
    )

    print(
        f"Columns   : {len(df.columns):,}"
    )

    print(
        f"Output    : {OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()
