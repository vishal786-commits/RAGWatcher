"""AnalyticsService — usage insights over queries and documents."""

from __future__ import annotations

from ragwatcher.analytics.aggregator import AnalyticsAggregator, AnalyticsSummary
from ragwatcher.logging import get_logger


class AnalyticsService:
    """Serves analytics summaries."""

    def __init__(self, aggregator: AnalyticsAggregator | None = None) -> None:
        self._aggregator = aggregator or AnalyticsAggregator()
        self._logger = get_logger(__name__)

    def summary(self) -> AnalyticsSummary:
        """Return the current analytics summary."""
        return self._aggregator.summary()
