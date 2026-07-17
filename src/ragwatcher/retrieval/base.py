"""Abstract retriever."""

from __future__ import annotations

from abc import ABC, abstractmethod

from ragwatcher.core.types import RetrievedChunk


class BaseRetriever(ABC):
    """Fetches ranked, scored chunks for a query.

    Structurally satisfies :class:`ragwatcher.core.interfaces.Retriever`.
    """

    @abstractmethod
    def retrieve(self, query: str, top_k: int) -> list[RetrievedChunk]:
        """Return up to ``top_k`` chunks ranked by relevance to ``query``."""
        raise NotImplementedError
