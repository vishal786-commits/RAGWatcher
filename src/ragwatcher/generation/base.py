"""Abstract answer generator."""

from __future__ import annotations

from abc import ABC, abstractmethod

from ragwatcher.core.types import GenerationResult


class BaseGenerator(ABC):
    """Produces an answer from a prompt.

    Structurally satisfies :class:`ragwatcher.core.interfaces.Generator`.
    """

    @abstractmethod
    def generate(self, prompt: str) -> GenerationResult:
        """Generate an answer, reporting model, tokens, latency and cost."""
        raise NotImplementedError
