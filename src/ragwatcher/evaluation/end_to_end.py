"""Layer 3 — End-to-end evaluation metrics.

Whole-pipeline outcomes as experienced by the user. Placeholders for now.
"""

from __future__ import annotations

from typing import ClassVar

from ragwatcher.evaluation.base import PlaceholderEvaluator

_LAYER = "end_to_end"


class TaskSuccess(PlaceholderEvaluator):
    """Whether the user's task was successfully completed."""

    name: ClassVar[str] = "task_success"
    layer: ClassVar[str] = _LAYER


class CitationAccuracy(PlaceholderEvaluator):
    """Whether cited sources actually support the answer."""

    name: ClassVar[str] = "citation_accuracy"
    layer: ClassVar[str] = _LAYER


class Latency(PlaceholderEvaluator):
    """End-to-end wall-clock latency of the request."""

    name: ClassVar[str] = "latency"
    layer: ClassVar[str] = _LAYER


class Cost(PlaceholderEvaluator):
    """Total monetary cost of the request."""

    name: ClassVar[str] = "cost"
    layer: ClassVar[str] = _LAYER


class ResponseTime(PlaceholderEvaluator):
    """Time to first/last token of the response."""

    name: ClassVar[str] = "response_time"
    layer: ClassVar[str] = _LAYER


class PipelineSuccessRate(PlaceholderEvaluator):
    """Whether the pipeline completed without error."""

    name: ClassVar[str] = "pipeline_success_rate"
    layer: ClassVar[str] = _LAYER


END_TO_END_EVALUATORS: list[type[PlaceholderEvaluator]] = [
    TaskSuccess,
    CitationAccuracy,
    Latency,
    Cost,
    ResponseTime,
    PipelineSuccessRate,
]
