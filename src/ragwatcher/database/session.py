"""Session lifecycle helpers: a FastAPI dependency and a context manager."""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager

from sqlalchemy.orm import Session

from ragwatcher.database.engine import get_session_factory


def get_session() -> Iterator[Session]:
    """FastAPI dependency yielding a database session per request.

    Usage::

        @router.get("/items")
        def list_items(db: Session = Depends(get_session)) -> ...:
    """
    session = get_session_factory()()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


@contextmanager
def session_scope() -> Iterator[Session]:
    """Transactional scope for scripts and background jobs."""
    session = get_session_factory()()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
