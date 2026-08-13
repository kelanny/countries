"""Region loader."""

from __future__ import annotations

import pandas as pd

from database.db import get_session
from models import Region


def load_regions(csv_file: str) -> None:
    """Load regions."""

    df = pd.read_csv(csv_file)

    names = (
        df["name"]
        .dropna()
        .drop_duplicates()
        .sort_values()
    )

    session = get_session()

    existing = {
        r.name
        for r in session.query(Region).all()
    }

    for _, row in df.iterrows():
        if row["name"] not in existing:
            session.add(
                Region(
                    name=row["name"],
                    wikidata_id=row["wikiDataId"],
                )
            )

    session.commit()
    session.close()
