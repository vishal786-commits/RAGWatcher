"""Recursive character chunker backed by LangChain's text splitter."""

from __future__ import annotations

from ragwatcher.chunking.base import BaseChunker
from ragwatcher.core.types import Chunk, Document
from ragwatcher.logging import get_logger
from ragwatcher.utils.ids import new_id
from ragwatcher.utils.tokens import estimate_tokens

logger = get_logger(__name__)


class RecursiveChunker(BaseChunker):
    """Splits text recursively on natural boundaries with a fixed overlap.

    Delegates the boundary-aware splitting (paragraph -> line -> sentence -> word)
    to :class:`langchain_text_splitters.RecursiveCharacterTextSplitter`, honouring
    ``chunk_size`` and ``chunk_overlap``.
    """

    def chunk(self, document: Document) -> list[Chunk]:
        from langchain_text_splitters import RecursiveCharacterTextSplitter

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
        )
        pieces = splitter.split_text(document.content)
        logger.info("chunk_document", document_id=document.id, chunks=len(pieces))

        return [
            Chunk(
                id=new_id(),
                document_id=document.id,
                text=piece,
                index=i,
                metadata={
                    **document.metadata,
                    "chunk_index": i,
                    "token_count": estimate_tokens(piece),
                },
            )
            for i, piece in enumerate(pieces)
        ]
