"""
Economic statistics plotting functions.

This module contains reusable Matplotlib visualizations for
EconomicStatistic records.

Database queries and CLI logic should remain outside this module.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.ticker import FuncFormatter, MaxNLocator


# ============================================================
# FORMATTERS
# ============================================================

def _format_usd(value: float, _position: int) -> str:
    """Format USD values using K, M, B, and T suffixes."""

    absolute = abs(value)

    if absolute >= 1_000_000_000_000:
        return f"${value / 1_000_000_000_000:.1f}T"

    if absolute >= 1_000_000_000:
        return f"${value / 1_000_000_000:.1f}B"

    if absolute >= 1_000_000:
        return f"${value / 1_000_000:.1f}M"

    if absolute >= 1_000:
        return f"${value / 1_000:.1f}K"

    return f"${value:,.0f}"


def _format_percentage(value: float, _position: int) -> str:
    """Format a percentage axis."""

    return f"{value:.1f}%"


# ============================================================
# DATA PREPARATION
# ============================================================

def _prepare_series(
    data: Sequence[Any],
    value_field: str,
) -> tuple[list[int], list[float]]:
    """
    Extract and prepare year/value pairs.

    Records containing None for the requested field are ignored.
    Results are sorted chronologically.
    """

    points: list[tuple[int, float]] = []

    for record in data:
        year = getattr(record, "year", None)
        value = getattr(record, value_field, None)

        if year is None or value is None:
            continue

        points.append(
            (
                int(year),
                float(value),
            )
        )

    points.sort(
        key=lambda point: point[0]
    )

    if not points:
        raise ValueError(
            f"No usable data available for "
            f"'{value_field}'."
        )

    years = [
        point[0]
        for point in points
    ]

    values = [
        point[1]
        for point in points
    ]

    return years, values


# ============================================================
# GENERIC TIME-SERIES PLOT
# ============================================================

def _plot_time_series(
    data: Sequence[Any],
    *,
    value_field: str,
    title: str,
    ylabel: str,
    country_name: str | None = None,
    show: bool = True,
    figsize: tuple[float, float] = (10, 6),
    marker: str = "o",
    formatter: FuncFormatter | None = None,
    zero_line: bool = False,
) -> Figure:
    """
    Create a generic economic time-series plot.
    """

    years, values = _prepare_series(
        data,
        value_field,
    )

    fig, ax = plt.subplots(
        figsize=figsize,
    )

    ax.plot(
        years,
        values,
        marker=marker,
        linewidth=2,
    )

    # --------------------------------------------------------
    # Title
    # --------------------------------------------------------

    if country_name:
        ax.set_title(
            f"{country_name} — {title}",
            fontsize=14,
            fontweight="bold",
        )
    else:
        ax.set_title(
            title,
            fontsize=14,
            fontweight="bold",
        )

    # --------------------------------------------------------
    # Labels
    # --------------------------------------------------------

    ax.set_xlabel(
        "Year",
        fontsize=11,
    )

    ax.set_ylabel(
        ylabel,
        fontsize=11,
    )

    # --------------------------------------------------------
    # X-axis
    # --------------------------------------------------------

    ax.xaxis.set_major_locator(
        MaxNLocator(integer=True)
    )

    # --------------------------------------------------------
    # Y-axis formatter
    # --------------------------------------------------------

    if formatter is not None:
        ax.yaxis.set_major_formatter(
            formatter
        )

    # --------------------------------------------------------
    # Zero reference line
    # --------------------------------------------------------

    if zero_line:
        ax.axhline(
            0,
            linewidth=1,
            linestyle="--",
        )

    # --------------------------------------------------------
    # Grid
    # --------------------------------------------------------

    ax.grid(
        True,
        alpha=0.3,
    )

    # --------------------------------------------------------
    # Layout
    # --------------------------------------------------------

    fig.tight_layout()

    if show:
        plt.show()

    return fig



# ============================================================
# MULTI-COUNTRY DATA PREPARATION
# ============================================================

def _prepare_comparison_series(
    data: Sequence[Any],
    value_field: str,
) -> dict[str, tuple[list[int], list[float]]]:
    """
    Prepare time-series data grouped by country ISO3.
    """

    grouped: dict[str, list[tuple[int, float]]] = {}

    for record in data:
        iso3 = getattr(
            record,
            "country_iso3",
            None,
        )

        year = getattr(
            record,
            "year",
            None,
        )

        value = getattr(
            record,
            value_field,
            None,
        )

        if (
            iso3 is None
            or year is None
            or value is None
        ):
            continue

        grouped.setdefault(
            iso3,
            [],
        ).append(
            (
                int(year),
                float(value),
            )
        )

    result = {}

    for iso3, points in grouped.items():

        points.sort(
            key=lambda point: point[0]
        )

        result[iso3] = (
            [point[0] for point in points],
            [point[1] for point in points],
        )

    if not result:
        raise ValueError(
            f"No usable data available "
            f"for '{value_field}'."
        )

    return result


# ============================================================
# GENERIC COMPARISON PLOT
# ============================================================

def _plot_comparison(
    data: Sequence[Any],
    *,
    value_field: str,
    title: str,
    ylabel: str,
    formatter: FuncFormatter | None = None,
    start_year: int | None = None,
    end_year: int | None = None,
    show: bool = True,
    figsize: tuple[float, float] = (11, 7),
    zero_line: bool = False,
) -> Figure:
    """
    Plot an economic indicator for multiple countries.
    """

    grouped = _prepare_comparison_series(
        data,
        value_field,
    )

    fig, ax = plt.subplots(
        figsize=figsize,
    )

    for iso3, (years, values) in grouped.items():

        filtered = [
            (year, value)
            for year, value in zip(
                years,
                values,
            )
            if (
                start_year is None
                or year >= start_year
            )
            and (
                end_year is None
                or year <= end_year
            )
        ]

        if not filtered:
            continue

        plot_years = [
            point[0]
            for point in filtered
        ]

        plot_values = [
            point[1]
            for point in filtered
        ]

        ax.plot(
            plot_years,
            plot_values,
            marker="o",
            linewidth=2,
            label=iso3,
        )

    ax.set_title(
        title,
        fontsize=14,
        fontweight="bold",
    )

    ax.set_xlabel(
        "Year",
        fontsize=11,
    )

    ax.set_ylabel(
        ylabel,
        fontsize=11,
    )

    ax.xaxis.set_major_locator(
        MaxNLocator(integer=True)
    )

    if formatter is not None:
        ax.yaxis.set_major_formatter(
            formatter
        )

    if zero_line:
        ax.axhline(
            0,
            linewidth=1,
            linestyle="--",
        )

    ax.grid(
        True,
        alpha=0.3,
    )

    ax.legend(
        title="Country",
    )

    fig.tight_layout()

    if show:
        plt.show()

    return fig


# ============================================================
# GDP
# ============================================================

def plot_gdp(
    data: Sequence[Any],
    *,
    country_name: str | None = None,
    show: bool = True,
    figsize: tuple[float, float] = (10, 6),
) -> Figure:
    """Plot GDP in USD over time."""

    return _plot_time_series(
        data,
        value_field="gdp_usd",
        title="GDP Over Time",
        ylabel="GDP (USD)",
        country_name=country_name,
        show=show,
        figsize=figsize,
        formatter=FuncFormatter(_format_usd),
    )


# ============================================================
# GDP PER CAPITA
# ============================================================

def plot_gdp_per_capita(
    data: Sequence[Any],
    *,
    country_name: str | None = None,
    show: bool = True,
    figsize: tuple[float, float] = (10, 6),
) -> Figure:
    """Plot GDP per capita in USD over time."""

    return _plot_time_series(
        data,
        value_field="gdp_per_capita_usd",
        title="GDP Per Capita Over Time",
        ylabel="GDP Per Capita (USD)",
        country_name=country_name,
        show=show,
        figsize=figsize,
        formatter=FuncFormatter(_format_usd),
    )


# ============================================================
# GDP PPP
# ============================================================

def plot_gdp_ppp(
    data: Sequence[Any],
    *,
    country_name: str | None = None,
    show: bool = True,
    figsize: tuple[float, float] = (10, 6),
) -> Figure:
    """Plot GDP at purchasing power parity over time."""

    return _plot_time_series(
        data,
        value_field="gdp_ppp_usd",
        title="GDP at PPP Over Time",
        ylabel="GDP PPP (USD)",
        country_name=country_name,
        show=show,
        figsize=figsize,
        formatter=FuncFormatter(_format_usd),
    )


# ============================================================
# GDP PER CAPITA PPP
# ============================================================

def plot_gdp_per_capita_ppp(
    data: Sequence[Any],
    *,
    country_name: str | None = None,
    show: bool = True,
    figsize: tuple[float, float] = (10, 6),
) -> Figure:
    """Plot GDP per capita at purchasing power parity."""

    return _plot_time_series(
        data,
        value_field="gdp_per_capita_ppp_usd",
        title="GDP Per Capita at PPP Over Time",
        ylabel="GDP Per Capita PPP (USD)",
        country_name=country_name,
        show=show,
        figsize=figsize,
        formatter=FuncFormatter(_format_usd),
    )


# ============================================================
# GDP GROWTH
# ============================================================

def plot_gdp_growth(
    data: Sequence[Any],
    *,
    country_name: str | None = None,
    show: bool = True,
    figsize: tuple[float, float] = (10, 6),
) -> Figure:
    """Plot annual GDP growth percentage over time."""

    return _plot_time_series(
        data,
        value_field="gdp_growth_percent",
        title="GDP Growth Over Time",
        ylabel="GDP Growth (%)",
        country_name=country_name,
        show=show,
        figsize=figsize,
        formatter=FuncFormatter(
            _format_percentage
        ),
        zero_line=True,
    )


# ============================================================
# GNI
# ============================================================

def plot_gni(
    data: Sequence[Any],
    *,
    country_name: str | None = None,
    show: bool = True,
    figsize: tuple[float, float] = (10, 6),
) -> Figure:
    """Plot GNI in USD over time."""

    return _plot_time_series(
        data,
        value_field="gni_usd",
        title="GNI Over Time",
        ylabel="GNI (USD)",
        country_name=country_name,
        show=show,
        figsize=figsize,
        formatter=FuncFormatter(_format_usd),
    )


# ============================================================
# GNI PER CAPITA
# ============================================================

def plot_gni_per_capita(
    data: Sequence[Any],
    *,
    country_name: str | None = None,
    show: bool = True,
    figsize: tuple[float, float] = (10, 6),
) -> Figure:
    """Plot GNI per capita in USD over time."""

    return _plot_time_series(
        data,
        value_field="gni_per_capita_usd",
        title="GNI Per Capita Over Time",
        ylabel="GNI Per Capita (USD)",
        country_name=country_name,
        show=show,
        figsize=figsize,
        formatter=FuncFormatter(_format_usd),
    )


# ============================================================
# GNI PER CAPITA PPP
# ============================================================

def plot_gni_per_capita_ppp(
    data: Sequence[Any],
    *,
    country_name: str | None = None,
    show: bool = True,
    figsize: tuple[float, float] = (10, 6),
) -> Figure:
    """Plot GNI per capita at purchasing power parity."""

    return _plot_time_series(
        data,
        value_field="gni_per_capita_ppp_usd",
        title="GNI Per Capita at PPP Over Time",
        ylabel="GNI Per Capita PPP (USD)",
        country_name=country_name,
        show=show,
        figsize=figsize,
        formatter=FuncFormatter(_format_usd),
    )


# ============================================================
# COMPARE GDP
# ============================================================

def plot_compare_gdp(
    data: Sequence[Any],
    *,
    start_year: int | None = None,
    end_year: int | None = None,
    show: bool = True,
) -> Figure:
    """Compare GDP across countries."""

    return _plot_comparison(
        data,
        value_field="gdp_usd",
        title="GDP Comparison",
        ylabel="GDP (USD)",
        formatter=FuncFormatter(_format_usd),
        start_year=start_year,
        end_year=end_year,
        show=show,
    )


# ============================================================
# COMPARE GDP PER CAPITA
# ============================================================

def plot_compare_gdp_per_capita(
    data: Sequence[Any],
    *,
    start_year: int | None = None,
    end_year: int | None = None,
    show: bool = True,
) -> Figure:
    """Compare GDP per capita across countries."""

    return _plot_comparison(
        data,
        value_field="gdp_per_capita_usd",
        title="GDP Per Capita Comparison",
        ylabel="GDP Per Capita (USD)",
        formatter=FuncFormatter(_format_usd),
        start_year=start_year,
        end_year=end_year,
        show=show,
    )


# ============================================================
# COMPARE GDP GROWTH
# ============================================================

def plot_compare_gdp_growth(
    data: Sequence[Any],
    *,
    start_year: int | None = None,
    end_year: int | None = None,
    show: bool = True,
) -> Figure:
    """Compare GDP growth across countries."""

    return _plot_comparison(
        data,
        value_field="gdp_growth_percent",
        title="GDP Growth Comparison",
        ylabel="GDP Growth (%)",
        formatter=FuncFormatter(
            _format_percentage
        ),
        start_year=start_year,
        end_year=end_year,
        show=show,
        zero_line=True,
    )


# ============================================================
# COMPARE GDP PPP
# ============================================================

def plot_compare_gdp_ppp(
    data: Sequence[Any],
    *,
    start_year: int | None = None,
    end_year: int | None = None,
    show: bool = True,
) -> Figure:
    """Compare GDP at PPP across countries."""

    return _plot_comparison(
        data,
        value_field="gdp_ppp_usd",
        title="GDP at PPP Comparison",
        ylabel="GDP PPP (USD)",
        formatter=FuncFormatter(_format_usd),
        start_year=start_year,
        end_year=end_year,
        show=show,
    )


# ============================================================
# COMPARE GNI
# ============================================================

def plot_compare_gni(
    data: Sequence[Any],
    *,
    start_year: int | None = None,
    end_year: int | None = None,
    show: bool = True,
) -> Figure:
    """Compare GNI across countries."""

    return _plot_comparison(
        data,
        value_field="gni_usd",
        title="GNI Comparison",
        ylabel="GNI (USD)",
        formatter=FuncFormatter(_format_usd),
        start_year=start_year,
        end_year=end_year,
        show=show,
    )


# ============================================================
# RANKING PLOT
# ============================================================

def plot_ranking(
    data,
    *,
    formatter_type: str,
    metric: str,
    title: str,
    xlabel: str,
    show: bool = True,
    figsize: tuple[float, float] = (11, 8),
) -> Figure:
    """Plot a horizontal economic ranking."""

    if not data:
        raise ValueError(
            "No ranking data available."
        )

    countries = []
    values = []

    for statistic, country_name, iso3 in data:

        value = getattr(
            statistic,
            metric,
            None,
        )

        if value is None:
            continue

        countries.append(country_name)
        values.append(float(value))

    if not values:
        raise ValueError(
            f"No usable values found for '{metric}'."
        )

    fig, ax = plt.subplots(
        figsize=figsize
    )

    positions = range(len(countries))

    ax.barh(
        list(positions),
        values,
    )

    ax.set_yticks(
        list(positions)
    )

    ax.set_yticklabels(
        countries
    )

    ax.set_xlabel(xlabel)

    ax.set_title(
        title,
        fontsize=14,
        fontweight="bold",
    )

    # --------------------------------------------------------
    # FORMAT VALUES
    # --------------------------------------------------------
    if formatter_type == "percentage":
        formatter = FuncFormatter(_format_percentage)
    else:
        formatter = FuncFormatter(_format_usd)

    ax.xaxis.set_major_formatter(formatter)

#    if metric == "gdp_growth_percent":
#        ax.xaxis.set_major_formatter(
#            FuncFormatter(_format_percentage)
#        )
#    else:
#        ax.xaxis.set_major_formatter(
#            FuncFormatter(_format_usd)
#        )

    ax.invert_yaxis()

    ax.grid(
        axis="x",
        alpha=0.3,
    )

    fig.tight_layout()

    if show:
        plt.show()

    return fig

# ============================================================
# SAVE FIGURE
# ============================================================

def save_figure(
    figure: Figure,
    filepath: str,
    *,
    dpi: int = 300,
) -> None:
    """
    Save a generated economic-statistics figure.
    """

    figure.savefig(
        filepath,
        dpi=dpi,
        bbox_inches="tight",
    )
