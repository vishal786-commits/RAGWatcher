"""Monitoring aggregations over stored request logs and metrics.

Defines the *shape* of the monitoring dashboard. Aggregation queries are
placeholders returning empty/zeroed structures until real data flows in.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class MonitoringSnapshot:
    """A point-in-time summary of platform health and quality."""

    average_latency_ms: float = 0.0
    average_cost_usd: float = 0.0
    average_faithfulness: float = 0.0
    average_retrieval_score: float = 0.0
    average_context_precision: float = 0.0
    average_context_recall: float = 0.0
    average_answer_relevance: float = 0.0
    error_rate: float = 0.0
    total_requests: int = 0
    top_questions: list[dict[str, object]] = field(default_factory=list)
    frequently_failed_queries: list[dict[str, object]] = field(default_factory=list)
    most_retrieved_documents: list[dict[str, object]] = field(default_factory=list)
    unused_documents: list[dict[str, object]] = field(default_factory=list)


class MonitoringAggregator:
    """Builds monitoring snapshots and time-bucketed trends.

    TODO: implement aggregation queries over ``request_logs`` / ``queries`` /
    ``evaluations`` / ``monitoring_metrics`` (daily & weekly rollups, error trends).
    """

    def snapshot(self) -> MonitoringSnapshot:
        """Return the current monitoring snapshot (empty until implemented)."""
        return MonitoringSnapshot()

    def daily_metrics(self, metric: str) -> list[dict[str, object]]:
        """Return the daily time series for a metric (empty until implemented)."""
        return []

    def weekly_metrics(self, metric: str) -> list[dict[str, object]]:
        """Return the weekly time series for a metric (empty until implemented)."""
        return []
