"""Dense (vector-similarity) retriever."""

from __future__ import annotations

from ragwatcher.core.interfaces import EmbeddingProvider, VectorStore
from ragwatcher.core.types import RetrievedChunk
from ragwatcher.logging import get_logger
from ragwatcher.retrieval.base import BaseRetriever

logger = get_logger(__name__)


class DenseRetriever(BaseRetriever):
    """Embeds the query and searches the vector store for nearest neighbours.

    Embedding uses the injected :class:`EmbeddingProvider` (LangChain
    ``OpenAIEmbeddings`` under the hood) and search goes through the
    :class:`VectorStore` (LangChain ``PineconeVectorStore``); the explicit
    embed-then-query path is used so similarity scores are preserved for callers.
    """

    def __init__(self, embedder: EmbeddingProvider, vector_store: VectorStore) -> None:
        self._embedder = embedder
        self._vector_store = vector_store

    def retrieve(self, query: str, top_k: int) -> list[RetrievedChunk]:
        vector = self._embedder.embed_query(query)
        results = self._vector_store.query(vector, top_k)
        logger.info("retrieve", query_chars=len(query), results=len(results))
        return results
