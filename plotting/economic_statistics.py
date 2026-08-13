"""
Economic statistics plotting functions.

This module is responsible only for transforming economic-statistic
records into Matplotlib visualizations.

Database queries and CLI logic should remain outside this module.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

import matplotlib.pyplot as plt
from matplotlib.figure import Figure


# ============================================================
# INTERNAL HELPERS
# ============================================================

def _prepare_series(
    data: Sequence[Any],
    value_field: str,
) -> tuple[list[int], list[float]]:
    """
    Extract and prepare year/value pairs from economic statistics.

    Records with None values are ignored.

    Parameters
    ----------
    data:
        Sequence of EconomicStatistic objects.

    value_field:
        Name of the EconomicStatistic field to plot.

    Returns
    -------
    tuple[list[int], list[float]]
        Sorted years and corresponding values.

    Raises
    ------
    ValueError
        If no usable values exist for the requested field.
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

    points.sort(key=lambda point: point[0])

    if not points:
        raise ValueError(
            f"No usable data available for '{value_field}'."
        )

    years = [point[0] for point in points]
    values = [point[1] for point in points]

    return years, values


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
) -> Figure:
    """
    Generic economic-statistic time-series plot.

    This function is intentionally private. Public functions such as
    plot_gdp() and plot_gni() provide the domain-specific interface.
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

    if country_name:
        ax.set_title(
            f"{country_name} — {title}",
        )
    else:
        ax.set_title(title)

    ax.set_xlabel("Year")
    ax.set_ylabel(ylabel)

    ax.grid(
        True,
        alpha=0.3,
    )

    fig.tight_layout()

    if show:
        plt.show()

    return fig


def _format_billions(value: float) -> str:
    """Format a USD value as billions."""

    return f"${value / 1_000_000_000:.2f}B"


def _format_millions(value: float) -> str:
    """Format a USD value as millions."""

    return f"${value / 1_000_000:.2f}M"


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
    """
    Plot GDP in USD over time.

    Parameters
    ----------
    data:
        EconomicStatistic records for a country.

    country_name:
        Optional country name used in the chart title.

    show:
        Display the figure immediately.

    figsize:
        Matplotlib figure dimensions.
    """

    return _plot_time_series(
        data,
        value_field="gdp_usd",
        title="GDP Over Time",
        ylabel="GDP (USD)",
        country_name=country_name,
        show=show,
        figsize=figsize,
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
    )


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

    Parameters
    ----------
    figure:
        Matplotlib Figure returned by one of the plotting functions.

    filepath:
        Destination path.

    dpi:
        Resolution of the saved image.
    """

    figure.savefig(
        filepath,
        dpi=dpi,
        bbox_inches="tight",
    )
