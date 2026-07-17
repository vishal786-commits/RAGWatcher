"""Embedding provider tests (no network)."""

from __future__ import annotations

import pytest

from ragwatcher.embeddings.openai_provider import OpenAIEmbeddingProvider


class _FakeEmbeddings:
    """Stand-in for ``langchain_openai.OpenAIEmbeddings``."""

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return [[0.1, 0.2, 0.3] for _ in texts]

    def embed_query(self, text: str) -> list[float]:
        return [0.4, 0.5, 0.6]


def test_dimension_is_known_without_network() -> None:
    provider = OpenAIEmbeddingProvider(model="text-embedding-3-small")
    assert provider.dimension == 1536


def test_embed_texts_delegates_to_langchain(monkeypatch: pytest.MonkeyPatch) -> None:
    provider = OpenAIEmbeddingProvider()
    monkeypatch.setattr(provider, "_embeddings", _FakeEmbeddings())

    assert provider.embed_texts(["a", "b"]) == [[0.1, 0.2, 0.3], [0.1, 0.2, 0.3]]
    assert provider.embed_query("q") == [0.4, 0.5, 0.6]
