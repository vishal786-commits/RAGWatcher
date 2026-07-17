"""Generation tests (no network)."""

from __future__ import annotations

import pytest

from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.generation.openai_responses import OpenAIResponsesGenerator
from ragwatcher.prompts.builder import PromptBuilder


def test_generate_scaffolded() -> None:
    generator = OpenAIResponsesGenerator()
    with pytest.raises(NotImplementedYetError):
        generator.generate("prompt")


def test_prompt_builder_is_functional() -> None:
    builder = PromptBuilder()
    prompt = builder.build(question="What is X?", context="X is a thing.")
    assert "What is X?" in prompt
    assert "X is a thing." in prompt
