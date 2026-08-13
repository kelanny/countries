"""Click CLI for economic statistics."""

from __future__ import annotations

from pathlib import Path

import click

from database.db import get_session

from plotting.economic_statistics import (
    plot_ranking,
    plot_compare_gdp,
    plot_compare_gdp_growth,
    plot_compare_gdp_per_capita,
    plot_compare_gdp_ppp,
    plot_compare_gni,
    plot_gdp,
    plot_gdp_growth,
    plot_gdp_per_capita,
    plot_gdp_per_capita_ppp,
    plot_gdp_ppp,
    plot_gni,
    plot_gni_per_capita,
    plot_gni_per_capita_ppp,
    save_figure,
)

from queries.economic_statistic_queries import (
    get_economic_ranking,
    create_economic_statistic,
    delete_economic_statistic,
    get_by_country_name,
    get_by_iso2,
    get_by_iso3,
    get_by_iso3_codes,
    get_by_year,
    get_economic_statistic,
    get_latest_by_iso3,
    list_economic_statistics,
    update_economic_statistic,
)

# ============================================================
# HELPERS
# ============================================================

def boundary():
    """Print a separator."""

    click.echo("-" * 80)


def display_statistic(statistic):
    """Display a single economic statistic."""

    click.echo(
        f"ID: {statistic.id}\n"
        f"Country ISO3: {statistic.country_iso3}\n"
        f"Year: {statistic.year}\n"
        f"GDP: {statistic.gdp_usd:,}\n"
        f"GDP Per Capita: "
        f"{statistic.gdp_per_capita_usd:,}\n"
        f"GDP PPP: {statistic.gdp_ppp_usd:,}\n"
        f"GDP Per Capita PPP: "
        f"{statistic.gdp_per_capita_ppp_usd:,}\n"
        f"GDP Growth: "
        f"{statistic.gdp_growth_percent}%\n"
        f"GNI: {statistic.gni_usd:,}\n"
        f"GNI Per Capita: "
        f"{statistic.gni_per_capita_usd:,}\n"
        f"GNI Per Capita PPP: "
        f"{statistic.gni_per_capita_ppp_usd:,}"
    )


def display_list(statistics):
    """Display multiple statistics."""

    if not statistics:
        click.echo("No economic statistics found.")
        return

    for statistic in statistics:
        click.echo(
            f"{statistic.id:<6}"
            f"{statistic.country_iso3:<8}"
            f"{statistic.year:<8}"
            f"{statistic.gdp_usd}"
        )


# ============================================================
# COMMAND GROUP
# ============================================================

@click.group(name="economic-statistic")
def economic_statistic():
    """Manage country economic statistics."""

    pass


# ============================================================
# CREATE
# ============================================================

@economic_statistic.command("create")
@click.option("--iso3", required=True)
@click.option("--year", required=True, type=int)
@click.option("--gdp", type=float)
@click.option("--gdp-per-capita", type=float)
@click.option("--gdp-ppp", type=float)
@click.option("--gdp-per-capita-ppp", type=float)
@click.option("--gdp-growth", type=float)
@click.option("--gni", type=float)
@click.option("--gni-per-capita", type=float)
@click.option("--gni-per-capita-ppp", type=float)
def create(
    iso3,
    year,
    gdp,
    gdp_per_capita,
    gdp_ppp,
    gdp_per_capita_ppp,
    gdp_growth,
    gni,
    gni_per_capita,
    gni_per_capita_ppp,
):
    """Create an economic statistic."""

    with get_session() as session:
        try:
            statistic = create_economic_statistic(
                session,
                country_iso3=iso3,
                year=year,
                gdp_usd=gdp,
                gdp_per_capita_usd=gdp_per_capita,
                gdp_ppp_usd=gdp_ppp,
                gdp_per_capita_ppp_usd=gdp_per_capita_ppp,
                gdp_growth_percent=gdp_growth,
                gni_usd=gni,
                gni_per_capita_usd=gni_per_capita,
                gni_per_capita_ppp_usd=gni_per_capita_ppp,
            )

        except ValueError as exc:
            raise click.ClickException(str(exc))

    click.echo(
        f"Created economic statistic #{statistic.id}."
    )


# ============================================================
# GET
# ============================================================

@economic_statistic.command("get")
@click.argument("statistic_id", type=int)
def get(statistic_id):
    """Get an economic statistic by ID."""

    with get_session() as session:
        statistic = get_economic_statistic(
            session,
            statistic_id,
        )

        if statistic is None:
            raise click.ClickException(
                f"Economic statistic "
                f"{statistic_id} not found."
            )

        display_statistic(statistic)


# ============================================================
# LIST
# ============================================================

@economic_statistic.command("list")
@click.option(
    "--limit",
    type=int,
    default=50,
    show_default=True,
)
def list_command(limit):
    """List economic statistics."""

    with get_session() as session:
        statistics = list_economic_statistics(
            session,
            limit=limit,
        )

        display_list(statistics)


# ============================================================
# BY COUNTRY NAME
# ============================================================

@economic_statistic.command("country")
@click.argument("name")
@click.option("--year", type=int)
def country(name, year):
    """Get statistics by country name."""

    with get_session() as session:
        result = get_by_country_name(
            session,
            name,
            year,
        )

        if result is None:
            raise click.ClickException(
                f"No statistics found for "
                f"country '{name}'."
            )

        if isinstance(result, list):
            display_list(result)
        else:
            display_statistic(result)


# ============================================================
# BY ISO3
# ============================================================

@economic_statistic.command("iso3")
@click.argument("iso3")
@click.option("--year", type=int)
def iso3(iso3, year):
    """Get statistics by ISO3 country code."""

    with get_session() as session:
        result = get_by_iso3(
            session,
            iso3,
            year,
        )

        if result is None:
            raise click.ClickException(
                f"No statistics found for "
                f"ISO3 '{iso3.upper()}'."
            )

        if isinstance(result, list):
            display_list(result)
        else:
            display_statistic(result)


# ============================================================
# BY ISO2
# ============================================================

@economic_statistic.command("iso2")
@click.argument("iso2")
@click.option("--year", type=int)
def iso2(iso2, year):
    """Get statistics by ISO2 country code."""

    with get_session() as session:
        result = get_by_iso2(
            session,
            iso2,
            year,
        )

        if result is None:
            raise click.ClickException(
                f"No statistics found for "
                f"ISO2 '{iso2.upper()}'."
            )

        if isinstance(result, list):
            display_list(result)
        else:
            display_statistic(result)


# ============================================================
# BY YEAR
# ============================================================

@economic_statistic.command("year")
@click.argument("year", type=int)
def year(year):
    """Get statistics for a year."""

    with get_session() as session:
        statistics = get_by_year(
            session,
            year,
        )

        if not statistics:
            raise click.ClickException(
                f"No statistics found for {year}."
            )

        display_list(statistics)


# ============================================================
# LATEST
# ============================================================

@economic_statistic.command("latest")
@click.argument("iso3")
def latest(iso3):
    """Get the latest statistics for a country."""

    with get_session() as session:
        statistic = get_latest_by_iso3(
            session,
            iso3,
        )

        if statistic is None:
            raise click.ClickException(
                f"No statistics found for "
                f"'{iso3.upper()}'."
            )

        display_statistic(statistic)


# ============================================================
# UPDATE
# ============================================================

@economic_statistic.command("update")
@click.argument("statistic_id", type=int)
@click.option("--year", type=int)
@click.option("--gdp", type=float)
@click.option("--gdp-per-capita", type=float)
@click.option("--gdp-ppp", type=float)
@click.option("--gdp-per-capita-ppp", type=float)
@click.option("--gdp-growth", type=float)
@click.option("--gni", type=float)
@click.option("--gni-per-capita", type=float)
@click.option("--gni-per-capita-ppp", type=float)
def update(
    statistic_id,
    year,
    gdp,
    gdp_per_capita,
    gdp_ppp,
    gdp_per_capita_ppp,
    gdp_growth,
    gni,
    gni_per_capita,
    gni_per_capita_ppp,
):
    """Update an economic statistic."""

    with get_session() as session:
        statistic = update_economic_statistic(
            session,
            statistic_id,
            year=year,
            gdp_usd=gdp,
            gdp_per_capita_usd=gdp_per_capita,
            gdp_ppp_usd=gdp_ppp,
            gdp_per_capita_ppp_usd=gdp_per_capita_ppp,
            gdp_growth_percent=gdp_growth,
            gni_usd=gni,
            gni_per_capita_usd=gni_per_capita,
            gni_per_capita_ppp_usd=gni_per_capita_ppp,
        )

        if statistic is None:
            raise click.ClickException(
                f"Economic statistic "
                f"{statistic_id} not found."
            )

        click.echo(
            f"Updated economic statistic "
            f"#{statistic_id}."
        )


# ============================================================
# DELETE
# ============================================================

@economic_statistic.command("delete")
@click.argument("statistic_id", type=int)
@click.option(
    "--yes",
    is_flag=True,
    help="Skip confirmation.",
)
def delete(statistic_id, yes):
    """Delete an economic statistic."""

    with get_session() as session:
        statistic = get_economic_statistic(
            session,
            statistic_id,
        )

        if statistic is None:
            raise click.ClickException(
                f"Economic statistic "
                f"{statistic_id} not found."
            )

        if not yes:
            click.confirm(
                f"Delete economic statistic "
                f"#{statistic_id} "
                f"({statistic.country_iso3}, "
                f"{statistic.year})?",
                abort=True,
            )

        delete_economic_statistic(
            session,
            statistic_id,
        )

        click.echo(
            f"Deleted economic statistic "
            f"#{statistic_id}."
        )


# ============================================================
# PLOTTING GROUP
# ============================================================

@economic_statistic.group("plot")
def plot():
    """Plot economic statistics."""

    pass


# ============================================================
# PLOTTING HELPER
# ============================================================

def _get_plot_data(
    iso3: str,
    start_year: int | None,
    end_year: int | None,
):
    """
    Fetch and filter economic statistics for plotting.
    """

    iso3 = iso3.strip().upper()

    if (
        start_year is not None
        and end_year is not None
        and start_year > end_year
    ):
        raise click.ClickException(
            "Start year cannot be greater than end year."
        )

    with get_session() as session:
        statistics = get_by_iso3(
            session,
            iso3,
        )

    if not statistics:
        raise click.ClickException(
            f"No economic statistics found "
            f"for ISO3 '{iso3}'."
        )

    if start_year is not None:
        statistics = [
            statistic
            for statistic in statistics
            if statistic.year >= start_year
        ]

    if end_year is not None:
        statistics = [
            statistic
            for statistic in statistics
            if statistic.year <= end_year
        ]

    if not statistics:
        raise click.ClickException(
            f"No economic statistics found "
            f"for '{iso3}' in the requested "
            f"year range."
        )

    return statistics


def _get_comparison_data(
    countries: str,
    start_year: int | None,
    end_year: int | None,
):
    """Fetch economic statistics for multiple countries."""

    iso3_codes = [
        code.strip().upper()
        for code in countries.split(",")
        if code.strip()
    ]

    if not iso3_codes:
        raise click.ClickException(
            "At least one ISO3 country code is required."
        )

    if len(iso3_codes) < 2:
        raise click.ClickException(
            "Comparison requires at least two countries."
        )

    if (
        start_year is not None
        and end_year is not None
        and start_year > end_year
    ):
        raise click.ClickException(
            "Start year cannot be greater than end year."
        )

    with get_session() as session:
        statistics = get_by_iso3_codes(
            session,
            iso3_codes,
        )

    if not statistics:
        raise click.ClickException(
            "No economic statistics found "
            "for the requested countries."
        )

    return statistics


RANKING_CONFIG = {
    "gdp": {
        "metric": "gdp_usd",
        "title": "GDP Ranking",
        "xlabel": "GDP (USD)",
        "formatter": "usd",
    },
    "gdp-per-capita": {
        "metric": "gdp_per_capita_usd",
        "title": "GDP Per Capita Ranking",
        "xlabel": "GDP Per Capita (USD)",
        "formatter": "usd",
    },
    "gdp-ppp": {
        "metric": "gdp_ppp_usd",
        "title": "GDP PPP Ranking",
        "xlabel": "GDP PPP (USD)",
        "formatter": "usd",
    },
    "gdp-per-capita-ppp": {
        "metric": "gdp_per_capita_ppp_usd",
        "title": "GDP Per Capita PPP Ranking",
        "xlabel": "GDP Per Capita PPP (USD)",
        "formatter": "usd",
    },
    "gdp-growth": {
        "metric": "gdp_growth_percent",
        "title": "GDP Growth Ranking",
        "xlabel": "GDP Growth (%)",
        "formatter": "percentage",
    },
    "gni": {
        "metric": "gni_usd",
        "title": "GNI Ranking",
        "xlabel": "GNI (USD)",
        "formatter": "usd",
    },
    "gni-per-capita": {
        "metric": "gni_per_capita_usd",
        "title": "GNI Per Capita Ranking",
        "xlabel": "GNI Per Capita (USD)",
        "formatter": "usd",
    },
    "gni-per-capita-ppp": {
        "metric": "gni_per_capita_ppp_usd",
        "title": "GNI Per Capita PPP Ranking",
        "xlabel": "GNI Per Capita PPP (USD)",
        "formatter": "usd",
    },
}


def _handle_plot(
    plot_function,
    *,
    iso3: str,
    start_year: int | None,
    end_year: int | None,
    save: str | None,
    dpi: int,
):
    """
    Common handler for economic-statistic plots.
    """

    statistics = _get_plot_data(
        iso3,
        start_year,
        end_year,
    )

    figure = plot_function(
        statistics,
        country_name=iso3.upper(),
        show=save is None,
    )

    if save:
        filepath = Path(save)

        filepath.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        save_figure(
            figure,
            str(filepath),
            dpi=dpi,
        )

        click.echo(
            f"Plot saved to: {filepath}"
        )


def _handle_comparison_plot(
    plot_function,
    *,
    countries: str,
    start_year: int | None,
    end_year: int | None,
    save: str | None,
    dpi: int,
):
    """Common handler for comparison plots."""

    statistics = _get_comparison_data(
        countries,
        start_year,
        end_year,
    )

    figure = plot_function(
        statistics,
        start_year=start_year,
        end_year=end_year,
        show=save is None,
    )

    if save:
        filepath = Path(save)

        filepath.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        save_figure(
            figure,
            str(filepath),
            dpi=dpi,
        )

        click.echo(
            f"Plot saved to: {filepath}"
        )


def _handle_ranking_plot(
    *,
    metric: str,
    title: str,
    xlabel: str,
    year: int,
    region: str | None,
    subregion: str | None,
    limit: int,
    bottom: bool,
    save: str | None,
    dpi: int,
    formatter_type: str,
):
    """Fetch and plot an economic ranking."""

    if region and subregion:
        raise click.ClickException(
            "Use either --region or --subregion, "
            "not both."
        )

    with get_session() as session:

        rankings = get_economic_ranking(
            session,
            year=year,
            metric=metric,
            region=region,
            subregion=subregion,
            limit=limit,
            descending=not bottom,
        )

    if not rankings:
        raise click.ClickException(
            "No economic data found for "
            "the requested filters."
        )


    # Build a contextual title.
    context = []

    if subregion:
        context.append(subregion)

    elif region:
        context.append(region)

    context.append(str(year))

    full_title = (
        f"{title} — "
        f"{' — '.join(context)}"
    )

    figure = plot_ranking(
        rankings,
        metric=metric,
        title=full_title,
        xlabel=xlabel,
        formatter_type=formatter_type,
        show=save is None,
    )

    if save:

        filepath = Path(save)

        filepath.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        save_figure(
            figure,
            str(filepath),
            dpi=dpi,
        )

        click.echo(
            f"Plot saved to: {filepath}"
        )

# ============================================================
# COMMON PLOT OPTIONS
# ============================================================

def plot_options(function):
    """Apply common plotting options."""

    function = click.option(
        "--dpi",
        type=int,
        default=300,
        show_default=True,
        help="Resolution when saving the plot.",
    )(function)

    function = click.option(
        "--save",
        type=click.Path(
            dir_okay=False,
            writable=True,
        ),
        help="Save the plot to a file instead of displaying it.",
    )(function)

    function = click.option(
        "--end-year",
        type=int,
        help="Last year to include.",
    )(function)

    function = click.option(
        "--start-year",
        type=int,
        help="First year to include.",
    )(function)

    function = click.option(
        "--iso3",
        required=True,
        help="Country ISO3 code.",
    )(function)

    return function

def comparison_plot_options(function):
    """Apply common comparison plotting options."""

    function = click.option(
        "--dpi",
        type=int,
        default=300,
        show_default=True,
    )(function)

    function = click.option(
        "--save",
        type=click.Path(
            dir_okay=False,
            writable=True,
        ),
    )(function)

    function = click.option(
        "--end-year",
        type=int,
    )(function)

    function = click.option(
        "--start-year",
        type=int,
    )(function)

    function = click.option(
        "--countries",
        required=True,
        help="Comma-separated ISO3 country codes.",
    )(function)

    return function


def ranking_options(function):
    """Apply common ranking options."""

    function = click.option(
        "--bottom",
        is_flag=True,
        help="Rank from lowest to highest.",
    )(function)

    function = click.option(
        "--limit",
        type=click.IntRange(min=1),
        default=10,
        show_default=True,
        help="Number of countries to display.",
    )(function)

    function = click.option(
        "--subregion",
        type=str,
        help="Filter by subregion.",
    )(function)

    function = click.option(
        "--region",
        type=str,
        help="Filter by region.",
    )(function)

    function = click.option(
        "--year",
        type=int,
        required=True,
        help="Year to rank.",
    )(function)

    function = click.option(
        "--save",
        type=click.Path(
            dir_okay=False,
            writable=True,
        ),
        help="Save the plot instead of displaying it.",
    )(function)

    function = click.option(
        "--dpi",
        type=int,
        default=300,
        show_default=True,
        help="Resolution when saving.",
    )(function)

    return function

# ============================================================
# GDP PLOT
# ============================================================

@plot.command("gdp")
@plot_options
def plot_gdp_command(
    iso3,
    start_year,
    end_year,
    save,
    dpi,
):
    """Plot GDP over time."""

    _handle_plot(
        plot_gdp,
        iso3=iso3,
        start_year=start_year,
        end_year=end_year,
        save=save,
        dpi=dpi,
    )


# ============================================================
# GDP PER CAPITA PLOT
# ============================================================

@plot.command("gdp-per-capita")
@plot_options
def plot_gdp_per_capita_command(
    iso3,
    start_year,
    end_year,
    save,
    dpi,
):
    """Plot GDP per capita over time."""

    _handle_plot(
        plot_gdp_per_capita,
        iso3=iso3,
        start_year=start_year,
        end_year=end_year,
        save=save,
        dpi=dpi,
    )


# ============================================================
# GDP PPP PLOT
# ============================================================

@plot.command("gdp-ppp")
@plot_options
def plot_gdp_ppp_command(
    iso3,
    start_year,
    end_year,
    save,
    dpi,
):
    """Plot GDP at PPP over time."""

    _handle_plot(
        plot_gdp_ppp,
        iso3=iso3,
        start_year=start_year,
        end_year=end_year,
        save=save,
        dpi=dpi,
    )


# ============================================================
# GDP PER CAPITA PPP PLOT
# ============================================================

@plot.command("gdp-per-capita-ppp")
@plot_options
def plot_gdp_per_capita_ppp_command(
    iso3,
    start_year,
    end_year,
    save,
    dpi,
):
    """Plot GDP per capita at PPP over time."""

    _handle_plot(
        plot_gdp_per_capita_ppp,
        iso3=iso3,
        start_year=start_year,
        end_year=end_year,
        save=save,
        dpi=dpi,
    )


# ============================================================
# GDP GROWTH PLOT
# ============================================================

@plot.command("gdp-growth")
@plot_options
def plot_gdp_growth_command(
    iso3,
    start_year,
    end_year,
    save,
    dpi,
):
    """Plot GDP growth over time."""

    _handle_plot(
        plot_gdp_growth,
        iso3=iso3,
        start_year=start_year,
        end_year=end_year,
        save=save,
        dpi=dpi,
    )


# ============================================================
# GNI PLOT
# ============================================================

@plot.command("gni")
@plot_options
def plot_gni_command(
    iso3,
    start_year,
    end_year,
    save,
    dpi,
):
    """Plot GNI over time."""

    _handle_plot(
        plot_gni,
        iso3=iso3,
        start_year=start_year,
        end_year=end_year,
        save=save,
        dpi=dpi,
    )


# ============================================================
# GNI PER CAPITA PLOT
# ============================================================

@plot.command("gni-per-capita")
@plot_options
def plot_gni_per_capita_command(
    iso3,
    start_year,
    end_year,
    save,
    dpi,
):
    """Plot GNI per capita over time."""

    _handle_plot(
        plot_gni_per_capita,
        iso3=iso3,
        start_year=start_year,
        end_year=end_year,
        save=save,
        dpi=dpi,
    )


# ============================================================
# GNI PER CAPITA PPP PLOT
# ============================================================

@plot.command("gni-per-capita-ppp")
@plot_options
def plot_gni_per_capita_ppp_command(
    iso3,
    start_year,
    end_year,
    save,
    dpi,
):
    """Plot GNI per capita at PPP over time."""

    _handle_plot(
        plot_gni_per_capita_ppp,
        iso3=iso3,
        start_year=start_year,
        end_year=end_year,
        save=save,
        dpi=dpi,
    )


# ============================================================
# COMPARE GDP
# ============================================================

@plot.command("compare-gdp")
@comparison_plot_options
def compare_gdp(
    countries,
    start_year,
    end_year,
    save,
    dpi,
):
    """Compare GDP across countries."""

    _handle_comparison_plot(
        plot_compare_gdp,
        countries=countries,
        start_year=start_year,
        end_year=end_year,
        save=save,
        dpi=dpi,
    )


# ============================================================
# COMPARE GDP PER CAPITA
# ============================================================

@plot.command("compare-gdp-per-capita")
@comparison_plot_options
def compare_gdp_per_capita(
    countries,
    start_year,
    end_year,
    save,
    dpi,
):
    """Compare GDP per capita across countries."""

    _handle_comparison_plot(
        plot_compare_gdp_per_capita,
        countries=countries,
        start_year=start_year,
        end_year=end_year,
        save=save,
        dpi=dpi,
    )


# ============================================================
# COMPARE GDP GROWTH
# ============================================================

@plot.command("compare-gdp-growth")
@comparison_plot_options
def compare_gdp_growth(
    countries,
    start_year,
    end_year,
    save,
    dpi,
):
    """Compare GDP growth across countries."""

    _handle_comparison_plot(
        plot_compare_gdp_growth,
        countries=countries,
        start_year=start_year,
        end_year=end_year,
        save=save,
        dpi=dpi,
    )


# ============================================================
# COMPARE GDP PPP
# ============================================================

@plot.command("compare-gdp-ppp")
@comparison_plot_options
def compare_gdp_ppp(
    countries,
    start_year,
    end_year,
    save,
    dpi,
):
    """Compare GDP at PPP across countries."""

    _handle_comparison_plot(
        plot_compare_gdp_ppp,
        countries=countries,
        start_year=start_year,
        end_year=end_year,
        save=save,
        dpi=dpi,
    )


# ============================================================
# COMPARE GNI
# ============================================================

@plot.command("compare-gni")
@comparison_plot_options
def compare_gni(
    countries,
    start_year,
    end_year,
    save,
    dpi,
):
    """Compare GNI across countries."""

    _handle_comparison_plot(
        plot_compare_gni,
        countries=countries,
        start_year=start_year,
        end_year=end_year,
        save=save,
        dpi=dpi,
    )

@plot.command("gdp-ranking")
@ranking_options
def gdp_ranking(
    year,
    region,
    subregion,
    limit,
    bottom,
    save,
    dpi,
):
    """Rank countries by GDP."""

    _handle_ranking_plot(
        metric="gdp_usd",
        title=f"GDP Ranking — {year}",
        xlabel="GDP (USD)",
        year=year,
        region=region,
        subregion=subregion,
        limit=limit,
        bottom=bottom,
        save=save,
        dpi=dpi,
    )


def create_ranking_command(
    command_name: str,
    config: dict,
):
    """Create a ranking Click command."""

    @plot.command(command_name)
    @ranking_options
    def ranking_command(
        year,
        region,
        subregion,
        limit,
        bottom,
        save,
        dpi,
    ):
        """Display an economic ranking."""

        _handle_ranking_plot(
            metric=config["metric"],
            title=config["title"],
            xlabel=config["xlabel"],
            formatter_type=config["formatter"],
            year=year,
            region=region,
            subregion=subregion,
            limit=limit,
            bottom=bottom,
            save=save,
            dpi=dpi,
        )

    ranking_command.__name__ = (
        f"{command_name.replace('-', '_')}_ranking"
    )

    return ranking_command

for command_name, config in RANKING_CONFIG.items():
    create_ranking_command(
        command_name=f"{command_name}-ranking",
        config=config,
    )


