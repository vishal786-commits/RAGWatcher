"""Engine + session-factory construction.

Cached so the whole process shares one connection pool. ``create_all`` is used
for now; Alembic migrations are on the roadmap.
"""

from __future__ import annotations

from functools import lru_cache

from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session, sessionmaker

from ragwatcher.config.settings import get_settings


@lru_cache(maxsize=1)
def get_engine() -> Engine:
    """Return the process-wide SQLAlchemy engine built from settings."""
    settings = get_settings()
    connect_args: dict[str, object] = {}
    if settings.database_url.startswith("sqlite"):
        # Allow use across threads (FastAPI dependency + background tasks).
        connect_args["check_same_thread"] = False
    return create_engine(
        settings.database_url,
        echo=False,
        future=True,
        connect_args=connect_args,
    )


@lru_cache(maxsize=1)
def get_session_factory() -> sessionmaker[Session]:
    """Return the process-wide session factory."""
    return sessionmaker(bind=get_engine(), autoflush=False, expire_on_commit=False)


def create_all() -> None:
    """Create all tables (development/first-run helper; use Alembic in prod)."""
    from ragwatcher import models  # noqa: F401  (ensure models are imported/registered)
    from ragwatcher.database.base import Base

    Base.metadata.create_all(bind=get_engine())
