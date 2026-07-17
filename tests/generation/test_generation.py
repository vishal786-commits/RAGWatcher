"""Generation tests (no network)."""

from __future__ import annotations

import pytest

from ragwatcher.generation.openai_responses import OpenAIResponsesGenerator
from ragwatcher.prompts.builder import PromptBuilder


class _FakeMessage:
    content = "the answer"
    usage_metadata = {"input_tokens": 10, "output_tokens": 5}


class _FakeChat:
    def invoke(self, prompt: str) -> _FakeMessage:
        return _FakeMessage()


def test_generate_maps_result(monkeypatch: pytest.MonkeyPatch) -> None:
    generator = OpenAIResponsesGenerator(model="gpt-4o-mini")
    monkeypatch.setattr(generator, "_client", _FakeChat())

    result = generator.generate("prompt")

    assert result.text == "the answer"
    assert result.prompt_tokens == 10
    assert result.completion_tokens == 5
    assert result.total_tokens == 15
    assert result.model == "gpt-4o-mini"
    assert result.cost_usd > 0


def test_prompt_builder_is_functional() -> None:
    builder = PromptBuilder()
    prompt = builder.build(question="What is X?", context="X is a thing.")
    assert "What is X?" in prompt
    assert "X is a thing." in prompt
