"""Country CLI commands."""

import click

from database.db import get_session

from queries.country_queries import (
    count_countries,
    get_country,
    get_country_by_iso2,
    get_country_by_iso3,
    list_countries,
    search_countries,
)

from .config import (
        section_title as title,
        section_separator as separator,
        section_boundary as boundary
        )

#from .validators import (
#        validate_iso2,
#        validate_iso3,
#        optional_string,
#        )


def validate_iso2(value: str) -> str:
    """Validate and normalize an ISO2 code."""
    value = value.strip().upper()

    if len(value) != 2:
        raise click.BadParameter(
            "ISO2 must contain exactly 2 characters.",
            param_hint="--iso2",
        )

    if not value.isalpha():
        raise click.BadParameter(
            "ISO2 must contain letters only.",
            param_hint="--iso2",
        )

    return value


def validate_iso3(value: str) -> str:
    """Validate and normalize an ISO3 code."""
    value = value.strip().upper()

    if len(value) != 3:
        raise click.BadParameter(
            "ISO3 must contain exactly 3 characters.",
            param_hint="--iso3",
        )

    if not value.isalpha():
        raise click.BadParameter(
            "ISO3 must contain letters only.",
            param_hint="--iso3",
        )

    return value


def optional_string(value: str | None) -> str | None:
    """Convert an empty optional string to None."""
    if value is None:
        return None

    value = value.strip()

    return value if value else None


@click.group()
def country() -> None:
    """Country commands."""
    pass


@country.command("list")
def list_command() -> None:
    """List all countries."""
    title("List of countries")

    for country in list_countries():
        separator()
        click.echo(country.name)


@country.command("count")
def count_command() -> None:
    """Show total number of countries."""
    click.echo(count_countries())


@country.command("get")
@click.argument("name")
def get_command(name: str) -> None:
    """Get a country by name."""
    country = get_country(name)
    
    title(f"{'Country Info':^10}")
    if country is None:
        click.echo("Country not found.")
        return
    
    click.echo(
            f"Name: {country.name}\n"
            f"ISO2: {country.iso2}\n"
            f"ISO3: {country.iso3}\n"
            f"Phone Code: {country.phonecode}\n"
            f"Capital City: {country.capital}\n"

            f"Population: {country.population:,}\n"
            f"GDP (Billion USD): {country.gdp:,}\n"
            f"No of States: {len(country.states)}\n"
            f"Land Mass (Sq KM): {country.area_sq_km:,}\n"
            f"Sub Region: {country.subregion.name}\n"
            f"Region: {country.subregion.region.name}\n"
            f"WikiData ID: {country.wikidata_id}"
            )
    separator()
    boundary()


@country.command("iso2")
@click.argument("code")
def iso2_command(code: str) -> None:
    """Lookup a country by ISO2."""
    country = get_country_by_iso2(session, code.upper())
    title("Country Info")
    if country is None:
        click.echo("Country not found.")
        return

    click.echo(
            f"Name: {country.name}\n"
            f"ISO2: {country.iso2}\n"
            f"ISO3: {country.iso3}\n"
            f"Phone Code: {country.phonecode}\n"
            f"Capital City: {country.capital}\n"
            f"Population: {country.population:,}\n"
            f"GDP (Billion USD): {country.gdp:,}\n"
            f"No of States: {len(country.states)}\n"
            f"Land Mass (Sq KM): {country.area_sq_km:,}\n"
            f"Sub Region: {country.subregion.name}\n"
            f"Region: {country.subregion.region.name}\n"
            f"WikiData ID: {country.wikidata_id}"
            )
    separator()
    boundary()

@country.command("iso3")
@click.argument("code")
def iso3_command(code: str) -> None:
    """Lookup a country by ISO3."""
    country = get_country_by_iso3(session, code.upper())
    title("Country Info")
    if country is None:
        click.echo("Country not found.")
        return

    click.echo(
            f"Name: {country.name}\n"
            f"ISO2: {country.iso2}\n"
            f"ISO3: {country.iso3}\n"
            f"Phone Code: {country.phonecode}\n"
            f"Capital City: {country.capital}\n"
            f"Population: {country.population:,}\n"
            f"GDP (Billion USD): {country.gdp:,}\n"
            f"No of States: {len(country.states)}\n"
            f"Land Mass (Sq KM): {country.area_sq_km:,}\n"
            f"Sub Region: {country.subregion.name}\n"
            f"Region: {country.subregion.region.name}\n"
            f"WikiData ID: {country.wikidata_id}"
            )
    separator()
    boundary()


@country.command("search")
@click.argument("text")
def search_command(text: str) -> None:
    """Search countries."""
    title(f"Countries from keyword: {text}")
    for country in search_countries(text):
        click.echo(
            f"Name: {country.name}\n"
            f"ISO2: {country.iso2}\n"
            f"ISO3: {country.iso3}\n"
            f"Phone Code: {country.phonecode}\n"
            f"Capital City: {country.capital}\n"
            f"Population: {country.population:,}\n"
            f"GDP (Billion USD): {country.gdp:,}\n"
            f"No of States: {len(country.states)}\n"
            f"Land Mass (Sq KM): {country.area_sq_km:,}\n"
            f"Sub Region: {country.subregion.name}\n"
            f"Region: {country.subregion.region.name}\n"
            f"WikiData ID: {country.wikidata_id}"
            )
        separator()
    boundary()


@country.command("create")
@click.option("--name", required=True, help="Country name.")
@click.option("--iso2", required=True, help="ISO 3166-1 alpha-2 code.")
@click.option("--iso3", required=True, help="ISO 3166-1 alpha-3 code.")
@click.option("--numeric-code", type=int)
@click.option("--phonecode")
@click.option("--capital")
@click.option("--tld")
@click.option("--native-name")
@click.option("--nationality")
@click.option("--population", type=int)
@click.option("--gdp", type=float)
@click.option("--area", "area_sq_km", type=float)
@click.option("--postal-code-format")
@click.option("--postal-code-regex")
@click.option("--latitude", type=float)
@click.option("--longitude", type=float)
@click.option("--emoji")
@click.option("--emoji-u", "emoji_u")
@click.option("--wikidata-id", "wikidata_id")
@click.option("--subregion-id", type=int)
@click.option("--currency-id", type=int)
def create(
    name: str,
    iso2: str,
    iso3: str,
    numeric_code: int | None,
    phonecode: str | None,
    capital: str | None,
    tld: str | None,
    native_name: str | None,
    nationality: str | None,
    population: int | None,
    gdp: float | None,
    area_sq_km: float | None,
    postal_code_format: str | None,
    postal_code_regex: str | None,
    latitude: float | None,
    longitude: float | None,
    emoji: str | None,
    emoji_u: str | None,
    wikidata_id: str | None,
    subregion_id: int | None,
    currency_id: int | None,
) -> None:
    """Create a new country."""

    name = name.strip()

    if not name:
        raise click.BadParameter(
            "Country name cannot be empty.",
            param_hint="--name",
        )

    iso2 = validate_iso2(iso2)
    iso3 = validate_iso3(iso3)

    if latitude is not None and not -90 <= latitude <= 90:
        raise click.BadParameter(
            "Latitude must be between -90 and 90.",
            param_hint="--latitude",
        )

    if longitude is not None and not -180 <= longitude <= 180:
        raise click.BadParameter(
            "Longitude must be between -180 and 180.",
            param_hint="--longitude",
        )

    if population is not None and population < 0:
        raise click.BadParameter(
            "Population cannot be negative.",
            param_hint="--population",
        )

    if gdp is not None and gdp < 0:
        raise click.BadParameter(
            "GDP cannot be negative.",
            param_hint="--gdp",
        )

    if area_sq_km is not None and area_sq_km < 0:
        raise click.BadParameter(
            "Area cannot be negative.",
            param_hint="--area",
        )

    session = get_session()

    try:
        if get_country_by_iso2(session, iso2):
            raise click.ClickException(
                f"ISO2 '{iso2}' already exists."
            )

        if get_country_by_iso3(session, iso3):
            raise click.ClickException(
                f"ISO3 '{iso3}' already exists."
            )

        data = {
            "name": name,
            "iso2": iso2,
            "iso3": iso3,
            "numeric_code": numeric_code,
            "phonecode": optional_string(phonecode),
            "capital": optional_string(capital),
            "tld": optional_string(tld),
            "native_name": optional_string(native_name),
            "nationality": optional_string(nationality),
            "population": population,
            "gdp": gdp,
            "area_sq_km": area_sq_km,
            "postal_code_format": optional_string(
                postal_code_format
            ),
            "postal_code_regex": optional_string(
                postal_code_regex
            ),
            "latitude": latitude,
            "longitude": longitude,
            "emoji": optional_string(emoji),
            "emoji_u": optional_string(emoji_u),
            "wikidata_id": optional_string(wikidata_id),
            "subregion_id": subregion_id,
            "currency_id": currency_id,
        }

        click.echo()
        click.echo("Country to create:")
        boundary()

        click.echo(f"Name:         {name}")
        click.echo(f"ISO2:         {iso2}")
        click.echo(f"ISO3:         {iso3}")
        click.echo(f"Capital:      {capital or '-'}")
        click.echo(f"Population:   {population or '-'}")
        click.echo(f"GDP:          {gdp or '-'}")
        click.echo(f"Area:         {area_sq_km or '-'}")

        boundary()

        if not click.confirm("Create this country?"):
            click.echo("Creation cancelled.")
            return

        result = create_country(
            session,
            **data,
        )

        click.echo()
        click.secho(
            "Country created successfully.",
            fg="green",
        )

        print_country(result)

    except click.ClickException:
        session.rollback()
        raise

    except Exception as exc:
        session.rollback()

        raise click.ClickException(
            f"Failed to create country: {exc}"
        ) from exc

    finally:
        session.close()
