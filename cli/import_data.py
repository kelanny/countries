"""Import commands."""

from __future__ import annotations

import click

from countries.imports.importer import import_everything


@click.group(name="import")
def importer() -> None:
    """Import data into the database."""
    pass


@importer.command("countries")
@click.argument(
    "csv_file",
    type=click.Path(exists=True),
)
def import_countries(csv_file: str) -> None:
    """Import all country-related data."""

    import_everything(csv_file)

    click.echo("Import completed successfully.")
