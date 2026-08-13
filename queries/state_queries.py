"""State database queries."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from models.state import State


def get_state(session: Session, state_id: int) -> State | None:
    """Get a state by primary key."""
    return session.get(State, state_id)


def get_states(session: Session) -> list[State]:
    """Get all states."""
    stmt = select(State).order_by(State.id)
    return list(session.scalars(stmt).all())


def get_states_by_country(
    session: Session,
    country_code: str,
) -> list[State]:
    """Get states belonging to a country."""
    stmt = (
        select(State)
        .where(State.country_code == country_code)
        .order_by(State.name)
    )

    return list(session.scalars(stmt).all())


def get_state_by_iso2(
    session: Session,
    iso2: str,
) -> State | None:
    """Get a state by ISO2 code."""
    stmt = select(State).where(State.iso2 == iso2)

    return session.scalar(stmt)


def search_states(
    session: Session,
    name: str,
) -> list[State]:
    """Search states by name."""
    stmt = (
        select(State)
        .where(State.name.ilike(f"%{name}%"))
        .order_by(State.name)
    )

    return list(session.scalars(stmt).all())

def create_state(
    session: Session,
    *,
    name: str,
    iso2: str | None,
    country_code: str,
    state_type: str | None = None,
) -> State:
    """Create a state."""

    state = State(
        name=name,
        iso2=iso2,
        country_code=country_code,
        state_type=state_type,
    )

    session.add(state)
    session.commit()
    session.refresh(state)

    return state


def update_state(
    session: Session,
    state: State,
    *,
    name: str | None = None,
    iso2: str | None = None,
    country_code: str | None = None,
    state_type: str | None = None,
) -> State:

    if name is not None:
        state.name = name

    if iso2 is not None:
        state.iso2 = iso2

    if country_code is not None:
        state.country_code = country_code

    if state_type is not None:
        state.state_type = state_type

    session.commit()
    session.refresh(state)

    return state


def delete_state(
    session: Session,
    state: State,
) -> None:
    """Delete a state."""

    session.delete(state)
    session.commit()


