"""Dense (vector-similarity) retriever (placeholder)."""

from __future__ import annotations

from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.core.interfaces import EmbeddingProvider, VectorStore
from ragwatcher.core.types import RetrievedChunk
from ragwatcher.logging import get_logger
from ragwatcher.retrieval.base import BaseRetriever

logger = get_logger(__name__)


class DenseRetriever(BaseRetriever):
    """Embeds the query and searches the vector store for nearest neighbours.

    TODO: embed query -> vector-store query -> map to :class:`RetrievedChunk`.
    """

    def __init__(self, embedder: EmbeddingProvider, vector_store: VectorStore) -> None:
        self._embedder = embedder
        self._vector_store = vector_store

    def retrieve(self, query: str, top_k: int) -> list[RetrievedChunk]:
        raise NotImplementedYetError(
            "DenseRetriever.retrieve is scaffolded but not implemented yet."
        )
