
import click

@click.group()
def region():
    pass


@region.command("list")
def list_regions():
    ...


@region.command("get")
@click.argument("name")
def get_region(name):
    ...


@region.command("countries")
@click.argument("name")
def countries(name):
    ...
