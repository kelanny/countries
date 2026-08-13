import click

def validate_iso2(value: str) -> str:
    """Validate and normalize an ISO2 code."""
    value = value.strip().upper()

    if len(value) != 2:
        raise click.BadParameter(
            "ISO2 must contain exactly 2 characters."
        )

    if not value.isalpha():
        raise click.BadParameter(
            "ISO2 must contain letters only."
        )

    return value


def validate_iso3(value: str) -> str:
    """Validate and normalize an ISO3 code."""
    value = value.strip().upper()

    if len(value) != 3:
        raise click.BadParameter(
            "ISO3 must contain exactly 3 characters."
        )

    if not value.isalpha():
        raise click.BadParameter(
            "ISO3 must contain letters only."
        )

    return value


def optional_string(value: str) -> str | None:
    """Convert an optional string to None when empty."""
    value = value.strip()

    return value if value else None
