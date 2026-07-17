"""Benchmark dataset value objects and loading.

A benchmark case is a labelled question with expected outputs; a dataset is a
named collection of cases. Cases can be loaded from JSON so benchmarks live
outside the code.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass(frozen=True, slots=True)
class BenchmarkCase:
    """A single labelled benchmark question."""

    question: str
    expected_answer: str = ""
    expected_documents: list[str] = field(default_factory=list)
    expected_citations: list[str] = field(default_factory=list)
    category: str = "general"
    difficulty: str = "medium"
    ground_truth: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class BenchmarkDataset:
    """A named collection of benchmark cases."""

    name: str
    cases: list[BenchmarkCase] = field(default_factory=list)

    @classmethod
    def from_json(cls, path: str | Path) -> BenchmarkDataset:
        """Load a dataset from a JSON file (``{"name": ..., "cases": [...]}``)."""
        payload = json.loads(Path(path).read_text(encoding="utf-8"))
        cases = [BenchmarkCase(**case) for case in payload.get("cases", [])]
        return cls(name=payload.get("name", "default"), cases=cases)

    def __len__(self) -> int:
        return len(self.cases)
