"""Prompt builder — composes the final prompt from context + question."""

from __future__ import annotations

from ragwatcher.logging import get_logger
from ragwatcher.prompts.registry import get_template

logger = get_logger(__name__)


class PromptBuilder:
    """Builds prompts from a versioned template.

    Fully functional so the pipeline can compose prompts before generation is
    wired in. Structurally provides the ``build`` method used by
    :class:`ragwatcher.core.pipeline.RAGPipeline`.
    """

    def __init__(self, default_version: str = "v1") -> None:
        self._default_version = default_version

    def build(self, *, question: str, context: str, version: str | None = None) -> str:
        """Render the prompt for the given question and retrieved context."""
        template = get_template(version or self._default_version)
        return template.render(question=question, context=context)

    def system_prompt(self, version: str | None = None) -> str:
        """Return the system prompt for the given version."""
        return get_template(version or self._default_version).system_prompt
