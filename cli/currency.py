@click.group()
def currency():
    pass


@currency.command("list")
def list_currency():
    ...


@currency.command("get")
@click.argument("code")
def get_currency(code):
    ...


@currency.command("countries")
@click.argument("code")
def countries(code):
    ...
