"""Database access layer (SQLAlchemy 2.0).

SQLite by default; the engine URL comes from settings so PostgreSQL can be
substituted with zero code changes.
"""

from __future__ import annotations

from ragwatcher.database.base import Base
from ragwatcher.database.engine import get_engine
from ragwatcher.database.session import get_session, session_scope

__all__ = ["Base", "get_engine", "get_session", "session_scope"]
