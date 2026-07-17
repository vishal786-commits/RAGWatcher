"""EvaluationService — run evaluators over pipeline contexts."""

from __future__ import annotations

from ragwatcher.core.types import EvaluationResult, PipelineContext
from ragwatcher.evaluation.registry import (
    all_evaluators,
    evaluators_for_layer,
    get_evaluator,
    list_metrics,
)
from ragwatcher.logging import get_logger


class EvaluationService:
    """Resolves and runs evaluators, returning their results.

    Real scoring is deferred to the individual evaluators; this service is fully
    functional and simply orchestrates them.
    """

    def __init__(self) -> None:
        self._logger = get_logger(__name__)

    def available_metrics(self) -> list[str]:
        """Return the names of all registered metrics."""
        return list_metrics()

    def evaluate(
        self, context: PipelineContext, *, metrics: list[str] | None = None
    ) -> list[EvaluationResult]:
        """Run the named metrics (or all) against a pipeline context."""
        if metrics is None:
            evaluators = all_evaluators()
        else:
            evaluators = [e for name in metrics if (e := get_evaluator(name)) is not None]
        self._logger.info("evaluate", metric_count=len(evaluators))
        return [e.evaluate(context) for e in evaluators]

    def evaluate_layer(self, context: PipelineContext, layer: str) -> list[EvaluationResult]:
        """Run every metric in an evaluation layer."""
        return [e.evaluate(context) for e in evaluators_for_layer(layer)]
