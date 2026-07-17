"""Abstract chunking strategy."""

from __future__ import annotations

from abc import ABC, abstractmethod

from ragwatcher.core.types import Chunk, Document


class BaseChunker(ABC):
    """A strategy that splits a :class:`Document` into :class:`Chunk` objects.

    Structurally satisfies :class:`ragwatcher.core.interfaces.Chunker`.
    """

    def __init__(self, *, chunk_size: int, chunk_overlap: int) -> None:
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    @abstractmethod
    def chunk(self, document: Document) -> list[Chunk]:
        """Split ``document`` into an ordered list of chunks."""
        raise NotImplementedError
