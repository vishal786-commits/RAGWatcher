"""MonitoringService — expose platform health and quality dashboards."""

from __future__ import annotations

from ragwatcher.logging import get_logger
from ragwatcher.monitoring.aggregator import MonitoringAggregator, MonitoringSnapshot


class MonitoringService:
    """Serves monitoring snapshots and metric time series."""

    def __init__(self, aggregator: MonitoringAggregator | None = None) -> None:
        self._aggregator = aggregator or MonitoringAggregator()
        self._logger = get_logger(__name__)

    def snapshot(self) -> MonitoringSnapshot:
        """Return the current monitoring snapshot."""
        return self._aggregator.snapshot()

    def daily(self, metric: str) -> list[dict[str, object]]:
        """Return the daily series for a metric."""
        return self._aggregator.daily_metrics(metric)

    def weekly(self, metric: str) -> list[dict[str, object]]:
        """Return the weekly series for a metric."""
        return self._aggregator.weekly_metrics(metric)
