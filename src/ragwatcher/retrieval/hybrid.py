"""Hybrid (dense + sparse/keyword) retriever (future work, placeholder)."""

from __future__ import annotations

from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.core.interfaces import Retriever
from ragwatcher.core.types import RetrievedChunk
from ragwatcher.logging import get_logger
from ragwatcher.retrieval.base import BaseRetriever

logger = get_logger(__name__)


class HybridRetriever(BaseRetriever):
    """Fuses dense vector search with sparse/keyword retrieval.

    TODO: run dense + sparse retrievers and fuse (e.g. Reciprocal Rank Fusion).
    """

    def __init__(
        self,
        dense: Retriever,
        sparse: Retriever | None = None,
        *,
        alpha: float = 0.5,
    ) -> None:
        self._dense = dense
        self._sparse = sparse
        self._alpha = alpha

    def retrieve(self, query: str, top_k: int) -> list[RetrievedChunk]:
        raise NotImplementedYetError(
            "HybridRetriever.retrieve is scaffolded but not implemented yet."
        )
