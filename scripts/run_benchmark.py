"""Run a benchmark dataset through the pipeline (placeholder).

Usage::

    uv run python scripts/run_benchmark.py path/to/dataset.json

The benchmark runner is independent of the API. Pipeline execution is a
placeholder in this phase.
"""

from __future__ import annotations

import sys

from ragwatcher.benchmark.dataset import BenchmarkDataset


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: run_benchmark.py <dataset.json>")
        raise SystemExit(2)

    dataset = BenchmarkDataset.from_json(sys.argv[1])
    print(f"Loaded benchmark '{dataset.name}' with {len(dataset)} case(s).")
    print("Runner is scaffolded; wire BenchmarkRunner to execute and score cases.")


if __name__ == "__main__":
    main()
