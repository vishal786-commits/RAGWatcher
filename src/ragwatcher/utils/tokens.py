"""Token-counting helpers.

A heuristic estimator is provided so the platform can report token usage without
a hard dependency on a specific tokenizer. Swap in ``tiktoken`` (or the provider
usage numbers) when wiring real generation.
"""

from __future__ import annotations

_CHARS_PER_TOKEN = 4


def estimate_tokens(text: str) -> int:
    """Roughly estimate the number of tokens in ``text``.

    TODO: replace with an exact tokenizer (e.g. ``tiktoken``) or provider-reported
    usage once generation is implemented.
    """
    if not text:
        return 0
    return max(1, len(text) // _CHARS_PER_TOKEN)
