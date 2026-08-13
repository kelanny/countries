"""Region loader."""

from __future__ import annotations
from sqlalchemy import select

import pandas as pd

from database.db import get_session
from models import Region, SubRegion, Currency, Country


def load_countries(csv_file: str) -> None:
    """Load regions."""

    df = pd.read_csv(csv_file)
    # Drop subregion Na values
    query = df.subregion.notna()
    df = df[query]

    # Convert Population to integers
    df["population"] = (
            df.population
            .fillna(0)
            .astype("int64")
            )

    # Convert area_sq_km to float
    df["area_sq_km"] = df.area_sq_km.astype("float64")
    # Fill gdp Nan to Zero
    df["gdp"] = df.gdp.fillna(0)
    
    # Convert phone code to str
    df["phonecode"] = df.phonecode.astype("str")

    # Convert Dataframe  NaN to None
    df.fillna(None, inplace=True)
    countries = df.sort_values("name")

    session = get_session()

    existing = {
        r.name
        for r in session.query(Country).all()
    }

    for _, row in countries.iterrows():
        if row["name"] not in existing:
            # Fetch Region id
            stmt = (select(Region).where(Region.name == row["region"]))
            reg_id = session.scalar(stmt).id

            # Fetch Sub Region ID
            stmt = (select(SubRegion).where(SubRegion.name == row["subregion"]))
            subreg_id = session.scalar(stmt).id

            #Fetch Currency ID
            stmt = (select(Currency).where(Currency.code == row["currency"]))
            curr_id = session.scalar(stmt).id




            session.add(
                Country(
                    name=row["name"],
                    iso2=row["iso2"],
                    iso3=row["iso3"],
                    numeric_code=row["numeric_code"],
#                    phonecode=row["phonecode"],
                    capital=row["capital"],
                    tld=row["tld"],
                    native_name=row["native"],
                    nationality=row["nationality"],
                    population=row["population"],
                    gdp=row["gdp"],
                    area_sq_km=row["area_sq_km"],
#                    latitude=row["latitude"],
#                    longitude=row["longitude"],
                    wikidata_id=row["wikiDataId"],
                    region_id=int(reg_id),
                    subregion_id=int(subreg_id),
                    currency_id=int(curr_id),

                )
            )
        continue

    session.commit()
    session.close() 
