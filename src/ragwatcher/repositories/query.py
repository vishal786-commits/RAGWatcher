"""Query repository."""

from __future__ import annotations

from sqlalchemy import select

from ragwatcher.models.query import Query
from ragwatcher.repositories.base import Repository


class QueryRepository(Repository[Query]):
    """Persistence for :class:`Query` rows."""

    model = Query

    def recent(self, limit: int = 20) -> list[Query]:
        """Return the most recent queries."""
        stmt = select(Query).order_by(Query.created_at.desc()).limit(limit)
        return list(self.session.scalars(stmt).all())
