"""Region database queries."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from models.region import Region


def get_region(
    session: Session,
    region_id: int,
) -> Region | None:
    """Get a region by primary key."""
    return session.get(Region, region_id)


def get_regions(
    session: Session,
) -> list[Region]:
    """Get all regions."""
    stmt = select(Region).order_by(Region.id)

    return list(session.scalars(stmt).all())


def get_region_by_name(
    session: Session,
    name: str,
) -> Region | None:
    """Get a region by exact name."""
    stmt = select(Region).where(Region.name == name)

    return session.scalar(stmt)


def get_region_by_wikidata_id(
    session: Session,
    wikidata_id: str,
) -> Region | None:
    """Get a region by Wikidata ID."""
    stmt = select(Region).where(
        Region.wikidata_id == wikidata_id
    )

    return session.scalar(stmt)


def search_regions(
    session: Session,
    name: str,
) -> list[Region]:
    """Search regions by name."""
    stmt = (
        select(Region)
        .where(Region.name.ilike(f"%{name}%"))
        .order_by(Region.name)
    )

    return list(session.scalars(stmt).all())


def create_region(
    session: Session,
    *,
    name: str,
    wikidata_id: str | None = None,
) -> Region:
    """Create a region."""
    region = Region(
        name=name,
        wikidata_id=wikidata_id,
    )

    session.add(region)
    session.commit()
    session.refresh(region)

    return region


def update_region(
    session: Session,
    region: Region,
    *,
    name: str | None = None,
    wikidata_id: str | None = None,
) -> Region:
    """Update an existing region."""

    if name is not None:
        region.name = name

    if wikidata_id is not None:
        region.wikidata_id = wikidata_id

    session.commit()
    session.refresh(region)

    return region


def delete_region(
    session: Session,
    region: Region,
) -> None:
    """Delete a region."""
    session.delete(region)
    session.commit()
