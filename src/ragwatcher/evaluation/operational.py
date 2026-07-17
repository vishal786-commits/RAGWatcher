"""Layer 5 — Operational metrics.

These are measured, not judged: latency breakdown, token counts, cost, and
error/timeout/cache rates. The collector extracts them from a completed
:class:`PipelineContext`.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass

from ragwatcher.core.types import PipelineContext


@dataclass(frozen=True, slots=True)
class OperationalMetrics:
    """A snapshot of operational metrics for a single request."""

    total_latency_ms: float = 0.0
    embedding_ms: float = 0.0
    retrieval_ms: float = 0.0
    generation_ms: float = 0.0
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0
    total_cost_usd: float = 0.0
    error: bool = False
    timeout: bool = False
    cache_hit: bool = False

    def as_dict(self) -> dict[str, float | int | bool]:
        return asdict(self)


class OperationalMetricsCollector:
    """Derives :class:`OperationalMetrics` from a pipeline context.

    TODO: enrich with cache-hit / timeout signals once those subsystems exist.
    """

    def collect(self, context: PipelineContext) -> OperationalMetrics:
        gen = context.generation
        metrics = context.metrics
        return OperationalMetrics(
            total_latency_ms=float(sum(v for v in metrics.values() if isinstance(v, int | float))),
            embedding_ms=float(metrics.get("embedding_ms", 0.0)),
            retrieval_ms=float(metrics.get("retrieval_ms", 0.0)),
            generation_ms=float(metrics.get("generation_ms", 0.0)),
            prompt_tokens=gen.prompt_tokens if gen else 0,
            completion_tokens=gen.completion_tokens if gen else 0,
            total_tokens=gen.total_tokens if gen else 0,
            total_cost_usd=gen.cost_usd if gen else 0.0,
            error=context.generation is None,
        )
