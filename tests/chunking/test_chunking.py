"""Chunking tests."""

from __future__ import annotations

import pytest

from ragwatcher.chunking.base import BaseChunker
from ragwatcher.chunking.recursive import RecursiveChunker
from ragwatcher.core.types import Document


def test_base_chunker_is_abstract() -> None:
    with pytest.raises(TypeError):
        BaseChunker(chunk_size=100, chunk_overlap=10)  # type: ignore[abstract]


def test_recursive_chunker_produces_ordered_chunks() -> None:
    chunker = RecursiveChunker(chunk_size=60, chunk_overlap=10)
    text = "\n\n".join(f"Paragraph {i} with a handful of words in it." for i in range(12))
    doc = Document(id="d1", filename="f.txt", content=text, metadata={"source": "f.txt"})

    chunks = chunker.chunk(doc)

    assert len(chunks) > 1
    assert [c.index for c in chunks] == list(range(len(chunks)))
    assert all(c.document_id == "d1" for c in chunks)
    assert all(c.metadata["chunk_index"] == c.index for c in chunks)
    assert all(c.metadata["source"] == "f.txt" for c in chunks)
    assert all(c.metadata["token_count"] > 0 for c in chunks)


def test_recursive_chunker_empty_document() -> None:
    chunker = RecursiveChunker(chunk_size=100, chunk_overlap=10)
    assert chunker.chunk(Document(id="d1", filename="f.txt", content="")) == []
