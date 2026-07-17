"""Query model — one row per user question answered by the platform."""

from __future__ import annotations

from typing import Any

from sqlalchemy import JSON, Float, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from ragwatcher.database.base import Base, TimestampMixin
from ragwatcher.utils.ids import new_id


class Query(Base, TimestampMixin):
    """A user query and a summary of how the pipeline answered it."""

    __tablename__ = "queries"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=new_id)
    request_id: Mapped[str | None] = mapped_column(String(64), index=True)
    question: Mapped[str] = mapped_column(Text, nullable=False)
    answer: Mapped[str | None] = mapped_column(Text)
    model: Mapped[str | None] = mapped_column(String(128))
    prompt_version: Mapped[str | None] = mapped_column(String(32))
    success: Mapped[bool] = mapped_column(default=True, index=True)
    latency_ms: Mapped[float] = mapped_column(Float, default=0.0)
    cost_usd: Mapped[float] = mapped_column(Float, default=0.0)
    total_tokens: Mapped[int] = mapped_column(Integer, default=0)
    retrieved_chunk_ids: Mapped[list[str]] = mapped_column(JSON, default=list)
    query_metadata: Mapped[dict[str, Any]] = mapped_column(JSON, default=dict)
