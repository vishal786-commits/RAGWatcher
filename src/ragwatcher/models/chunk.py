"""Chunk model — a retrievable span of a document."""

from __future__ import annotations

from typing import Any

from sqlalchemy import JSON, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from ragwatcher.database.base import Base, TimestampMixin
from ragwatcher.utils.ids import new_id


class Chunk(Base, TimestampMixin):
    """A chunk of text derived from a document and stored in the vector index."""

    __tablename__ = "chunks"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=new_id)
    document_id: Mapped[str] = mapped_column(
        ForeignKey("documents.id", ondelete="CASCADE"), index=True
    )
    chunk_index: Mapped[int] = mapped_column(Integer, nullable=False)
    text: Mapped[str] = mapped_column(Text, nullable=False)
    token_count: Mapped[int] = mapped_column(Integer, default=0)
    vector_id: Mapped[str | None] = mapped_column(String(128), index=True)
    chunk_metadata: Mapped[dict[str, Any]] = mapped_column(JSON, default=dict)
