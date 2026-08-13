"""Query commands."""

from __future__ import annotations

import click

from countries.queries.country import (
    get_country_by_iso2,
    get_country_by_name,
    list_countries,
)


@click.group()
def query() -> None:
    """Query the database."""
    pass


@query.command("country")
@click.argument("name")
def country(name: str) -> None:
    """Find a country by name."""

    country = get_country_by_name(name)

    if country is None:
        click.echo("Country not found.")
        return

    click.echo(country)


@query.command("iso2")
@click.argument("code")
def iso2(code: str) -> None:
    """Find country by ISO2."""

    country = get_country_by_iso2(code)

    if country is None:
        click.echo("Country not found.")
        return

    click.echo(country)


@query.command("countries")
def countries() -> None:
    """List all countries."""

    for country in list_countries():
        click.echo(country)
