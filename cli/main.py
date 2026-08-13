"""Main CLI."""

from __future__ import annotations

import click

from .region import region
#from .subregion import subregion
#from .currency import currency
#from .language import language
#from .timezone import timezone
from .country import country
from .state import state
#from .city import city
#from .load import load
from cli.economic_statistic import economic_statistic
#from .query import query

@click.group()
def cli() -> None:
    """Countries database CLI."""
    pass


cli.add_command(region)
#cli.add_command(subregion)
#cli.add_command(currency)
#cli.add_command(language)
#cli.add_command(timezone)
cli.add_command(country)
cli.add_command(state)
#cli.add_command(city)
#cli.add_command(load)
#cli.add_command(query)
cli.add_command(economic_statistic)

if __name__ == "__main__":
    cli()
