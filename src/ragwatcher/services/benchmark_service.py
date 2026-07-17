"""BenchmarkService — load and run benchmark datasets."""

from __future__ import annotations

from ragwatcher.benchmark.dataset import BenchmarkDataset
from ragwatcher.benchmark.runner import BenchmarkResult, BenchmarkRunner
from ragwatcher.core.exceptions import NotImplementedYetError
from ragwatcher.logging import get_logger


class BenchmarkService:
    """Application service around the independent :class:`BenchmarkRunner`."""

    def __init__(self, runner: BenchmarkRunner | None = None) -> None:
        self._runner = runner
        self._logger = get_logger(__name__)

    def run(self, dataset: BenchmarkDataset) -> BenchmarkResult:
        """Run a benchmark dataset through the pipeline."""
        if self._runner is None:
            raise NotImplementedYetError("BenchmarkService requires a configured BenchmarkRunner.")
        self._logger.info("run_benchmark", dataset=dataset.name, cases=len(dataset))
        return self._runner.run(dataset)

    def list_datasets(self) -> list[str]:
        """List available benchmark datasets.

        TODO: read from ``BenchmarkRepository`` / filesystem.
        """
        raise NotImplementedYetError(
            "BenchmarkService.list_datasets is scaffolded but not implemented yet."
        )
