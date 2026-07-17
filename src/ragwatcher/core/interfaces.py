"""Structural interfaces (Protocols) for every swappable pipeline component.

Using :class:`typing.Protocol` gives us a single, import-cycle-free surface that
concrete implementations satisfy *structurally* — an ``OpenAIEmbeddingProvider``
need not inherit from anything to be accepted where an :class:`EmbeddingProvider`
is expected. The abstract base classes in each pipeline module
(``embeddings.base`` etc.) provide a convenient inheritance path and share these
signatures.
"""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from ragwatcher.core.types import (
    Chunk,
    Document,
    EvaluationResult,
    GenerationResult,
    PipelineContext,
    RetrievedChunk,
    Vector,
)


@runtime_checkable
class Chunker(Protocol):
    """Splits a document into retrievable chunks."""

    def chunk(self, document: Document) -> list[Chunk]: ...


@runtime_checkable
class EmbeddingProvider(Protocol):
    """Turns text into dense vectors."""

    @property
    def dimension(self) -> int: ...

    def embed_texts(self, texts: list[str]) -> list[Vector]: ...

    def embed_query(self, text: str) -> Vector: ...


@runtime_checkable
class VectorStore(Protocol):
    """Persists and searches embedding vectors."""

    def upsert(self, chunks: list[Chunk]) -> int: ...

    def query(self, vector: Vector, top_k: int) -> list[RetrievedChunk]: ...


@runtime_checkable
class Retriever(Protocol):
    """Fetches the most relevant chunks for a query."""

    def retrieve(self, query: str, top_k: int) -> list[RetrievedChunk]: ...


@runtime_checkable
class Reranker(Protocol):
    """Reorders retrieved chunks by relevance to the query."""

    def rerank(
        self, query: str, chunks: list[RetrievedChunk], top_n: int
    ) -> list[RetrievedChunk]: ...


@runtime_checkable
class Generator(Protocol):
    """Produces an answer from a prompt."""

    def generate(self, prompt: str) -> GenerationResult: ...


@runtime_checkable
class Evaluator(Protocol):
    """Scores one aspect of a completed pipeline run."""

    @property
    def name(self) -> str: ...

    def evaluate(self, context: PipelineContext) -> EvaluationResult: ...
