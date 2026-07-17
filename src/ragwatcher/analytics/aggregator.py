"""Analytics aggregations over query and document usage.

Defines the shape of the analytics dashboard; queries are placeholders until
real data flows in.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class AnalyticsSummary:
    """Aggregate usage insights across the platform."""

    total_queries: int = 0
    total_documents: int = 0
    unique_questions: int = 0
    top_questions: list[dict[str, object]] = field(default_factory=list)
    top_documents: list[dict[str, object]] = field(default_factory=list)
    unused_documents: list[dict[str, object]] = field(default_factory=list)
    average_latency_ms: float = 0.0
    average_cost_usd: float = 0.0


class AnalyticsAggregator:
    """Builds analytics summaries.

    TODO: implement aggregation queries over ``queries`` / ``documents`` /
    ``chunks`` (top questions, document usage, unused documents).
    """

    def summary(self) -> AnalyticsSummary:
        """Return the current analytics summary (empty until implemented)."""
        return AnalyticsSummary()
