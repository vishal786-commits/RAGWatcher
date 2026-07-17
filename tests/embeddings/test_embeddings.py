"""Embedding provider tests (no network)."""

from __future__ import annotations

import pytest

from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.embeddings.openai_provider import OpenAIEmbeddingProvider


def test_dimension_is_known_without_network() -> None:
    provider = OpenAIEmbeddingProvider(model="text-embedding-3-small")
    assert provider.dimension == 1536


def test_embed_texts_scaffolded() -> None:
    provider = OpenAIEmbeddingProvider()
    with pytest.raises(NotImplementedYetError):
        provider.embed_texts(["hello"])
