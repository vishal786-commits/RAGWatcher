"""Cost-estimation helpers for LLM and embedding usage.

Prices are expressed in USD per 1M tokens and kept in a small, swappable table.
Values are placeholders — keep them in sync with the provider's pricing, or load
them from configuration in a later phase.
"""

from __future__ import annotations

from dataclasses import dataclass

# USD per 1M tokens. Placeholder figures — update to match live pricing.
_PROMPT_PRICE_PER_1M: dict[str, float] = {
    "gpt-4o-mini": 0.15,
    "gpt-4o": 2.50,
}
_COMPLETION_PRICE_PER_1M: dict[str, float] = {
    "gpt-4o-mini": 0.60,
    "gpt-4o": 10.00,
}
_EMBEDDING_PRICE_PER_1M: dict[str, float] = {
    "text-embedding-3-small": 0.02,
    "text-embedding-3-large": 0.13,
}


@dataclass(frozen=True, slots=True)
class TokenUsage:
    """Prompt/completion token counts for a single generation call."""

    prompt_tokens: int = 0
    completion_tokens: int = 0

    @property
    def total_tokens(self) -> int:
        return self.prompt_tokens + self.completion_tokens


def estimate_generation_cost(model: str, usage: TokenUsage) -> float:
    """Estimate USD cost for a generation call given token usage."""
    prompt_price = _PROMPT_PRICE_PER_1M.get(model, 0.0)
    completion_price = _COMPLETION_PRICE_PER_1M.get(model, 0.0)
    return (
        usage.prompt_tokens / 1_000_000 * prompt_price
        + usage.completion_tokens / 1_000_000 * completion_price
    )


def estimate_embedding_cost(model: str, tokens: int) -> float:
    """Estimate USD cost for embedding ``tokens`` with ``model``."""
    price = _EMBEDDING_PRICE_PER_1M.get(model, 0.0)
    return tokens / 1_000_000 * price
