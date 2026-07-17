"""Layer 4 — RAGAs-style metrics.

Interface stubs mirroring the RAGAs metric suite. A real integration (the
``ragas`` package or bespoke LLM-judged implementations) will slot in behind
these classes later.
"""

from __future__ import annotations

from typing import ClassVar

from ragwatcher.evaluation.base import PlaceholderEvaluator

_LAYER = "ragas"


class RagasFaithfulness(PlaceholderEvaluator):
    """RAGAs faithfulness score."""

    name: ClassVar[str] = "ragas_faithfulness"
    layer: ClassVar[str] = _LAYER


class RagasContextPrecision(PlaceholderEvaluator):
    """RAGAs context precision score."""

    name: ClassVar[str] = "ragas_context_precision"
    layer: ClassVar[str] = _LAYER


class RagasContextRecall(PlaceholderEvaluator):
    """RAGAs context recall score."""

    name: ClassVar[str] = "ragas_context_recall"
    layer: ClassVar[str] = _LAYER


class RagasAnswerRelevancy(PlaceholderEvaluator):
    """RAGAs answer relevancy score."""

    name: ClassVar[str] = "ragas_answer_relevancy"
    layer: ClassVar[str] = _LAYER


class RagasContextUtilization(PlaceholderEvaluator):
    """RAGAs context utilization score."""

    name: ClassVar[str] = "ragas_context_utilization"
    layer: ClassVar[str] = _LAYER


class RagasNoiseSensitivity(PlaceholderEvaluator):
    """RAGAs noise sensitivity score."""

    name: ClassVar[str] = "ragas_noise_sensitivity"
    layer: ClassVar[str] = _LAYER


class RagasAnswerCorrectness(PlaceholderEvaluator):
    """RAGAs answer correctness score."""

    name: ClassVar[str] = "ragas_answer_correctness"
    layer: ClassVar[str] = _LAYER


RAGAS_EVALUATORS: list[type[PlaceholderEvaluator]] = [
    RagasFaithfulness,
    RagasContextPrecision,
    RagasContextRecall,
    RagasAnswerRelevancy,
    RagasContextUtilization,
    RagasNoiseSensitivity,
    RagasAnswerCorrectness,
]
