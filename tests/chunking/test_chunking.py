"""Chunking tests."""

from __future__ import annotations

import pytest

from ragwatcher.chunking.base import BaseChunker
from ragwatcher.chunking.recursive import RecursiveChunker
from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.core.types import Document


def test_base_chunker_is_abstract() -> None:
    with pytest.raises(TypeError):
        BaseChunker(chunk_size=100, chunk_overlap=10)  # type: ignore[abstract]


def test_recursive_chunker_scaffolded() -> None:
    chunker = RecursiveChunker(chunk_size=100, chunk_overlap=10)
    doc = Document(id="d1", filename="f.pdf", content="hello world")
    with pytest.raises(NotImplementedYetError):
        chunker.chunk(doc)
