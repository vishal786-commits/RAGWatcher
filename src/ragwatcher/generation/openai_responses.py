"""OpenAI answer generator backed by ``langchain_openai.ChatOpenAI``.

The chat model is created lazily so importing/booting the app performs no network
calls and needs no API key.

Note: LangChain's ``ChatOpenAI`` targets the OpenAI Chat Completions API rather
than the newer *Responses* API implied by this class's name. The name is retained
for interface stability; the transport is Chat Completions via LangChain.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from ragwatcher.config.settings import get_settings
from ragwatcher.core.exceptions import GenerationError
from ragwatcher.core.types import GenerationResult
from ragwatcher.generation.base import BaseGenerator
from ragwatcher.logging import get_logger
from ragwatcher.utils.cost import TokenUsage, estimate_generation_cost
from ragwatcher.utils.timing import Timer

if TYPE_CHECKING:
    from langchain_openai import ChatOpenAI

logger = get_logger(__name__)


class OpenAIResponsesGenerator(BaseGenerator):
    """Generates answers via OpenAI (Chat Completions) through LangChain."""

    def __init__(self, model: str | None = None) -> None:
        self._model = model or get_settings().openai_model
        self._client: ChatOpenAI | None = None

    @property
    def _chat(self) -> ChatOpenAI:
        if self._client is None:
            from langchain_openai import ChatOpenAI
            from pydantic import SecretStr

            self._client = ChatOpenAI(
                model=self._model,
                openai_api_key=SecretStr(get_settings().openai_api_key),
            )
        return self._client

    def generate(self, prompt: str) -> GenerationResult:
        try:
            with Timer() as timer:
                message = self._chat.invoke(prompt)
        except Exception as exc:  # noqa: BLE001 - surfaced as a domain error
            raise GenerationError(f"Generation failed: {exc}") from exc

        usage: dict[str, Any] = dict(message.usage_metadata or {})
        prompt_tokens = int(usage.get("input_tokens", 0))
        completion_tokens = int(usage.get("output_tokens", 0))
        text = message.content if isinstance(message.content, str) else str(message.content)

        return GenerationResult(
            text=text,
            model=self._model,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            latency_ms=timer.elapsed_ms,
            cost_usd=estimate_generation_cost(
                self._model, TokenUsage(prompt_tokens, completion_tokens)
            ),
        )
