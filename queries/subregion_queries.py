"""SubRegion database queries."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from models.subregion import SubRegion


def get_subregion(
    session: Session,
    subregion_id: int,
) -> SubRegion | None:
    """Get a subregion by primary key."""
    return session.get(SubRegion, subregion_id)


def get_subregions(
    session: Session,
) -> list[SubRegion]:
    """Get all subregions."""
    stmt = select(SubRegion).order_by(SubRegion.id)

    return list(session.scalars(stmt).all())


def get_subregions_by_region(
    session: Session,
    region_id: int,
) -> list[SubRegion]:
    """Get all subregions belonging to a region."""
    stmt = (
        select(SubRegion)
        .where(SubRegion.region_id == region_id)
        .order_by(SubRegion.id)
    )

    return list(session.scalars(stmt).all())


def get_subregion_by_name(
    session: Session,
    name: str,
) -> SubRegion | None:
    """Get a subregion by exact name."""
    stmt = select(SubRegion).where(SubRegion.name == name)

    return session.scalar(stmt)


def get_subregion_by_wikidata_id(
    session: Session,
    wikidata_id: str,
) -> SubRegion | None:
    """Get a subregion by Wikidata ID."""
    stmt = select(SubRegion).where(
        SubRegion.wikidata_id == wikidata_id
    )

    return session.scalar(stmt)


def search_subregions(
    session: Session,
    name: str,
) -> list[SubRegion]:
    """Search subregions by name."""
    stmt = (
        select(SubRegion)
        .where(SubRegion.name.ilike(f"%{name}%"))
        .order_by(SubRegion.name)
    )

    return list(session.scalars(stmt).all())


def create_subregion(
    session: Session,
    *,
    name: str,
    wikidata_id: str | None = None,
    region_id: int,
) -> SubRegion:
    """Create a subregion."""
    subregion = SubRegion(
        name=name,
        wikidata_id=wikidata_id,
        region_id=region_id,
    )

    session.add(subregion)
    session.commit()
    session.refresh(subregion)

    return subregion


def update_subregion(
    session: Session,
    subregion: SubRegion,
    *,
    name: str | None = None,
    wikidata_id: str | None = None,
    region_id: int | None = None,
) -> SubRegion:
    """Update an existing subregion."""

    if name is not None:
        subregion.name = name

    if wikidata_id is not None:
        subregion.wikidata_id = wikidata_id

    if region_id is not None:
        subregion.region_id = region_id

    session.commit()
    session.refresh(subregion)

    return subregion


def delete_subregion(
    session: Session,
    subregion: SubRegion,
) -> None:
    """Delete a subregion."""
    session.delete(subregion)
    session.commit()
