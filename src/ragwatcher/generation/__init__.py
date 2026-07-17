"""Generation — produce an answer from a composed prompt."""

from __future__ import annotations

from ragwatcher.generation.base import BaseGenerator
from ragwatcher.generation.openai_responses import OpenAIResponsesGenerator

__all__ = ["BaseGenerator", "OpenAIResponsesGenerator"]
