"""Evaluation repository."""

from __future__ import annotations

from sqlalchemy import select

from ragwatcher.models.evaluation import Evaluation
from ragwatcher.repositories.base import Repository


class EvaluationRepository(Repository[Evaluation]):
    """Persistence for :class:`Evaluation` rows."""

    model = Evaluation

    def list_for_request(self, request_id: str) -> list[Evaluation]:
        """Return every metric recorded for a request."""
        stmt = select(Evaluation).where(Evaluation.request_id == request_id)
        return list(self.session.scalars(stmt).all())
