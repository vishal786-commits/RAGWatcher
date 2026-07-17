"""Abstract embedding provider."""

from __future__ import annotations

from abc import ABC, abstractmethod

from ragwatcher.core.types import Vector


class BaseEmbeddingProvider(ABC):
    """Turns text into dense vectors.

    Structurally satisfies :class:`ragwatcher.core.interfaces.EmbeddingProvider`.
    """

    @property
    @abstractmethod
    def dimension(self) -> int:
        """The dimensionality of vectors produced by this provider."""
        raise NotImplementedError

    @abstractmethod
    def embed_texts(self, texts: list[str]) -> list[Vector]:
        """Embed a batch of documents/chunks."""
        raise NotImplementedError

    def embed_query(self, text: str) -> Vector:
        """Embed a single query (defaults to the batch path)."""
        return self.embed_texts([text])[0]
