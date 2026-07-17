"""MonitoringMetric model — time-bucketed aggregate operational metrics."""

from __future__ import annotations

from typing import Any

from sqlalchemy import JSON, Float, String
from sqlalchemy.orm import Mapped, mapped_column

from ragwatcher.database.base import Base, TimestampMixin
from ragwatcher.utils.ids import new_id


class MonitoringMetric(Base, TimestampMixin):
    """A rolled-up metric value for a period (e.g. daily average latency).

    ``period`` is the granularity (hourly/daily/weekly) and ``bucket`` the
    period key (e.g. ``2026-07-17``).
    """

    __tablename__ = "monitoring_metrics"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=new_id)
    metric: Mapped[str] = mapped_column(String(64), index=True)
    period: Mapped[str] = mapped_column(String(16), default="daily", index=True)
    bucket: Mapped[str] = mapped_column(String(32), index=True)
    value: Mapped[float] = mapped_column(Float, default=0.0)
    sample_count: Mapped[int] = mapped_column(default=0)
    detail: Mapped[dict[str, Any]] = mapped_column(JSON, default=dict)
