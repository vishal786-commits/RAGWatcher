"""Benchmark repository."""

from __future__ import annotations

from sqlalchemy import select

from ragwatcher.models.benchmark import BenchmarkItem
from ragwatcher.repositories.base import Repository


class BenchmarkRepository(Repository[BenchmarkItem]):
    """Persistence for :class:`BenchmarkItem` rows."""

    model = BenchmarkItem

    def list_for_dataset(self, dataset: str) -> list[BenchmarkItem]:
        """Return all items in a named benchmark dataset."""
        stmt = select(BenchmarkItem).where(BenchmarkItem.dataset == dataset)
        return list(self.session.scalars(stmt).all())
