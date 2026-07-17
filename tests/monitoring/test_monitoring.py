"""Monitoring + analytics service tests."""

from __future__ import annotations

from ragwatcher.services.analytics_service import AnalyticsService
from ragwatcher.services.monitoring_service import MonitoringService


def test_monitoring_snapshot_defaults() -> None:
    snapshot = MonitoringService().snapshot()
    assert snapshot.total_requests == 0
    assert snapshot.average_latency_ms == 0.0


def test_analytics_summary_defaults() -> None:
    summary = AnalyticsService().summary()
    assert summary.total_queries == 0
    assert summary.top_documents == []
