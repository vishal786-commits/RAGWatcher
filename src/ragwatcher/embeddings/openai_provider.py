"""OpenAI embedding provider (placeholder — lazily constructs its client)."""

from __future__ import annotations

from typing import TYPE_CHECKING

from ragwatcher.config.settings import get_settings
from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.core.types import Vector
from ragwatcher.embeddings.base import BaseEmbeddingProvider
from ragwatcher.logging import get_logger

if TYPE_CHECKING:
    from openai import OpenAI

logger = get_logger(__name__)

# Known output dimensions for OpenAI embedding models.
_MODEL_DIMENSIONS: dict[str, int] = {
    "text-embedding-3-small": 1536,
    "text-embedding-3-large": 3072,
}


class OpenAIEmbeddingProvider(BaseEmbeddingProvider):
    """Embeds text with the OpenAI Embeddings API.

    The client is created lazily so importing/booting the app performs **no**
    network calls and needs no API key.
    """

    def __init__(self, model: str | None = None) -> None:
        self._model = model or get_settings().openai_embedding_model
        self._client: OpenAI | None = None

    @property
    def _openai(self) -> OpenAI:
        if self._client is None:
            from openai import OpenAI

            self._client = OpenAI(api_key=get_settings().openai_api_key)
        return self._client

    @property
    def dimension(self) -> int:
        return _MODEL_DIMENSIONS.get(self._model, 1536)

    def embed_texts(self, texts: list[str]) -> list[Vector]:
        raise NotImplementedYetError(
            "OpenAIEmbeddingProvider.embed_texts is scaffolded but not implemented yet."
        )
