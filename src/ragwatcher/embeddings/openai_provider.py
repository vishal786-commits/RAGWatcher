"""OpenAI embedding provider backed by ``langchain_openai.OpenAIEmbeddings``.

The underlying LangChain embeddings object is created lazily (so importing/booting
the app performs no network calls) and is reused by the Pinecone vector store via
:attr:`OpenAIEmbeddingProvider.langchain_embeddings`, keeping a single embedding
configuration across ingestion and query time.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from ragwatcher.config.settings import get_settings
from ragwatcher.core.types import Vector
from ragwatcher.embeddings.base import BaseEmbeddingProvider
from ragwatcher.logging import get_logger

if TYPE_CHECKING:
    from langchain_openai import OpenAIEmbeddings

logger = get_logger(__name__)

# Known output dimensions for OpenAI embedding models.
_MODEL_DIMENSIONS: dict[str, int] = {
    "text-embedding-3-small": 1536,
    "text-embedding-3-large": 3072,
}


class OpenAIEmbeddingProvider(BaseEmbeddingProvider):
    """Embeds text with the OpenAI Embeddings API via LangChain."""

    def __init__(self, model: str | None = None) -> None:
        self._model = model or get_settings().openai_embedding_model
        self._embeddings: OpenAIEmbeddings | None = None

    @property
    def langchain_embeddings(self) -> OpenAIEmbeddings:
        """The lazily-constructed LangChain ``Embeddings`` object (reused by the store)."""
        if self._embeddings is None:
            from langchain_openai import OpenAIEmbeddings
            from pydantic import SecretStr

            self._embeddings = OpenAIEmbeddings(
                model=self._model,
                openai_api_key=SecretStr(get_settings().openai_api_key),
            )
        return self._embeddings

    @property
    def dimension(self) -> int:
        return _MODEL_DIMENSIONS.get(self._model, 1536)

    def embed_texts(self, texts: list[str]) -> list[Vector]:
        logger.info("embed_texts", count=len(texts))
        vectors: list[Vector] = self.langchain_embeddings.embed_documents(texts)
        return vectors

    def embed_query(self, text: str) -> Vector:
        vector: Vector = self.langchain_embeddings.embed_query(text)
        return vector
