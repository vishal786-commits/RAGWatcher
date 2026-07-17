"""PineconeService — vector index management and search via LangChain.

Implements the :class:`ragwatcher.core.interfaces.VectorStore` Protocol. Index
management (create/describe) uses the raw ``pinecone`` SDK — which LangChain does
not wrap — while upsert and similarity search go through
:class:`langchain_pinecone.PineconeVectorStore`. The Pinecone client and vector
store are created lazily so importing/booting performs no network calls.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from ragwatcher.config.settings import get_settings
from ragwatcher.core.types import Chunk, RetrievedChunk, Vector
from ragwatcher.embeddings.openai_provider import OpenAIEmbeddingProvider
from ragwatcher.logging import get_logger

if TYPE_CHECKING:
    from langchain_pinecone import PineconeVectorStore
    from pinecone import Pinecone


class PineconeService:
    """Manages the Pinecone index and performs similarity search."""

    def __init__(
        self,
        index_name: str | None = None,
        embeddings: OpenAIEmbeddingProvider | None = None,
    ) -> None:
        settings = get_settings()
        self._index_name = index_name or settings.pinecone_index
        self._embeddings = embeddings or OpenAIEmbeddingProvider()
        self._client: Pinecone | None = None
        self._store: PineconeVectorStore | None = None
        self._logger = get_logger(__name__)

    @property
    def _pinecone(self) -> Pinecone:
        if self._client is None:
            from pinecone import Pinecone

            self._client = Pinecone(api_key=get_settings().pinecone_api_key)
        return self._client

    @property
    def _vectorstore(self) -> PineconeVectorStore:
        if self._store is None:
            from langchain_pinecone import PineconeVectorStore

            self._store = PineconeVectorStore(
                index=self._pinecone.Index(self._index_name),
                embedding=self._embeddings.langchain_embeddings,
                text_key="text",
            )
        return self._store

    def ensure_index(self, dimension: int) -> None:
        """Create the serverless index if it does not already exist."""
        from pinecone import ServerlessSpec

        if self._index_name in self._pinecone.list_indexes().names():
            return

        settings = get_settings()
        self._logger.info("create_index", index=self._index_name, dimension=dimension)
        self._pinecone.create_index(
            name=self._index_name,
            dimension=dimension,
            metric=settings.pinecone_metric,
            spec=ServerlessSpec(cloud=settings.pinecone_cloud, region=settings.pinecone_region),
        )

    def upsert(self, chunks: list[Chunk]) -> int:
        """Upsert embedded chunks; returns the number written."""
        if not chunks:
            return 0
        texts = [c.text for c in chunks]
        ids = [c.id for c in chunks]
        metadatas = [
            {
                "chunk_id": c.id,
                "document_id": c.document_id,
                "chunk_index": c.index,
                "source": c.metadata.get("source", ""),
                "text": c.text,
            }
            for c in chunks
        ]
        self._vectorstore.add_texts(texts=texts, metadatas=metadatas, ids=ids)
        self._logger.info("upsert", count=len(chunks))
        return len(chunks)

    def query(self, vector: Vector, top_k: int) -> list[RetrievedChunk]:
        """Return the ``top_k`` nearest chunks to ``vector``."""
        results = self._vectorstore.similarity_search_by_vector_with_score(vector, k=top_k)
        retrieved: list[RetrievedChunk] = []
        for rank, (document, score) in enumerate(results):
            meta = document.metadata
            chunk = Chunk(
                id=str(meta.get("chunk_id", document.id or "")),
                document_id=str(meta.get("document_id", "")),
                text=document.page_content,
                index=int(meta.get("chunk_index", rank)),
                metadata=meta,
            )
            retrieved.append(RetrievedChunk(chunk=chunk, score=float(score), rank=rank))
        return retrieved

    def delete(self, vector_ids: list[str]) -> None:
        """Delete vectors by id."""
        if vector_ids:
            self._pinecone.Index(self._index_name).delete(ids=vector_ids)

    def stats(self) -> dict[str, Any]:
        """Return index statistics."""
        return dict(self._pinecone.Index(self._index_name).describe_index_stats())
