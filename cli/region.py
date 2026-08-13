"""Region CLI commands."""

import click

from database.db import get_session
from queries.region_queries import (
    create_region,
    delete_region,
    get_region,
    get_region_by_name,
    get_region_by_wikidata_id,
    get_regions,
    search_regions,
    update_region,
)


@click.group()
def region():
    """Manage regions."""
    pass


@region.command("list")
def list_regions():
    """List all regions."""

    with get_session() as session:
        regions = get_regions(session)

        if not regions:
            click.echo("No regions found.")
            return

        for item in regions:
            click.echo(
                f"{item.id:<5} "
                f"{item.name:<30} "
                f"{item.wikidata_id or 'N/A'}"
            )


@region.command("get")
@click.argument("region_id", type=int)
def get_region_command(region_id: int):
    """Display a region by ID."""

    with get_session() as session:
        item = get_region(session, region_id)

        if item is None:
            raise click.ClickException(
                f"Region with ID {region_id} was not found."
            )

        click.echo(f"ID:           {item.id}")
        click.echo(f"Name:         {item.name}")
        click.echo(
            f"Wikidata ID:  {item.wikidata_id or 'N/A'}"
        )


@region.command("create")
@click.option(
    "--name",
    required=True,
    help="Region name.",
)
@click.option(
    "--wikidata-id",
    required=False,
    help="Wikidata ID.",
)
def create_region_command(
    name: str,
    wikidata_id: str | None,
):
    """Create a new region."""

    with get_session() as session:
        existing = get_region_by_name(session, name)

        if existing is not None:
            raise click.ClickException(
                f"Region '{name}' already exists."
            )

        if wikidata_id:
            existing = get_region_by_wikidata_id(
                session,
                wikidata_id,
            )

            if existing is not None:
                raise click.ClickException(
                    f"Wikidata ID '{wikidata_id}' "
                    f"is already used by region "
                    f"'{existing.name}'."
                )

        item = create_region(
            session,
            name=name,
            wikidata_id=wikidata_id,
        )

        click.echo(
            f"Created region {item.id}: {item.name}"
        )


@region.command("update")
@click.argument("region_id", type=int)
@click.option(
    "--name",
    help="New region name.",
)
@click.option(
    "--wikidata-id",
    help="New Wikidata ID.",
)
def update_region_command(
    region_id: int,
    name: str | None,
    wikidata_id: str | None,
):
    """Update an existing region."""

    if name is None and wikidata_id is None:
        raise click.UsageError(
            "Provide at least one field to update."
        )

    with get_session() as session:
        item = get_region(session, region_id)

        if item is None:
            raise click.ClickException(
                f"Region with ID {region_id} was not found."
            )

        if name is not None:
            existing = get_region_by_name(
                session,
                name,
            )

            if (
                existing is not None
                and existing.id != item.id
            ):
                raise click.ClickException(
                    f"Region '{name}' already exists."
                )

        if wikidata_id is not None:
            existing = get_region_by_wikidata_id(
                session,
                wikidata_id,
            )

            if (
                existing is not None
                and existing.id != item.id
            ):
                raise click.ClickException(
                    f"Wikidata ID '{wikidata_id}' "
                    f"is already used by region "
                    f"'{existing.name}'."
                )

        update_region(
            session,
            item,
            name=name,
            wikidata_id=wikidata_id,
        )

        click.echo(
            f"Updated region {item.id}: {item.name}"
        )


@region.command("delete")
@click.argument("region_id", type=int)
@click.option(
    "--yes",
    is_flag=True,
    help="Skip confirmation.",
)
def delete_region_command(
    region_id: int,
    yes: bool,
):
    """Delete a region."""

    with get_session() as session:
        item = get_region(session, region_id)

        if item is None:
            raise click.ClickException(
                f"Region with ID {region_id} was not found."
            )

        if not yes:
            click.confirm(
                f"Delete region '{item.name}'?",
                abort=True,
            )

        name = item.name

        delete_region(session, item)

        click.echo(
            f"Deleted region {region_id}: {name}"
        )


@region.command("search")
@click.argument("name")
def search_region_command(name: str):
    """Search regions by name."""

    with get_session() as session:
        regions = search_regions(session, name)

        if not regions:
            click.echo(
                f"No regions found matching '{name}'."
            )
            return

        for item in regions:
            click.echo(
                f"{item.id:<5} "
                f"{item.name:<30} "
                f"{item.wikidata_id or 'N/A'}"
            )


@region.command("name")
@click.argument("name")
def region_by_name_command(name: str):
    """Find a region by exact name."""

    with get_session() as session:
        item = get_region_by_name(session, name)

        if item is None:
            raise click.ClickException(
                f"No region found with name '{name}'."
            )

        click.echo(f"ID:           {item.id}")
        click.echo(f"Name:         {item.name}")
        click.echo(
            f"Wikidata ID:  {item.wikidata_id or 'N/A'}"
        )


@region.command("wikidata")
@click.argument("wikidata_id")
def region_by_wikidata_command(wikidata_id: str):
    """Find a region by Wikidata ID."""

    with get_session() as session:
        item = get_region_by_wikidata_id(
            session,
            wikidata_id,
        )

        if item is None:
            raise click.ClickException(
                f"No region found with Wikidata ID "
                f"'{wikidata_id}'."
            )

        click.echo(f"ID:           {item.id}")
        click.echo(f"Name:         {item.name}")
        click.echo(
            f"Wikidata ID:  {item.wikidata_id or 'N/A'}"
        )
