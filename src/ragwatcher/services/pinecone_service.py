"""PineconeService — vector index management and search.

Implements the :class:`ragwatcher.core.interfaces.VectorStore` Protocol. The
Pinecone client is created lazily so importing/booting performs no network calls.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from ragwatcher.config.settings import get_settings
from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.core.types import Chunk, RetrievedChunk, Vector
from ragwatcher.logging import get_logger

if TYPE_CHECKING:
    from pinecone import Pinecone


class PineconeService:
    """Manages the Pinecone index and performs similarity search."""

    def __init__(self, index_name: str | None = None) -> None:
        settings = get_settings()
        self._index_name = index_name or settings.pinecone_index
        self._client: Pinecone | None = None
        self._logger = get_logger(__name__)

    @property
    def _pinecone(self) -> Pinecone:
        if self._client is None:
            from pinecone import Pinecone

            self._client = Pinecone(api_key=get_settings().pinecone_api_key)
        return self._client

    def ensure_index(self, dimension: int) -> None:
        """Create the index if it does not already exist.

        TODO: create/describe the serverless index using cloud/region settings.
        """
        raise NotImplementedYetError(
            "PineconeService.ensure_index is scaffolded but not implemented yet."
        )

    def upsert(self, chunks: list[Chunk]) -> int:
        """Upsert embedded chunks; returns the number written."""
        raise NotImplementedYetError(
            "PineconeService.upsert is scaffolded but not implemented yet."
        )

    def query(self, vector: Vector, top_k: int) -> list[RetrievedChunk]:
        """Return the ``top_k`` nearest chunks to ``vector``."""
        raise NotImplementedYetError("PineconeService.query is scaffolded but not implemented yet.")

    def delete(self, vector_ids: list[str]) -> None:
        """Delete vectors by id."""
        raise NotImplementedYetError(
            "PineconeService.delete is scaffolded but not implemented yet."
        )

    def stats(self) -> dict[str, Any]:
        """Return index statistics."""
        raise NotImplementedYetError("PineconeService.stats is scaffolded but not implemented yet.")
