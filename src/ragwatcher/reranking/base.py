"""Abstract reranker."""

from __future__ import annotations

from abc import ABC, abstractmethod

from ragwatcher.core.types import RetrievedChunk


class BaseReranker(ABC):
    """Reorders retrieved chunks by relevance to the query.

    Structurally satisfies :class:`ragwatcher.core.interfaces.Reranker`.
    """

    @abstractmethod
    def rerank(self, query: str, chunks: list[RetrievedChunk], top_n: int) -> list[RetrievedChunk]:
        """Return the ``top_n`` most relevant chunks, reordered."""
        raise NotImplementedError
