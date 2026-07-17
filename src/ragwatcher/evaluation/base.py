"""Evaluation foundations: the ``Evaluator`` ABC and a placeholder base.

Every metric across the ten evaluation layers is an :class:`Evaluator`. Concrete
scoring logic is intentionally deferred to a later phase; :class:`PlaceholderEvaluator`
returns a neutral, clearly-labelled result so the full evaluation surface exists,
is registrable, and is safe to run end-to-end today.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import ClassVar

from ragwatcher.core.types import EvaluationResult, PipelineContext


class Evaluator(ABC):
    """Scores one aspect of a completed pipeline run.

    Structurally satisfies :class:`ragwatcher.core.interfaces.Evaluator`.
    """

    #: Stable metric name, used as the registry key and stored on results.
    name: ClassVar[str] = "evaluator"
    #: Which evaluation layer this metric belongs to.
    layer: ClassVar[str] = "generic"

    @abstractmethod
    def evaluate(self, context: PipelineContext) -> EvaluationResult:
        """Compute this metric for the given pipeline context."""
        raise NotImplementedError


class PlaceholderEvaluator(Evaluator):
    """A not-yet-implemented metric that returns a neutral, labelled result."""

    def evaluate(self, context: PipelineContext) -> EvaluationResult:
        return EvaluationResult(
            metric=self.name,
            score=0.0,
            passed=None,
            detail={"status": "not_implemented", "layer": self.layer},
        )
