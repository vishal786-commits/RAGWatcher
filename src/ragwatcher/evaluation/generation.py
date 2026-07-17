"""Layer 2 — Generation evaluation metrics.

How good is the generated answer, independent of retrieval? Placeholders for now.
"""

from __future__ import annotations

from typing import ClassVar

from ragwatcher.evaluation.base import PlaceholderEvaluator

_LAYER = "generation"


class Faithfulness(PlaceholderEvaluator):
    """Whether the answer is supported by the retrieved context."""

    name: ClassVar[str] = "faithfulness"
    layer: ClassVar[str] = _LAYER


class AnswerRelevance(PlaceholderEvaluator):
    """How well the answer addresses the question."""

    name: ClassVar[str] = "answer_relevance"
    layer: ClassVar[str] = _LAYER


class AnswerCorrectness(PlaceholderEvaluator):
    """Whether the answer matches the ground truth."""

    name: ClassVar[str] = "answer_correctness"
    layer: ClassVar[str] = _LAYER


class Groundedness(PlaceholderEvaluator):
    """Whether every claim is grounded in a source."""

    name: ClassVar[str] = "groundedness"
    layer: ClassVar[str] = _LAYER


class Completeness(PlaceholderEvaluator):
    """Whether the answer covers all parts of the question."""

    name: ClassVar[str] = "completeness"
    layer: ClassVar[str] = _LAYER


class Helpfulness(PlaceholderEvaluator):
    """How useful the answer is to the end user."""

    name: ClassVar[str] = "helpfulness"
    layer: ClassVar[str] = _LAYER


class Naturalness(PlaceholderEvaluator):
    """How fluent and natural the answer reads."""

    name: ClassVar[str] = "naturalness"
    layer: ClassVar[str] = _LAYER


GENERATION_EVALUATORS: list[type[PlaceholderEvaluator]] = [
    Faithfulness,
    AnswerRelevance,
    AnswerCorrectness,
    Groundedness,
    Completeness,
    Helpfulness,
    Naturalness,
]
