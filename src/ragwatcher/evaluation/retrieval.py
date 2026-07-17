"""Layer 1 — Retrieval evaluation metrics.

How good is the retriever at surfacing the right chunks? All metrics are
placeholders for now (see :class:`ragwatcher.evaluation.base.PlaceholderEvaluator`).
"""

from __future__ import annotations

from typing import ClassVar

from ragwatcher.evaluation.base import PlaceholderEvaluator

_LAYER = "retrieval"


class ContextPrecision(PlaceholderEvaluator):
    """Fraction of retrieved context that is relevant."""

    name: ClassVar[str] = "context_precision"
    layer: ClassVar[str] = _LAYER


class ContextRecall(PlaceholderEvaluator):
    """Fraction of relevant context that was retrieved."""

    name: ClassVar[str] = "context_recall"
    layer: ClassVar[str] = _LAYER


class ContextRelevance(PlaceholderEvaluator):
    """How on-topic the retrieved context is to the query."""

    name: ClassVar[str] = "context_relevance"
    layer: ClassVar[str] = _LAYER


class PrecisionAtK(PlaceholderEvaluator):
    """Precision considering only the top-K retrieved chunks."""

    name: ClassVar[str] = "precision_at_k"
    layer: ClassVar[str] = _LAYER


class RecallAtK(PlaceholderEvaluator):
    """Recall considering only the top-K retrieved chunks."""

    name: ClassVar[str] = "recall_at_k"
    layer: ClassVar[str] = _LAYER


class HitRate(PlaceholderEvaluator):
    """Whether at least one relevant chunk appears in the results."""

    name: ClassVar[str] = "hit_rate"
    layer: ClassVar[str] = _LAYER


class MRR(PlaceholderEvaluator):
    """Mean Reciprocal Rank of the first relevant chunk."""

    name: ClassVar[str] = "mrr"
    layer: ClassVar[str] = _LAYER


class NDCG(PlaceholderEvaluator):
    """Normalised Discounted Cumulative Gain of the ranking."""

    name: ClassVar[str] = "ndcg"
    layer: ClassVar[str] = _LAYER


RETRIEVAL_EVALUATORS: list[type[PlaceholderEvaluator]] = [
    ContextPrecision,
    ContextRecall,
    ContextRelevance,
    PrecisionAtK,
    RecallAtK,
    HitRate,
    MRR,
    NDCG,
]
