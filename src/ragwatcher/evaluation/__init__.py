"""Evaluation package — the ten evaluation layers of RAGWatcher.

Layers:
    1. Retrieval        (:mod:`ragwatcher.evaluation.retrieval`)
    2. Generation       (:mod:`ragwatcher.evaluation.generation`)
    3. End-to-end       (:mod:`ragwatcher.evaluation.end_to_end`)
    4. RAGAs            (:mod:`ragwatcher.evaluation.ragas`)
    5. Operational      (:mod:`ragwatcher.evaluation.operational`)
    6. Monitoring       (:mod:`ragwatcher.monitoring`)
    7. Experiment track (:mod:`ragwatcher.experiments`)
    8. Benchmarking     (:mod:`ragwatcher.benchmark`)
    9. Human evaluation (:mod:`ragwatcher.evaluation.human`)
   10. Observability    (request logs — :mod:`ragwatcher.models.request_log`)
"""

from __future__ import annotations

from ragwatcher.evaluation.base import Evaluator, PlaceholderEvaluator
from ragwatcher.evaluation.human import HumanRating
from ragwatcher.evaluation.operational import (
    OperationalMetrics,
    OperationalMetricsCollector,
)
from ragwatcher.evaluation.registry import (
    all_evaluators,
    evaluators_for_layer,
    get_evaluator,
    list_metrics,
)

__all__ = [
    "Evaluator",
    "HumanRating",
    "OperationalMetrics",
    "OperationalMetricsCollector",
    "PlaceholderEvaluator",
    "all_evaluators",
    "evaluators_for_layer",
    "get_evaluator",
    "list_metrics",
]
