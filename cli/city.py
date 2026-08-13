@click.group()
def city():
    pass


@city.command("list")
@click.argument("country")
def list_cities(country):
    ...


@city.command("search")
@click.argument("name")
def search(name):
    ...
