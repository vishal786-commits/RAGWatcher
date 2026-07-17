"""Chat request/response schemas."""

from __future__ import annotations

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """A user question, optionally with evaluation requested inline."""

    question: str = Field(min_length=1, max_length=4000)
    top_k: int | None = Field(default=None, ge=1, le=50)
    evaluate: bool = False


class Citation(BaseModel):
    """A source attribution for part of an answer."""

    document_id: str
    filename: str
    chunk_id: str
    score: float


class ChatResponse(BaseModel):
    """A generated answer plus its trace metadata."""

    request_id: str
    question: str
    answer: str
    citations: list[Citation] = Field(default_factory=list)
    model: str
    latency_ms: float = 0.0
    cost_usd: float = 0.0
    total_tokens: int = 0
