"""Monitoring-metric repository."""

from __future__ import annotations

from sqlalchemy import select

from ragwatcher.models.monitoring import MonitoringMetric
from ragwatcher.repositories.base import Repository


class MonitoringRepository(Repository[MonitoringMetric]):
    """Persistence for :class:`MonitoringMetric` rows."""

    model = MonitoringMetric

    def list_for_metric(self, metric: str, *, period: str = "daily") -> list[MonitoringMetric]:
        """Return the time series for a metric at a given granularity."""
        stmt = (
            select(MonitoringMetric)
            .where(MonitoringMetric.metric == metric, MonitoringMetric.period == period)
            .order_by(MonitoringMetric.bucket)
        )
        return list(self.session.scalars(stmt).all())
