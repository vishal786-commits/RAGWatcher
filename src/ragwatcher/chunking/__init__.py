"""Chunking strategies — turn parsed documents into retrievable chunks."""

from __future__ import annotations

from ragwatcher.chunking.base import BaseChunker
from ragwatcher.chunking.recursive import RecursiveChunker

__all__ = ["BaseChunker", "RecursiveChunker"]
