"""Framework-agnostic value objects shared across pipeline stages.

These are plain, immutable dataclasses (not Pydantic models and not ORM rows) so
they can flow freely between services without coupling the domain to the API or
persistence layers. API boundaries use ``ragwatcher.schemas``; persistence uses
``ragwatcher.models``.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any

Vector = list[float]
Metadata = dict[str, Any]


@dataclass(frozen=True, slots=True)
class Document:
    """A source document prior to (or after) parsing."""

    id: str
    filename: str
    content: str = ""
    metadata: Metadata = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class Chunk:
    """A contiguous span of a document produced by a chunking strategy."""

    id: str
    document_id: str
    text: str
    index: int
    metadata: Metadata = field(default_factory=dict)
    embedding: Vector | None = None


@dataclass(frozen=True, slots=True)
class RetrievedChunk:
    """A chunk returned by retrieval, annotated with a similarity score."""

    chunk: Chunk
    score: float
    rank: int


@dataclass(frozen=True, slots=True)
class GenerationResult:
    """The output of the generation stage."""

    text: str
    model: str
    prompt_tokens: int = 0
    completion_tokens: int = 0
    citations: list[str] = field(default_factory=list)
    latency_ms: float = 0.0
    cost_usd: float = 0.0

    @property
    def total_tokens(self) -> int:
        return self.prompt_tokens + self.completion_tokens


@dataclass(frozen=True, slots=True)
class EvaluationResult:
    """A single metric's outcome for one request."""

    metric: str
    score: float
    passed: bool | None = None
    detail: Metadata = field(default_factory=dict)


@dataclass(slots=True)
class PipelineContext:
    """Mutable state threaded through the RAG pipeline for a single query.

    Each stage reads what it needs and writes its output back so that
    observability, evaluation and logging can inspect the full trace at the end.
    """

    request_id: str
    question: str
    created_at: datetime
    retrieved: list[RetrievedChunk] = field(default_factory=list)
    reranked: list[RetrievedChunk] = field(default_factory=list)
    context_text: str = ""
    prompt: str = ""
    prompt_version: str = "v1"
    generation: GenerationResult | None = None
    evaluations: list[EvaluationResult] = field(default_factory=list)
    metrics: Metadata = field(default_factory=dict)
