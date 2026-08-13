@click.group()
def timezone():
    pass


@timezone.command("list")
def list_timezones():
    ...


@timezone.command("countries")
@click.argument("name")
def countries(name):
    ...
