"""RequestLog model — the full observability trace for a single request."""

from __future__ import annotations

from typing import Any

from sqlalchemy import JSON, Float, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from ragwatcher.database.base import Base, TimestampMixin
from ragwatcher.utils.ids import new_id


class RequestLog(Base, TimestampMixin):
    """A complete, replayable record of one pipeline invocation.

    Captures the question, retrieved chunks + scores, prompt, model, response,
    latency, cost and evaluation scores so any request can be inspected or
    replayed for observability.
    """

    __tablename__ = "request_logs"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=new_id)
    request_id: Mapped[str] = mapped_column(String(64), index=True)
    question: Mapped[str] = mapped_column(Text, nullable=False)
    retrieved_chunks: Mapped[list[dict[str, Any]]] = mapped_column(JSON, default=list)
    similarity_scores: Mapped[list[float]] = mapped_column(JSON, default=list)
    prompt: Mapped[str | None] = mapped_column(Text)
    prompt_version: Mapped[str | None] = mapped_column(String(32))
    model: Mapped[str | None] = mapped_column(String(128))
    response: Mapped[str | None] = mapped_column(Text)
    latency_ms: Mapped[float] = mapped_column(Float, default=0.0)
    prompt_tokens: Mapped[int] = mapped_column(Integer, default=0)
    completion_tokens: Mapped[int] = mapped_column(Integer, default=0)
    cost_usd: Mapped[float] = mapped_column(Float, default=0.0)
    evaluation_scores: Mapped[dict[str, Any]] = mapped_column(JSON, default=dict)
    error: Mapped[str | None] = mapped_column(Text)
