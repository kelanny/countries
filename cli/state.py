"""State CLI commands."""

import click

from database.db import get_session
from queries.state_queries import (
    create_state,
    delete_state,
    get_state,
    get_states,
    get_states_by_country,
    get_state_by_iso2,
    search_states,
    update_state,
)


@click.group()
def state():
    """Manage states."""
    pass


@state.command("list")
def list_states():
    """List all states."""

    with get_session() as session:
        states = get_states(session)

        if not states:
            click.echo("No states found.")
            return

        for item in states:
            click.echo(
                f"{item.id:<5} "
                f"{item.name:<30} "
                f"{item.iso2 or 'N/A':<8} "
                f"{item.country_code:<8} "
                f"{item.state_type or 'N/A'}"
            )


@state.command("get")
@click.argument("state_id", type=int)
def get_state_command(state_id: int):
    """Display a state by ID."""

    with get_session() as session:
        item = get_state(session, state_id)

        if item is None:
            raise click.ClickException(
                f"State with ID {state_id} was not found."
            )

        click.echo(f"ID:            {item.id}")
        click.echo(f"Name:          {item.name}")
        click.echo(f"ISO2:          {item.iso2 or 'N/A'}")
        click.echo(f"Country:       {item.country_code}")
        click.echo(f"State Type:    {item.state_type or 'N/A'}")


@state.command("create")
@click.option(
    "--name",
    required=True,
    help="State name.",
)
@click.option(
    "--iso2",
    required=False,
    help="State ISO2/code.",
)
@click.option(
    "--country",
    "country_code",
    required=True,
    help="Country code.",
)
@click.option(
    "--type",
    "state_type",
    required=False,
    help="Administrative division type.",
)
def create_state_command(
    name: str,
    iso2: str | None,
    country_code: str,
    state_type: str | None,
):
    """Create a new state."""

    with get_session() as session:
        item = create_state(
            session,
            name=name,
            iso2=iso2,
            country_code=country_code,
            state_type=state_type,
        )

        click.echo(
            f"Created state {item.id}: {item.name}"
        )


@state.command("update")
@click.argument("state_id", type=int)
@click.option("--name", help="New state name.")
@click.option("--iso2", help="New state ISO2/code.")
@click.option("--country", "country_code")
@click.option("--type", "state_type")
def update_state_command(
    state_id: int,
    name: str | None,
    iso2: str | None,
    country_code: str | None,
    state_type: str | None,
):
    """Update an existing state."""

    if all(
        value is None
        for value in (
            name,
            iso2,
            country_code,
            state_type,
        )
    ):
        raise click.UsageError(
            "Provide at least one field to update."
        )

    with get_session() as session:
        item = get_state(session, state_id)

        if item is None:
            raise click.ClickException(
                f"State with ID {state_id} was not found."
            )

        update_state(
            session,
            item,
            name=name,
            iso2=iso2,
            country_code=country_code,
            state_type=state_type,
        )

        click.echo(
            f"Updated state {item.id}: {item.name}"
        )


@state.command("delete")
@click.argument("state_id", type=int)
@click.option(
    "--yes",
    is_flag=True,
    help="Skip confirmation.",
)
def delete_state_command(
    state_id: int,
    yes: bool,
):
    """Delete a state."""

    with get_session() as session:
        item = get_state(session, state_id)

        if item is None:
            raise click.ClickException(
                f"State with ID {state_id} was not found."
            )

        if not yes:
            click.confirm(
                f"Delete state '{item.name}'?",
                abort=True,
            )

        name = item.name

        delete_state(session, item)

        click.echo(
            f"Deleted state {state_id}: {name}"
        )


@state.command("search")
@click.argument("name")
def search_state_command(name: str):
    """Search states by name."""

    with get_session() as session:
        states = search_states(session, name)

        if not states:
            click.echo(
                f"No states found matching '{name}'."
            )
            return

        for item in states:
            click.echo(
                f"{item.id:<5} "
                f"{item.name:<30} "
                f"{item.country_code:<8}"
            )


@state.command("country")
@click.argument("country_code")
def states_by_country_command(country_code: str):
    """List states belonging to a country."""

    with get_session() as session:
        states = get_states_by_country(
            session,
            country_code,
        )

        if not states:
            click.echo(
                f"No states found for country "
                f"'{country_code}'."
            )
            return

        for item in states:
            click.echo(
                f"{item.id:<5} "
                f"{item.name:<30} "
                f"{item.iso2 or 'N/A':<8} "
                f"{item.state_type or 'N/A'}"
            )


@state.command("iso2")
@click.argument("iso2")
def state_by_iso2_command(iso2: str):
    """Find a state by ISO2/code."""

    with get_session() as session:
        item = get_state_by_iso2(
            session,
            iso2,
        )

        if item is None:
            raise click.ClickException(
                f"No state found with ISO2 '{iso2}'."
            )

        click.echo(f"ID:          {item.id}")
        click.echo(f"Name:        {item.name}")
        click.echo(f"ISO2:        {item.iso2}")
        click.echo(f"Country:     {item.country_code}")
        click.echo(
            f"State Type:  "
            f"{item.state_type or 'N/A'}"
        )
