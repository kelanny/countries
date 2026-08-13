"""Region loader."""

from __future__ import annotations

import pandas as pd

from database.db import get_session
from models import Currency


def load_currencies(csv_file: str) -> None:
    """Load regions."""

    df = pd.read_csv(csv_file)

    currencies = (
            df[["currency", "currency_name", "currency_symbol"]]
        .dropna()
        .drop_duplicates()
        .sort_values("currency")
    )

    session = get_session()

    existing = {
        r.code
        for r in session.query(Currency).all()
    }

    for _, row in currencies.iterrows():
        if row["currency"] not in existing:
            session.add(
                Currency(
                    code=row["currency"],
                    name=row["currency_name"],
                    symbol=row["currency_symbol"],
                )
            )

    session.commit()
    session.close()
