"""SubRegion CLI commands."""

import click

from database.db import get_session
from queries.subregion_queries import (
    create_subregion,
    delete_subregion,
    get_subregion,
    get_subregion_by_name,
    get_subregion_by_wikidata_id,
    get_subregions,
    get_subregions_by_region,
    search_subregions,
    update_subregion,
)
from queries.region_queries import get_region


@click.group()
def subregion():
    """Manage subregions."""
    pass


@subregion.command("list")
def list_subregions():
    """List all subregions."""

    with get_session() as session:
        subregions = get_subregions(session)

        if not subregions:
            click.echo("No subregions found.")
            return

        for item in subregions:
            click.echo(
                f"{item.id:<5} "
                f"{item.name:<30} "
                f"Region ID: {item.region_id:<5} "
                f"{item.wikidata_id or 'N/A'}"
            )


@subregion.command("get")
@click.argument("subregion_id", type=int)
def get_subregion_command(subregion_id: int):
    """Display a subregion by ID."""

    with get_session() as session:
        item = get_subregion(session, subregion_id)

        if item is None:
            raise click.ClickException(
                f"Subregion with ID {subregion_id} was not found."
            )

        click.echo(f"ID:           {item.id}")
        click.echo(f"Name:         {item.name}")
        click.echo(f"Region ID:    {item.region_id}")
        click.echo(
            f"Wikidata ID:  {item.wikidata_id or 'N/A'}"
        )


@subregion.command("create")
@click.option(
    "--name",
    required=True,
    help="Subregion name.",
)
@click.option(
    "--region-id",
    required=True,
    type=int,
    help="ID of the parent region.",
)
@click.option(
    "--wikidata-id",
    required=False,
    help="Wikidata ID.",
)
def create_subregion_command(
    name: str,
    region_id: int,
    wikidata_id: str | None,
):
    """Create a new subregion."""

    with get_session() as session:
        region = get_region(session, region_id)

        if region is None:
            raise click.ClickException(
                f"Region with ID {region_id} was not found."
            )

        existing = get_subregion_by_name(session, name)

        if existing is not None:
            raise click.ClickException(
                f"Subregion '{name}' already exists."
            )

        if wikidata_id:
            existing = get_subregion_by_wikidata_id(
                session,
                wikidata_id,
            )

            if existing is not None:
                raise click.ClickException(
                    f"Wikidata ID '{wikidata_id}' "
                    f"is already used by subregion "
                    f"'{existing.name}'."
                )

        item = create_subregion(
            session,
            name=name,
            wikidata_id=wikidata_id,
            region_id=region_id,
        )

        click.echo(
            f"Created subregion {item.id}: "
            f"{item.name} "
            f"(Region: {region.name})"
        )


@subregion.command("update")
@click.argument("subregion_id", type=int)
@click.option(
    "--name",
    help="New subregion name.",
)
@click.option(
    "--region-id",
    type=int,
    help="New parent region ID.",
)
@click.option(
    "--wikidata-id",
    help="New Wikidata ID.",
)
def update_subregion_command(
    subregion_id: int,
    name: str | None,
    region_id: int | None,
    wikidata_id: str | None,
):
    """Update an existing subregion."""

    if (
        name is None
        and region_id is None
        and wikidata_id is None
    ):
        raise click.UsageError(
            "Provide at least one field to update."
        )

    with get_session() as session:
        item = get_subregion(session, subregion_id)

        if item is None:
            raise click.ClickException(
                f"Subregion with ID {subregion_id} "
                f"was not found."
            )

        if name is not None:
            existing = get_subregion_by_name(
                session,
                name,
            )

            if (
                existing is not None
                and existing.id != item.id
            ):
                raise click.ClickException(
                    f"Subregion '{name}' already exists."
                )

        if wikidata_id is not None:
            existing = get_subregion_by_wikidata_id(
                session,
                wikidata_id,
            )

            if (
                existing is not None
                and existing.id != item.id
            ):
                raise click.ClickException(
                    f"Wikidata ID '{wikidata_id}' "
                    f"is already used by subregion "
                    f"'{existing.name}'."
                )

        if region_id is not None:
            region = get_region(session, region_id)

            if region is None:
                raise click.ClickException(
                    f"Region with ID {region_id} "
                    f"was not found."
                )

        update_subregion(
            session,
            item,
            name=name,
            wikidata_id=wikidata_id,
            region_id=region_id,
        )

        click.echo(
            f"Updated subregion {item.id}: {item.name}"
        )


@subregion.command("delete")
@click.argument("subregion_id", type=int)
@click.option(
    "--yes",
    is_flag=True,
    help="Skip confirmation.",
)
def delete_subregion_command(
    subregion_id: int,
    yes: bool,
):
    """Delete a subregion."""

    with get_session() as session:
        item = get_subregion(session, subregion_id)

        if item is None:
            raise click.ClickException(
                f"Subregion with ID {subregion_id} "
                f"was not found."
            )

        if not yes:
            click.confirm(
                f"Delete subregion '{item.name}'?",
                abort=True,
            )

        name = item.name

        delete_subregion(session, item)

        click.echo(
            f"Deleted subregion {subregion_id}: {name}"
        )


@subregion.command("search")
@click.argument("name")
def search_subregion_command(name: str):
    """Search subregions by name."""

    with get_session() as session:
        subregions = search_subregions(session, name)

        if not subregions:
            click.echo(
                f"No subregions found matching '{name}'."
            )
            return

        for item in subregions:
            click.echo(
                f"{item.id:<5} "
                f"{item.name:<30} "
                f"Region ID: {item.region_id:<5} "
                f"{item.wikidata_id or 'N/A'}"
            )


@subregion.command("name")
@click.argument("name")
def subregion_by_name_command(name: str):
    """Find a subregion by exact name."""

    with get_session() as session:
        item = get_subregion_by_name(
            session,
            name,
        )

        if item is None:
            raise click.ClickException(
                f"No subregion found with name '{name}'."
            )

        click.echo(f"ID:           {item.id}")
        click.echo(f"Name:         {item.name}")
        click.echo(f"Region ID:    {item.region_id}")
        click.echo(
            f"Wikidata ID:  {item.wikidata_id or 'N/A'}"
        )


@subregion.command("wikidata")
@click.argument("wikidata_id")
def subregion_by_wikidata_command(
    wikidata_id: str,
):
    """Find a subregion by Wikidata ID."""

    with get_session() as session:
        item = get_subregion_by_wikidata_id(
            session,
            wikidata_id,
        )

        if item is None:
            raise click.ClickException(
                f"No subregion found with Wikidata ID "
                f"'{wikidata_id}'."
            )

        click.echo(f"ID:           {item.id}")
        click.echo(f"Name:         {item.name}")
        click.echo(f"Region ID:    {item.region_id}")
        click.echo(
            f"Wikidata ID:  {item.wikidata_id or 'N/A'}"
        )


@subregion.command("region")
@click.argument("region_id", type=int)
def subregions_by_region_command(region_id: int):
    """List subregions belonging to a region."""

    with get_session() as session:
        region = get_region(session, region_id)

        if region is None:
            raise click.ClickException(
                f"Region with ID {region_id} was not found."
            )

        subregions = get_subregions_by_region(
            session,
            region_id,
        )

        if not subregions:
            click.echo(
                f"No subregions found for "
                f"region '{region.name}'."
            )
            return

        click.echo(
            f"Subregions of {region.name}:"
        )

        for item in subregions:
            click.echo(
                f"{item.id:<5} "
                f"{item.name:<30} "
                f"{item.wikidata_id or 'N/A'}"
            )
