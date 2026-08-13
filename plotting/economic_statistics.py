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
