"""Master importer."""

from __future__ import annotations

from .country_loader import load_countries
from .currency_loader import load_currencies
from .language_loader import load_languages
from .region_loader import load_regions
from .subregion_loader import load_subregions
from .timezone_loader import load_timezones


def import_everything(csv_file: str) -> None:
    """Import every table in dependency order."""

    print("Loading regions...")
    load_regions(csv_file)

    print("Loading subregions...")
    load_subregions(csv_file)

    print("Loading currencies...")
    load_currencies(csv_file)

    print("Loading languages...")
    load_languages(csv_file)

    print("Loading timezones...")
    load_timezones(csv_file)

    print("Loading countries...")
    load_countries(csv_file)

    print("Finished.")
