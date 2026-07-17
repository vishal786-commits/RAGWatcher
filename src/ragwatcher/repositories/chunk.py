"""Chunk repository."""

from __future__ import annotations

from sqlalchemy import select

from ragwatcher.models.chunk import Chunk
from ragwatcher.repositories.base import Repository


class ChunkRepository(Repository[Chunk]):
    """Persistence for :class:`Chunk` rows."""

    model = Chunk

    def list_for_document(self, document_id: str) -> list[Chunk]:
        """Return all chunks belonging to a document, in order."""
        stmt = select(Chunk).where(Chunk.document_id == document_id).order_by(Chunk.chunk_index)
        return list(self.session.scalars(stmt).all())
