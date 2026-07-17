"""Benchmark model — a ground-truth item in an evaluation benchmark dataset."""

from __future__ import annotations

from typing import Any

from sqlalchemy import JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from ragwatcher.database.base import Base, TimestampMixin
from ragwatcher.utils.ids import new_id


class BenchmarkItem(Base, TimestampMixin):
    """A single labelled benchmark question with expected outputs."""

    __tablename__ = "benchmark_items"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=new_id)
    dataset: Mapped[str] = mapped_column(String(128), index=True, default="default")
    question: Mapped[str] = mapped_column(Text, nullable=False)
    expected_answer: Mapped[str | None] = mapped_column(Text)
    expected_documents: Mapped[list[str]] = mapped_column(JSON, default=list)
    expected_citations: Mapped[list[str]] = mapped_column(JSON, default=list)
    category: Mapped[str | None] = mapped_column(String(64), index=True)
    difficulty: Mapped[str | None] = mapped_column(String(32), index=True)
    ground_truth: Mapped[dict[str, Any]] = mapped_column(JSON, default=dict)
