"""Request-log repository."""

from __future__ import annotations

from sqlalchemy import select

from ragwatcher.models.request_log import RequestLog
from ragwatcher.repositories.base import Repository


class RequestLogRepository(Repository[RequestLog]):
    """Persistence for :class:`RequestLog` observability traces."""

    model = RequestLog

    def get_by_request_id(self, request_id: str) -> RequestLog | None:
        """Return the trace for a request id, if recorded."""
        stmt = select(RequestLog).where(RequestLog.request_id == request_id)
        return self.session.scalars(stmt).first()
