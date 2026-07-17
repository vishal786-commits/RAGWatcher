"""OpenAI Responses API generator (placeholder — lazily constructs its client)."""

from __future__ import annotations

from typing import TYPE_CHECKING

from ragwatcher.config.settings import get_settings
from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.core.types import GenerationResult
from ragwatcher.generation.base import BaseGenerator
from ragwatcher.logging import get_logger

if TYPE_CHECKING:
    from openai import OpenAI

logger = get_logger(__name__)


class OpenAIResponsesGenerator(BaseGenerator):
    """Generates answers via the OpenAI Responses API.

    The client is created lazily so importing/booting the app performs **no**
    network calls and needs no API key.
    """

    def __init__(self, model: str | None = None) -> None:
        self._model = model or get_settings().openai_model
        self._client: OpenAI | None = None

    @property
    def _openai(self) -> OpenAI:
        if self._client is None:
            from openai import OpenAI

            self._client = OpenAI(api_key=get_settings().openai_api_key)
        return self._client

    def generate(self, prompt: str) -> GenerationResult:
        raise NotImplementedYetError(
            "OpenAIResponsesGenerator.generate is scaffolded but not implemented yet."
        )
