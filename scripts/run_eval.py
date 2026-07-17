"""Run the evaluation suite (placeholder).

Usage::

    uv run python scripts/run_eval.py

Lists every registered metric across the evaluation layers. Real scoring is
wired in a later phase.
"""

from __future__ import annotations

from ragwatcher.services.evaluation_service import EvaluationService


def main() -> None:
    service = EvaluationService()
    metrics = service.available_metrics()
    print(f"{len(metrics)} evaluation metric(s) registered:")
    for metric in metrics:
        print(f"  - {metric}")


if __name__ == "__main__":
    main()
