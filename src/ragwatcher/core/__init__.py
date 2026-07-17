"""Core cross-cutting concerns: shared types, interfaces, exceptions, DI, pipeline."""

from __future__ import annotations

from ragwatcher.core.exceptions import (
    ConfigurationError,
    NotImplementedYetError,
    RAGWatcherError,
    RetrievalError,
)
from ragwatcher.core.types import (
    Chunk,
    Document,
    EvaluationResult,
    GenerationResult,
    PipelineContext,
    RetrievedChunk,
)

__all__ = [
    "Chunk",
    "ConfigurationError",
    "Document",
    "EvaluationResult",
    "GenerationResult",
    "NotImplementedYetError",
    "PipelineContext",
    "RAGWatcherError",
    "RetrievalError",
    "RetrievedChunk",
]
