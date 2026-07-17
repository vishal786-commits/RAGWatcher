"""GenerationService — produce grounded answers from a prompt."""

from __future__ import annotations

from ragwatcher.core.interfaces import Generator
from ragwatcher.core.types import GenerationResult
from ragwatcher.generation.openai_responses import OpenAIResponsesGenerator
from ragwatcher.logging import get_logger


class GenerationService:
    """Wraps a :class:`Generator` with instrumentation and retries."""

    def __init__(self, generator: Generator | None = None) -> None:
        self._generator: Generator = generator or OpenAIResponsesGenerator()
        self._logger = get_logger(__name__)

    def generate(self, prompt: str) -> GenerationResult:
        """Generate an answer for the composed prompt."""
        self._logger.info("generate", prompt_chars=len(prompt))
        return self._generator.generate(prompt)
