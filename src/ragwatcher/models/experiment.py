"""Experiment model — a tracked configuration for A/B comparison of the pipeline."""

from __future__ import annotations

from typing import Any

from sqlalchemy import JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from ragwatcher.database.base import Base, TimestampMixin
from ragwatcher.utils.ids import new_id


class Experiment(Base, TimestampMixin):
    """A stored experiment: a named parameter set plus its aggregate results.

    ``config`` captures the swappable knobs (embedding model, chunk size/overlap,
    prompt/retriever/reranker versions, LLM model, top-k) and ``results`` holds
    the aggregate metrics produced by a run.
    """

    __tablename__ = "experiments"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=new_id)
    name: Mapped[str] = mapped_column(String(256), nullable=False, index=True)
    description: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(32), default="draft", index=True)
    config: Mapped[dict[str, Any]] = mapped_column(JSON, default=dict)
    results: Mapped[dict[str, Any]] = mapped_column(JSON, default=dict)
