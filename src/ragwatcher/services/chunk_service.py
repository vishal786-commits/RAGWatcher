"""ChunkService — turn parsed documents into stored chunks."""

from __future__ import annotations

from ragwatcher.chunking.base import BaseChunker
from ragwatcher.chunking.recursive import RecursiveChunker
from ragwatcher.config.settings import get_settings
from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.core.types import Chunk, Document
from ragwatcher.logging import get_logger


class ChunkService:
    """Applies a chunking strategy and generates chunk metadata."""

    def __init__(self, chunker: BaseChunker | None = None) -> None:
        settings = get_settings()
        self._chunker = chunker or RecursiveChunker(
            chunk_size=settings.chunk_size,
            chunk_overlap=settings.chunk_overlap,
        )
        self._logger = get_logger(__name__)

    def chunk_document(self, document: Document) -> list[Chunk]:
        """Split a document into chunks using the configured strategy."""
        self._logger.info("chunk_document", document_id=document.id)
        return self._chunker.chunk(document)

    def generate_metadata(self, chunk: Chunk) -> dict[str, object]:
        """Derive per-chunk metadata (section, position, source).

        TODO: implement metadata extraction.
        """
        raise NotImplementedYetError(
            "ChunkService.generate_metadata is scaffolded but not implemented yet."
        )
