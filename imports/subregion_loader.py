"""Sub Region loader."""

from __future__ import annotations

import pandas as pd

from database.db import get_session
from models import SubRegion


def load_subregions(csv_file: str) -> None:
    """Load subregions."""

    df = pd.read_csv(csv_file)

    df = (
        df
        .sort_values("name")
    )

    session = get_session()

    existing = {
        r.name
        for r in session.query(SubRegion).all()
    }

    for _, row in df.iterrows():
        if row["name"] not in existing:
            session.add(
                SubRegion(
                    name=row["name"],
                    region_id=row["region_id"],
                    wikidata_id=row["wikiDataId"],
                )
            )

    session.commit()
    session.close()
