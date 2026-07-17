"""Embeddings — turn text into dense vectors."""

from __future__ import annotations

from ragwatcher.embeddings.base import BaseEmbeddingProvider
from ragwatcher.embeddings.openai_provider import OpenAIEmbeddingProvider

__all__ = ["BaseEmbeddingProvider", "OpenAIEmbeddingProvider"]
