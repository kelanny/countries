@click.group()
def language():
    pass


@language.command("list")
def list_languages():
    ...


@language.command("countries")
@click.argument("name")
def countries(name):
    ...
