"""EmbeddingService — embed chunks and queries via a pluggable provider."""

from __future__ import annotations

from ragwatcher.core.interfaces import EmbeddingProvider
from ragwatcher.core.types import Chunk, Vector
from ragwatcher.embeddings.openai_provider import OpenAIEmbeddingProvider
from ragwatcher.logging import get_logger


class EmbeddingService:
    """Wraps an :class:`EmbeddingProvider` with batching and instrumentation."""

    def __init__(self, provider: EmbeddingProvider | None = None) -> None:
        self._provider: EmbeddingProvider = provider or OpenAIEmbeddingProvider()
        self._logger = get_logger(__name__)

    @property
    def dimension(self) -> int:
        """Dimensionality of the underlying provider's vectors."""
        return self._provider.dimension

    def embed_chunks(self, chunks: list[Chunk]) -> list[Vector]:
        """Embed the text of each chunk."""
        self._logger.info("embed_chunks", count=len(chunks))
        return self._provider.embed_texts([c.text for c in chunks])

    def embed_query(self, query: str) -> Vector:
        """Embed a single query string."""
        return self._provider.embed_query(query)
