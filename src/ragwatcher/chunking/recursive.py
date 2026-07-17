"""Recursive character chunker (placeholder implementation)."""

from __future__ import annotations

from ragwatcher.chunking.base import BaseChunker
from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.core.types import Chunk, Document
from ragwatcher.logging import get_logger

logger = get_logger(__name__)


class RecursiveChunker(BaseChunker):
    """Splits text recursively on natural boundaries with a fixed overlap.

    TODO: implement boundary-aware splitting (paragraph -> sentence -> token)
    honouring ``chunk_size`` and ``chunk_overlap``.
    """

    def chunk(self, document: Document) -> list[Chunk]:
        raise NotImplementedYetError(
            "RecursiveChunker.chunk is scaffolded but not implemented yet."
        )
