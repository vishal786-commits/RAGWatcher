"""Central registry mapping metric name -> evaluator instance.

The :class:`ragwatcher.services.evaluation_service.EvaluationService` uses this to
resolve which evaluators to run for a given layer or metric set.
"""

from __future__ import annotations

from ragwatcher.evaluation.base import Evaluator
from ragwatcher.evaluation.end_to_end import END_TO_END_EVALUATORS
from ragwatcher.evaluation.generation import GENERATION_EVALUATORS
from ragwatcher.evaluation.ragas import RAGAS_EVALUATORS
from ragwatcher.evaluation.retrieval import RETRIEVAL_EVALUATORS

_ALL_EVALUATOR_TYPES: list[type[Evaluator]] = [
    *RETRIEVAL_EVALUATORS,
    *GENERATION_EVALUATORS,
    *END_TO_END_EVALUATORS,
    *RAGAS_EVALUATORS,
]

_REGISTRY: dict[str, Evaluator] = {cls.name: cls() for cls in _ALL_EVALUATOR_TYPES}


def get_evaluator(name: str) -> Evaluator | None:
    """Return the evaluator registered under ``name``, if any."""
    return _REGISTRY.get(name)


def evaluators_for_layer(layer: str) -> list[Evaluator]:
    """Return all evaluators belonging to ``layer``."""
    return [e for e in _REGISTRY.values() if e.layer == layer]


def all_evaluators() -> list[Evaluator]:
    """Return every registered evaluator."""
    return list(_REGISTRY.values())


def list_metrics() -> list[str]:
    """Return the names of all registered metrics."""
    return sorted(_REGISTRY)
