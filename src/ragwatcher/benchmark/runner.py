"""Independent benchmark runner.

Deliberately decoupled from the API layer so it can run offline (CLI, CI, or a
scheduled job) against any pipeline + dataset.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from ragwatcher.benchmark.dataset import BenchmarkDataset
from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.core.pipeline import RAGPipeline
from ragwatcher.logging import get_logger

logger = get_logger(__name__)


@dataclass(frozen=True, slots=True)
class BenchmarkResult:
    """Aggregate outcome of running a dataset through the pipeline."""

    dataset: str
    total_cases: int = 0
    passed: int = 0
    metrics: dict[str, float] = field(default_factory=dict)
    per_case: list[dict[str, object]] = field(default_factory=list)

    @property
    def pass_rate(self) -> float:
        return self.passed / self.total_cases if self.total_cases else 0.0


class BenchmarkRunner:
    """Runs a :class:`BenchmarkDataset` through a :class:`RAGPipeline` and scores it."""

    def __init__(self, pipeline: RAGPipeline) -> None:
        self._pipeline = pipeline

    def run(self, dataset: BenchmarkDataset) -> BenchmarkResult:
        """Execute every case and aggregate the evaluation metrics.

        TODO: run each case through the pipeline, evaluate against ground truth,
        and aggregate per-metric scores.
        """
        raise NotImplementedYetError("BenchmarkRunner.run is scaffolded but not implemented yet.")
