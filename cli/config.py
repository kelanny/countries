import click
from pathlib import Path

# Root Directory
#BASE_DIR = Path("/kenya")


def section_title(title):
    click.echo()
    click.echo("=" * 45)
    click.echo(title.upper())
    click.echo("=" * 45)
    click.echo()


def section_separator():
    click.echo("-" * 45)


def section_boundary():
    click.echo("=" * 45)
    click.echo()
